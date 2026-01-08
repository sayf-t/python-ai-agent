import os
import sys
import argparse
from typing import List, Tuple
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from functions.call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY environment variable is not set")

client = genai.Client(api_key=api_key)


def parse_arguments() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description='AI Coding Agent')
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    parser.add_argument("--max-iterations", type=int, default=20, help="Maximum number of agent iterations")
    return parser.parse_args()


def create_initial_message(user_prompt: str) -> types.Content:
    """Create the initial user message."""
    return types.Content(role="user", parts=[types.Part(text=user_prompt)])


def call_api(messages: List[types.Content], verbose: bool = False) -> types.GenerateContentResponse:
    """Call the Gemini API with the current conversation history."""
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                tools=[available_functions]
            ),
        )
        
        if response.usage_metadata is None:
            raise RuntimeError("API request failed: usage_metadata is None")
        
        return response
    except Exception as e:
        raise RuntimeError(f"API call failed: {e}") from e


def execute_function_calls(
    function_calls: List[types.FunctionCall],
    verbose: bool = False
) -> List[types.Part]:
    """Execute function calls and return results."""
    function_results = []
    
    for function_call in function_calls:
        if not function_call.name:
            if verbose:
                print("Warning: Skipping function call with no name")
            continue
            
        function_call_result = call_function(function_call, verbose=verbose)
        
        if not function_call_result.parts:
            raise RuntimeError(f"Function call result has no parts for {function_call.name}")
        
        function_response = function_call_result.parts[0].function_response
        if function_response is None:
            raise RuntimeError(f"Function call result has no function_response for {function_call.name}")
        
        if function_response.response is None:
            raise RuntimeError(f"Function call result has no response for {function_call.name}")
        
        function_results.append(function_call_result.parts[0])
        
        if verbose:
            print(f"-> {function_response.response}")
    
    return function_results


def add_candidates_to_history(
    response: types.GenerateContentResponse,
    messages: List[types.Content],
    verbose: bool = False
) -> None:
    """
    Add all candidate contents from the API response to the conversation history.
    This ensures the model is aware of all messages and tool requests it has generated.
    """
    if not response.candidates:
        if verbose:
            print("Warning: No candidates in API response")
        return
    
    for candidate in response.candidates:
        if candidate.content:
            # Add candidate content as-is (it already has the correct role, typically "model")
            messages.append(candidate.content)
            if verbose:
                print(f"Added candidate content to conversation history")


def handle_function_calls(
    response: types.GenerateContentResponse,
    messages: List[types.Content],
    verbose: bool = False
) -> bool:
    """
    Handle function calls from the API response.
    Returns True if function calls were executed, False otherwise.
    
    Note: Candidates are already added to history via add_candidates_to_history().
    This function adds the function call results (tool responses) to continue the conversation.
    """
    if not response.function_calls:
        return False
    
    function_results = execute_function_calls(response.function_calls, verbose=verbose)
    
    # Add function results (tool responses) to conversation history
    messages.append(
        types.Content(
            role="tool",
            parts=function_results
        )
    )
    
    return True


def display_final_response(response: types.GenerateContentResponse, verbose: bool = False) -> None:
    """Display the final response from the agent."""
    if response.text:
        print("Final response:")
        print(response.text)
    else:
        print("Final response:")
        print("No text response generated")
    
    if verbose:
        usage = response.usage_metadata
        if usage:
            print(f"\nPrompt tokens: {usage.prompt_token_count}")
            print(f"Response tokens: {usage.candidates_token_count}")


def run_agent_iteration(
    messages: List[types.Content],
    verbose: bool = False
) -> Tuple[types.GenerateContentResponse, bool]:
    """
    Run a single agent iteration.
    Returns (response, has_function_calls).
    """
    response = call_api(messages, verbose=verbose)
    
    # Add candidates to conversation history early, before handling function calls
    # This ensures the model is aware of all messages and tool requests it has generated
    add_candidates_to_history(response, messages, verbose=verbose)
    
    has_function_calls = handle_function_calls(response, messages, verbose=verbose)
    return response, has_function_calls


def main() -> None:
    """Main entry point for the AI agent."""
    args = parse_arguments()
    messages: List[types.Content] = [create_initial_message(args.user_prompt)]
    
    max_iterations = args.max_iterations
    
    if args.verbose:
        print(f"Starting agent with max iterations: {max_iterations}")
        print(f"User prompt: {args.user_prompt}\n")
    
    # Limit loop iterations to prevent infinite loops and excessive token usage
    for iteration in range(1, max_iterations + 1):
        if args.verbose:
            print(f"\n[Iteration {iteration}/{max_iterations}]")
        
        try:
            response, has_function_calls = run_agent_iteration(messages, verbose=args.verbose)
            
            if not has_function_calls:
                # Agent has finished - no more function calls needed
                # The model has a final response for the user
                display_final_response(response, verbose=args.verbose)
                return  # Exit successfully
            
        except RuntimeError as e:
            print(f"Error during iteration {iteration}: {e}")
            raise
        except Exception as e:
            print(f"Unexpected error during iteration {iteration}: {e}")
            raise
    else:
        # This executes if the loop completes without breaking (reached max iterations)
        # The model still hasn't produced a final response after max iterations
        print(f"Error: Reached maximum iterations ({max_iterations}) without receiving a final response.")
        print("The agent may be stuck in a loop or unable to complete the task.")
        sys.exit(1)  # Exit with code 1 to indicate failure


if __name__ == "__main__":
    main()

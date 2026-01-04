import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        valid_file_path = os.path.normpath(os.path.join(working_directory, file_path))
        abs_file_path = os.path.abspath(valid_file_path)
        abs_working = os.path.abspath(working_directory)
        # Will be True or False
        valid_target_file = os.path.commonpath([abs_working, abs_file_path]) == abs_working

        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(abs_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not abs_file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        # Build Python command
        command = ["python", abs_file_path]

        # Append any additional arguments provided
        if args:
            command.extend(args)

        result = subprocess.run(
            command,
            cwd=abs_working,
            capture_output=True,
            text=True,
            timeout=30
        )

        output_lines = []
        if result.returncode != 0:
            output_lines.append(f"Process exited with code {result.returncode}")

        has_stdout = bool(result.stdout.strip()) if result.stdout is not None else False
        has_stderr = bool(result.stderr.strip()) if result.stderr is not None else False

        if not has_stdout and not has_stderr:
            output_lines.append("No output produced")
        else:
            if has_stdout:
                output_lines.append(f"STDOUT:\n{result.stdout.rstrip()}")
            if has_stderr:
                output_lines.append(f"STDERR:\n{result.stderr.rstrip()}")

        return "\n".join(output_lines)

    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file with optional command-line arguments",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the Python file to execute, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional list of command-line arguments to pass to the Python script",
                items=types.Schema(
                    type=types.Type.STRING,
                ),
            ),
        },
        required=["file_path"],
    ),
)
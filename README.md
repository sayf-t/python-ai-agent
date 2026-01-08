# Python AI Agent

A Python-based AI agent framework with file system utilities and a chatbot interface using Google's Gemini API.

## Features

This project provides a set of utility functions for safe file operations within a restricted working directory, along with a chatbot interface powered by Google's Gemini API.

### Core Functions

The project includes four main utility functions in the `functions/` directory:

1. **`get_file_content`** - Safely read file contents with truncation support
2. **`get_files_info`** - List files and directories with metadata
3. **`write_file`** - Write content to files (with safety checks)
4. **`run_python_file`** - Execute Python files with optional command-line arguments

All functions enforce security by ensuring operations stay within a permitted working directory.

## Installation

1. Install dependencies using `uv` (or your preferred package manager):
   ```bash
   uv sync
   ```

2. Set up your environment variables:
   - Create a `.env` file in the project root
   - Add your Gemini API key:
     ```
     GEMINI_API_KEY=your_api_key_here
     ```

## Usage

### Chatbot Interface

Run the main chatbot:
```bash
python main.py "Your prompt here"
```

The chatbot uses Google's Gemini 2.5 Flash model and displays token usage information.

### File Operations

#### Reading File Contents

```python
from functions.get_file_content import get_file_content

content = get_file_content("calculator", "main.py")
# Returns file content (truncated at MAX_CHARS if too large)
```

#### Getting File Information

```python
from functions.get_files_info import get_files_info

info = get_files_info("calculator", ".")
# Returns formatted list of files and directories with sizes
```

#### Writing Files

```python
from functions.write_file import write_file

result = write_file("calculator", "test.txt", "Hello, world!")
# Returns success message or error
```

#### Running Python Files

```python
from functions.run_python_file import run_python_file

# Run without arguments
output = run_python_file("calculator", "main.py")

# Run with command-line arguments
output = run_python_file("calculator", "main.py", ["3 + 5"])
```

## Testing

The project includes comprehensive test modules for each function:

- `test_get_file_content.py` - Tests file reading with truncation
- `test_write_file.py` - Tests file writing with error cases
- `test_run_python_file.py` - Tests Python file execution
- `test-get-files-info.py` - Tests file listing functionality

Run tests individually:
```bash
python test_get_file_content.py
python test_write_file.py
python test_run_python_file.py
python test-get-files-info.py
```

## Configuration

The `config.py` file contains:
- `MAX_CHARS = 10000` - Maximum characters to read from a file before truncation

## Security

All file operations are restricted to a specified working directory. Functions will return errors if you attempt to:
- Access files outside the working directory
- Write to existing files
- Write to directories
- Execute non-Python files
- Execute files outside the working directory

## Example: Calculator

The project includes a calculator example in the `calculator/` directory that demonstrates:
- A simple calculator application
- JSON-formatted output rendering
- Test suite

## Dependencies

- `google-genai==1.12.1` - Google Gemini API client
- `python-dotenv==1.1.0` - Environment variable management

## Project Structure

```
python-ai-agent/
├── functions/          # Core utility functions
│   ├── get_file_content.py
│   ├── get_files_info.py
│   ├── run_python_file.py
│   └── write_file.py
├── calculator/         # Example calculator application
├── test_*.py          # Test modules
├── main.py            # Chatbot interface
├── config.py          # Configuration settings
└── pyproject.toml     # Project dependencies
```





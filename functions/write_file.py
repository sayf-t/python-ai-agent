import os
from google.genai import types


def write_file(working_directory, file_path, content):
    
    try:
        valid_file_path = os.path.normpath(os.path.join(working_directory, file_path))
        abs_file_path = os.path.abspath(valid_file_path)
        abs_working = os.path.abspath(working_directory)
        # Will be True or False
        valid_target_file = os.path.commonpath([abs_working, abs_file_path]) == abs_working

        if not valid_target_file:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isdir(abs_working):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        if os.path.exists(abs_file_path) and os.path.isdir(abs_file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        if os.path.exists(abs_file_path) and os.path.isfile(abs_file_path):
            return f'Error: Cannot write to "{file_path}" as it already exists'
        
        ensure_parent_directories(abs_file_path)
        with open(abs_file_path, 'w') as file:
            file.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: {str(e)}'

def ensure_parent_directories(abs_file_path):
    parent_dir = os.path.dirname(abs_file_path)
    if parent_dir:
        os.makedirs(parent_dir, exist_ok=True)

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes or overwrites a file with the specified content",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to write, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write to the file",
            ),
        },
        required=["file_path", "content"],
    ),
)
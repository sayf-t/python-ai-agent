import os
from config import MAX_CHARS

def get_file_content(working_directory, file_path):
    try:
        valid_file_path = os.path.normpath(os.path.join(working_directory, file_path))
        abs_file_path = os.path.abspath(valid_file_path)
        abs_working = os.path.abspath(working_directory)
        # Will be True or False
        valid_target_file = os.path.commonpath([abs_working, abs_file_path]) == abs_working
        
        if not valid_target_file:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(abs_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        content = ""
        with open(abs_file_path, 'r') as file:
            content = file.read(MAX_CHARS)
            # Check if file has more content by trying to read one more character
            if file.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return content
    except Exception as e:
        return f'Error: {str(e)}'
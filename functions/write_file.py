import os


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
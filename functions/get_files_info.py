import os

def get_files_info(working_directory, directory="."):
    try:
        full_path = os.path.normpath(os.path.join(working_directory, directory))
        abs_full = os.path.abspath(full_path)
        abs_working = os.path.abspath(working_directory)
        # Will be True or False
        valid_target_dir = os.path.commonpath([abs_working, abs_full]) == abs_working
        
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
        if not os.path.isdir(full_path):
            return f'Error: "{directory}" is not a directory'
        
        contents = os.listdir(full_path)
        lines = []
        for item in sorted(contents):  # Sort for consistent order, though not required
            item_path = os.path.join(full_path, item)
            try:
                size = os.path.getsize(item_path)
                is_dir = os.path.isdir(item_path)
                lines.append(f"- {item}: file_size={size} bytes, is_dir={is_dir}")
            except OSError:
                # Skip if can't get size/dir (rare, but safe)
                continue
        
        if not lines:
            return ""  # Empty dir is fine, return empty string
        
        return "\n".join(lines)
    except Exception as e:
        return f"Error: {str(e)}"

import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        absolute = os.path.abspath(working_directory)
        joined_path = os.path.join(absolute, directory)
        target_dir = os.path.normpath(joined_path)
        valid_target_dir = os.path.commonpath([absolute, target_dir])

        if valid_target_dir != absolute:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        return f'Success: "{directory}" is within the working directory'
    except Exception as e:
        return f"Error: {e}"

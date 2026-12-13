import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        absolute = os.path.abspath(working_directory)
        joined_path = os.path.join(absolute, file_path)
        target_file = os.path.normpath(joined_path)
        valid_target_file = os.path.commonpath([absolute, target_file])
        dir_names = os.path.dirname(target_file)

        if valid_target_file != absolute:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(dir_names, exist_ok=True)

        with open(target_file, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: Cannot write to file: {e}"

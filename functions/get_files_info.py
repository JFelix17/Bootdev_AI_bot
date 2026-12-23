import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}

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
        files_in_dir = os.listdir(target_dir)
        completed = []
        for files in files_in_dir:
            file_path = os.path.join(target_dir, files)
            filesize = os.path.getsize(file_path)
            isdir = os.path.isdir(file_path)
            completed.append(f"- {files}: file_size={filesize} bytes, is_dir={isdir}")
        return "\n".join(completed)

    except Exception as e:
        return f"Error: listing files: {e}"

import os
from config import MAX_CHARS

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Opens and reads files in a file path relative to the working directory, providing contents inside the given file",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "The location of the given file inside directory (default is the working directory itself)",
                },
            },
            "required": ["file_path"],
        },
    },
}

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        absolute = os.path.abspath(working_directory)
        joined_path = os.path.join(absolute, file_path)
        target_file = os.path.normpath(joined_path)
        valid_target_file = os.path.commonpath([absolute, target_file])

        if valid_target_file != absolute:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_file, "r") as f:
            file_contents = f.read(MAX_CHARS)
            if f.read(1):
                file_contents += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return file_contents
    except Exception as e:
        return f"Error: cannot open file: {e}"

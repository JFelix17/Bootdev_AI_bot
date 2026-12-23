import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a Python file within the working directory and returns its output.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to execute, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string",
                    },
                    "description": "Arguments that will be added to the command if there are any args available"
                },
            },
            "required": ["file_path"],
        },
    },
}

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        absolute = os.path.abspath(working_directory)
        joined_path = os.path.join(absolute, file_path)
        target_file = os.path.normpath(joined_path)
        valid_target_file = os.path.commonpath([absolute, target_file])

        if valid_target_file != absolute:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_file.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file]

        if args != None:
            command.extend(args)

        result = subprocess.run(command, cwd=absolute, capture_output=True, text=True, timeout=30)

        std_out = result.stdout
        std_err = result.stderr
        return_code = result.returncode
        output_parts = []
        if return_code != 0:
            output_parts.append(f"Process exited with code {return_code}")
        if std_out == "" and std_err == "":
            output_parts.append("No output produced")
        else:
            if std_out:
                output_parts.append(f"STDOUT: {std_out}")
            if std_err:
                output_parts.append(f"STDERR: {std_err}")
        return "\n".join(output_parts)
    except Exception as e:
        return f"Error: executing Python file: {e}"

import os 
import io

MAX_CHARS = 10000

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Reads file content for specified file provided",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path that the functions reads from, provide the path to read specified files.",
                },
            },
        },
    },
}

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        content = ''
        absolute_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(absolute_path, file_path))
        
        valid_target_dir = os.path.commonpath([absolute_path,target_file]) == absolute_path

        if (os.path.isfile(target_file)) != True:
            return f'Error: Cannot list "{file_path}" it is not a file'

        if (valid_target_dir != True):
            return f'Error: Cannot list "{file_path}" as it is outside the permitted scope'

        # file = io.open(target_file, "rb", buffering=5)
        with open(target_file, "r") as file:
            content = file.read(MAX_CHARS)
            # After reading the first MAX_CHARS...
            if file.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

        return f'{content}'
    except Exception as e:
        return f"Error: attempted to read file but got {e} error"
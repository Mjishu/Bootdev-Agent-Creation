import os 

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes information to a specific ifle",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "the file path to the the file that is being written to",
                },
                "content":{
                    "type": "string",
                    "description": "the content that is written to the file"
                }
            },
        },
    },
}

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        absolute_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(absolute_path, file_path))
                
        valid_target_dir = os.path.commonpath([absolute_path,target_file]) == absolute_path
        
        os.makedirs(os.path.dirname(target_file),exist_ok=True)

        if (os.path.isdir(target_file)):
            return f'Error: Cannot write "{file_path}" it is not a file'
        
        if (valid_target_dir != True):
            return f'Error: Cannot list "{file_path}" as it is outside the permitted scope'

        ## make sure parent dir exists

        with open(target_file,"w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        
    except Exception as e:
        return f"Error: attempted to read file but got {e} error"
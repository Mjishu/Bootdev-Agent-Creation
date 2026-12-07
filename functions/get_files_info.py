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
    absolute_path = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(absolute_path,directory))

    valid_target_dir = os.path.commonpath([absolute_path,target_dir]) == absolute_path

    if os.path.isdir(target_dir) != True: 
        types = os.lstat(target_dir).st_mode # find type of item
        print(f'Error: "{directory}" is not a directory it is a {types}')
        return
    
    if (valid_target_dir != True):
        print(f'Error: Cannot list "{directory}" as it is outside the permitted scope')
        return

    print(f'Success: "{directory}" is within the working directory')

    ## Iterate
    try: 
        for item in os.listdir(target_dir):
            item_path = os.path.join(target_dir,item)
            stats = os.stat(item_path)

            size = stats.st_size
            is_dir = os.path.isdir(item_path)
            print(f"- {item}: file_size={size} bytes, is_dir={is_dir}")
    except Exception as e:
        return f"Error: {e}"

get_files_info("calculator",'.')
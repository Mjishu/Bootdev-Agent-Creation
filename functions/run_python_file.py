import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "runs a specific python file with provided arguments as optional",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the python file that will be executed",
                },
                "args": {
                    "type":"list",
                    "description": "Arguments to add to the executable, defaults are [python, file_path]"
                }
            },
        },
    },
}

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        absolute_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(absolute_path, file_path))
        command = ["python", target_file]
                        
        valid_target_dir = os.path.commonpath([absolute_path,target_file]) == absolute_path
        file_extension = (file_path.split("/")[-1])#.split('.')[-1]

        if (os.path.exists(target_file)) != True:
            return f'Error: "{file_extension}" does not exist'
        if (os.path.isfile(target_file)) != True:
            return f'Error: Cannot execute "{file_path}" it is not a file'
                
        if (valid_target_dir != True):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted scope'


        if file_extension.split(".")[-1] != "py":
            return f'Error: "{file_extension}" is not a Python file'

        if args: command.extend(args)

        process = subprocess.run(command,text=True, timeout=30,capture_output=True)

        if process.check_returncode():
            return f"Error: Process exited with code {process.check_returncode()}"
        if process.stdout is None and process.stderr is None:
            return f"No output Procured got {process.stdout} and {process.stderr}"

        return f"STDOUT: {process.stdout}\nSTDERR:{process.stderr}"
        
    except Exception as e:
        return f"Error: there was an issue running the specified python file {e}"

# run_python_file("calculator","main.py")
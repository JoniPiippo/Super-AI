import os, subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        file_dir = os.path.normpath(os.path.join(abs_working_dir, file_path))
        if os.path.commonpath([abs_working_dir, file_dir]) != abs_working_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(file_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", file_dir]
        if args != None:
            command.extend(args)

        ran = subprocess.run(command, capture_output=True, text=True, timeout=30, check=True)
        output = ""

        if ran.returncode != 0:
            output += f"Process exited with code {ran.returncode}"

        if ran.stderr == None and ran.stdout == None:
            output += "No output produced"

        output += f"STDOUT: {ran.stdout}"
        output += f"STDERR: {ran.stderr}"
        return output
    except Exception as e:
        return f"Error: executing Python file: {e}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Exeute/run a python file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Name of the python file to execute",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Arguments you want to pass to the python file run (default is None)",
            ),
        },
        required=["file_path"],
    ),
)
import os
import subprocess
from google.genai import types


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file specified by a file path, and optionally passes arguments to the python file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="Optional list of arguments to pass to the Python script",
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to python file, relative to the working directory (default is the working directory itself)",
            ),
        },
        required=["file_path"],
    ),
)


def run_python_file(working_directory, file_path, args=None):

    try:

        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if valid_target_dir == False:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_dir.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_dir]
        if args:
            command.extend(args)

        pross_res = subprocess.run(command, capture_output=True, timeout=30, text=True)


        op_str = ""
        if pross_res.returncode != 0:
            op_str += f"Process exited with code {pross_res.returncode}"
        if not pross_res.stdout and not pross_res.stderr:
            op_str += "\n" + "No output produced"
        else:
            if pross_res.stdout:
                op_str += "\n" + f"STDOUT:\n{pross_res.stdout}"
            if pross_res.stderr:
                op_str += "\n" + f"STDERR:\n{pross_res.stderr}"

    except Exception as e:
        return f"Error: executing Python file: {e}"
    
    return op_str



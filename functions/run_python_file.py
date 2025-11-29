import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
	abs_working = os.path.abspath(working_directory)
	abs_file = os.path.abspath(os.path.join(working_directory, file_path))
	if not (abs_file.startswith(abs_working + os.sep)):
		return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

	if not os.path.exists(abs_file):
		return f'Error: File "{file_path}" not found.'

	if not abs_file.endswith(f".py"):
		return f'Error: "{file_path}" is not a Python file.'

	commands = ["python", abs_file]
	if args:
		commands.extend(args)
	
	try:
		result = subprocess.run(
			commands,
			capture_output=True,
			text=True,
			timeout=30,
			cwd=abs_working
		)
	except Exception as e:
		return f'Error: executing Python file: {e}'

	output_parts = []

	output_parts.append(f"STDOUT:\n{result.stdout}")

	if result.stderr:
		output_parts.append(f"STDERR:\n{result.stderr}")

	if result.returncode != 0:
    		output_parts.append(f"Process exited with code {result.returncode}")

	if output_parts:
    		return "\n".join(output_parts)
	else:
    		return "No output produced."

schema_run_python_file = types.FunctionDeclaration(
        name="run_python_file",
        description="Execute a python file in the specified directory, constrained to the working directory.",
        parameters=types.Schema(
                type=types.Type.OBJECT,
                properties={
                        "file_path": types.Schema(
                                type=types.Type.STRING,
                                description="a path to a python file to execute, constrained to the working directory."),
                        "args": types.Schema(
                                type=types.Type.ARRAY,
                                items=types.Schema(
                                        type=types.Type.STRING),
                                description="optional list of strings passed to a python file.",
                        ),
                },
        ),
)


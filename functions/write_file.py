import os
from google.genai import types

def write_file(working_directory, file_path, content):
	
	abs_target = os.path.abspath(os.path.join(working_directory, file_path))
	abs_working = os.path.abspath(working_directory)
	parent_dir = os.path.dirname(abs_target)
	if not (abs_target == abs_working or abs_target.startswith(abs_working + os.sep)):
		return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
		
		
	try:
		os.makedirs(parent_dir, exist_ok=True)
		
		with open(abs_target, "w") as f:
			f.write(content)
		return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
	except Exception as e:
		return f"Error: {e}"

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="write to a file path within the directory, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="write content into a specific file within the directory, constrained to the working directory."),
            "content": types.Schema(
                type=types.Type.STRING,
                description="a string within a file."
            ),
        },
    ),
)

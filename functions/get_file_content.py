import os
from config import MAX_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):
	abs_path = os.path.join(working_directory, file_path)
	working_dir_path = os.path.abspath(working_directory)
	file_abs_path = os.path.abspath(abs_path)
	if not file_abs_path.startswith(working_dir_path):
		return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
	if not os.path.isfile(file_abs_path):
                return f'Error: File not found or is not a regular file: "{file_path}"'
	try:
		with open(abs_path, "r") as f:
			content = f.read()
	except Exception as e:
		return f"Error: {e}"

	# python
	if len(content) > MAX_CHARS:
    		note = f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
    		return content[:MAX_CHARS] + note
	return content

schema_get_file_content = types.FunctionDeclaration(
        name="get_file_content",
        description="Retrieve the content of a file in the specified directory, constrained to the working directory.",
        parameters=types.Schema(
                type=types.Type.OBJECT,
                properties={
                        "file_path": types.Schema(
                                type=types.Type.STRING,
                                description="The path to a specified file, constrained to the working directory.",
                        ),
                },
        ),
)

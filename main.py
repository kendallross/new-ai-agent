from config import MAX_ITERS
import os
import sys
from google import genai
from google.genai import types
from dotenv import load_dotenv
from prompts import system_prompt
from functions.call_function import call_function, available_functions


def main():
	print("Hello from new-ai-agent!")

	load_dotenv()
	api_key = os.environ.get("GEMINI_API_KEY")

	if len(sys.argv) < 2:
		print(F"error: missing prompt")
		sys.exit(1)

	client = genai.Client(api_key=api_key)

	prompt = sys.argv[1]
	verbose = ("--verbose" in sys.argv[2:])
	messages = [
	types.Content(role="user", parts=[types.Part(text=prompt)]),
	]

	iters = 0
	while True:
		iters += 1
		if iters > MAX_ITERS:
			print(f"Maximum iterations ({MAX_ITERS}) reached.")
			sys.exit(1)

		try:
			final_response = generate_content(client, messages, verbose)
			if final_response:
				print("Final response:")
				print(final_response)
				break
		except Exception as e:
			print(f"Error in generate_content: {e}")
			break


def generate_content(client, messages, verbose):
	response=client.models.generate_content(
	model="gemini-2.0-flash-001",
	contents=messages,
	config=types.GenerateContentConfig(tools=[available_functions],system_instruction=system_prompt),
)

	if response.candidates:
		for candidate in response.candidates:
			function_call_content = candidate.content
			messages.append(function_call_content)
	
	if not response.function_calls and response.text:
		return response.text
		
	function_responses = []
	for function_call_part in response.function_calls:
		function_call_result = call_function(function_call_part, verbose)

		if (
			not function_call_result.parts
			or not function_call_result.parts[0].function_response.response
		):
			raise Exception("empty function call result")
		if verbose:
			print(f"->{function_call_result.parts[0].function_response.response}")
		function_responses.append(function_call_result.parts[0])

	if not function_responses:
		raise Exception("no function responses generated, exiting.")

	messages.append(
		types.Content(
			role="user",
			parts=function_responses,
		)
	)

if __name__ == "__main__":
	main()

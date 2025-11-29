# python
from functions.get_file_content import get_file_content
from functions.run_python_file import run_python_file
from functions.write_file import write_file
def show(title, result):
    print(f"Result for {title}:")
    if "\n" in result:
        for line in result.splitlines():
            print(f" {line}")
    else:
        print(f"    {result}")

if __name__ == "__main__":
    


	def test():
    		result = run_python_file("calculator", "main.py")
    		print(result)

    		result = run_python_file("calculator", "tests.py")
    		print(result)

    		result = run_python_file("calculator", "../main.py")
    		print(result)

    		result = run_python_file("calculator", "nonexistent.py")
    		print(result)

    		result = run_python_file("calculator", "lorem.txt")
    		print(result)


if __name__ == "__main__":
    test()

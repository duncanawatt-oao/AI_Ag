import os
from functions.run_python_file import run_python_file


test_cases = [ ("calculator", "main.py", None, "case 1"),
              ("calculator", "main.py", "3+5", "case 2"),
              ("calculator", "tests.py", None, "case 3"),
              ("calculator", "../main.py", None, "case 4"),
              ("calculator", "nonexistent.py", None, "case 5"),
              ("calculator", "lorem.txt", None, "case 6"),
]

print("Test script running...")

def testytest():

    for path, file, arg, case_no in test_cases:
        print(f"Now testing test {case_no} \n ")
        if arg:
            test_res = run_python_file(path, file, arg)
        else:
            test_res = run_python_file(path, file)

        print(test_res)






testytest()
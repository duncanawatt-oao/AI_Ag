
import os

from functions.get_file_content import get_file_content

print("Starting tests...")

test_cases = [("calculator", "lorem.txt"),
              ("calculator", "main.py"),
              ("calculator", "pkg/calculator.py"),
              ("calculator", "/bin/cat"),
              ("calculator", "pkg/does_not_exist.py")
]
               


def testytest():

    print("Test beginning... \n")
    for case in test_cases:
        print(f"Now testing : {case[0]}, {case[1]}")
        test_string = get_file_content(case[0], case[1])

        
        print(f"Test string chars: {len(test_string)}")
        if case[1] == "lorem.txt":
            if "...File " in test_string and "truncated at" in test_string:
                print(test_string[-60:])
            else:
                print("No 'truncated' message found")
            print("\n ")

        else:
            print(test_string + "\n ")
            
    #print(f"Tail of text: {test_string[-120:]}")


def main():
    testytest()


main()
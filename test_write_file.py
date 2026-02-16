import os
from functions.write_file import write_file

print("Test program running...")



def testytest():

    print("Starting tests... \n ")

    result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    print(result + "\n ")

    result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    print(result + "\n ")
    
    result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    print(result + "\n ")


testytest()
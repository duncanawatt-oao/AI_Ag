from functions.get_files_info import get_files_info

def pr_res(res):
    if res.startswith("Error:"):
        print(f"    {res}")
    else:
        print("  " + res.replace("\n", "\n  "))

print("Result for current directory:")
result = get_files_info("calculator", ".")
pr_res(result)

print("Result for 'pkg' directory:")
result = get_files_info("calculator", "pkg")
pr_res(result)

print("Result for '/bin' directory:")
result = get_files_info("calculator", "/bin")
pr_res(result)

print("Result for '../' directory:")
result = get_files_info("calculator", "../")
pr_res(result)
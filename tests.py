from functions.run_python_file import run_python_file

def main():
    print("Testing run_python_file function:\n")
    
    # Test 1: Run main.py without arguments (should show usage)
    print('run_python_file("calculator", "main.py"):')
    result1 = run_python_file("calculator", "main.py")
    print(result1)
    print("\n" + "="*50 + "\n")
    
    # Test 2: Run main.py with calculation
    print('run_python_file("calculator", "main.py", ["3 + 5"]):')
    result2 = run_python_file("calculator", "main.py", ["3 + 5"])
    print(result2)
    print("\n" + "="*50 + "\n")
    
    # Test 3: Run tests.py
    print('run_python_file("calculator", "tests.py"):')
    result3 = run_python_file("calculator", "tests.py")
    print(result3)
    print("\n" + "="*50 + "\n")
    
    # Test 4: Attempt to run file outside working directory
    print('run_python_file("calculator", "../main.py"):')
    result4 = run_python_file("calculator", "../main.py")
    print(result4)
    print("\n" + "="*50 + "\n")
    
    # Test 5: Attempt to run non-existent file
    print('run_python_file("calculator", "nonexistent.py"):')
    result5 = run_python_file("calculator", "nonexistent.py")
    print(result5)
    print("\n" + "="*50 + "\n")
    
    # Test 6: Attempt to run non-Python file
    print('run_python_file("calculator", "lorem.txt"):')
    result6 = run_python_file("calculator", "lorem.txt")
    print(result6)

if __name__ == "__main__":
    main()

from google.genai import types
from functions.implementations import (
    get_files_info,
    get_file_content,
    run_python_file,
    write_file
)

# Dictionary mapping function names to actual functions
FUNCTION_MAP = {
    "get_files_info": get_files_info,
    "get_file_content": get_file_content,
    "run_python_file": run_python_file,
    "write_file": write_file,
}

def call_function(function_call_part, verbose=False):
    """
    Calls a function based on the FunctionCall part and returns a Content object with the result.
    """
    function_name = function_call_part.name
    args = dict(function_call_part.args)  # Convert to regular dict
    
    if verbose:
        print(f"Calling function: {function_name}({args})")
    else:
        print(f" - Calling function: {function_name}")
    
    # Check if function exists
    if function_name not in FUNCTION_MAP:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )
    
    # Get the function
    function = FUNCTION_MAP[function_name]
    
    try:
        # Call the function with the provided arguments
        function_result = function(**args)
        
        # Return the result as a Content object
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"result": function_result},
                )
            ],
        )
    except Exception as e:
        # Handle any exceptions during function execution
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Function execution failed: {str(e)}"},
                )
            ],
        )

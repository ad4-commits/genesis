import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Import all schemas and the call_function method
from functions.schemas import (
    schema_get_files_info,
    schema_get_file_content, 
    schema_run_python_file,
    schema_write_file
)
from functions.function_caller import call_function

# Load environment variables from .env file
load_dotenv()

system_prompt = """
You are a helpful AI coding agent that can explore codebases and answer questions.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories to understand the project structure
- Read file contents to examine code and documentation
- Execute Python files with optional arguments to test functionality
- Write or overwrite files to make changes or create test files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.

Use a systematic approach: first explore the project structure, then examine relevant files, and finally answer the user's question based on your findings.
"""

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file, 
        schema_write_file,
    ]
)

def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py 'your query' [--verbose]")
        return
    
    query = sys.argv[1]
    verbose = "--verbose" in sys.argv
    
    # Check if API key is set
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Error: GEMINI_API_KEY environment variable is not set")
        print("Please set it in your .env file or environment variables")
        return
    
    client = genai.Client(api_key=api_key)
    
    # Initialize messages list with system prompt and user query
    messages = [
        types.Content(role="user", parts=[types.Part.from_text(text=query)])
    ]
    
    max_iterations = 20
    iteration = 0
    
    try:
        while iteration < max_iterations:
            iteration += 1
            
            if verbose:
                print(f"\n--- Iteration {iteration} ---")
            
            # Generate content with current message history
            response = client.models.generate_content(
                model="gemini-2.0-flash-exp",
                contents=messages,
                config=types.GenerateContentConfig(
                    tools=[available_functions],
                    system_instruction=system_prompt
                )
            )
            
            # Check if we have candidates (function calls)
            if response.candidates:
                for candidate in response.candidates:
                    if candidate.content:
                        # Add the candidate's content to messages
                        messages.append(candidate.content)
                        
                        if verbose:
                            print(f"Added candidate content to messages")
            
            # Check for function calls
            if response.function_calls:
                function_responses = []
                
                for function_call_part in response.function_calls:
                    # Call the function and get the result as a Content object
                    function_call_result = call_function(function_call_part, verbose=verbose)
                    
                    # Verify the response structure
                    if (not function_call_result.parts or 
                        not function_call_result.parts[0].function_response or 
                        not function_call_result.parts[0].function_response.response):
                        raise ValueError("Invalid function response structure")
                    
                    # Print the result if verbose mode is enabled
                    if verbose:
                        response_data = function_call_result.parts[0].function_response.response
                        print(f"-> {response_data}")
                    
                    # Add function response to our list
                    function_responses.append(function_call_result)
                
                # Add all function responses to messages as user role
                for function_response in function_responses:
                    messages.append(function_response)
                
                if verbose:
                    print(f"Added {len(function_responses)} function responses to messages")
                
                # Continue to next iteration to process function results
                continue
            
            # If we get here, there are no function calls - we have a final text response
            if response.text:
                print(f"\nFinal response:")
                print(response.text)
                break
            
            # Safety check - if we get here without text or function calls, break
            if iteration >= max_iterations:
                print("Reached maximum iterations without final response")
                break
                
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()

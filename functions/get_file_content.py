import os
from functions.config import MAX_FILE_SIZE

def get_file_content(working_directory, file_path):
    try:
        # Create full path and validate it stays within working directory
        full_path = os.path.join(working_directory, file_path)
        abs_working_dir = os.path.abspath(working_directory)
        abs_target_path = os.path.abspath(full_path)
        
        # Check if the target path is within the working directory
        if not abs_target_path.startswith(abs_working_dir):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        # Check if the path exists and is a file
        if not os.path.exists(abs_target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        if not os.path.isfile(abs_target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        # Read the file content
        with open(abs_target_path, 'r', encoding='utf-8') as file:
            content = file.read()
        
        # Truncate if necessary
        if len(content) > MAX_FILE_SIZE:
            content = content[:MAX_FILE_SIZE] + f'\n[...File "{file_path}" truncated at {MAX_FILE_SIZE} characters]'
        
        return content
        
    except Exception as e:
        return f"Error: {str(e)}"

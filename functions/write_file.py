import os
from functions.config import MAX_FILE_SIZE

def write_file(working_directory, file_path, content):
    try:
        # Create full path and validate it stays within working directory
        full_path = os.path.join(working_directory, file_path)
        abs_working_dir = os.path.abspath(working_directory)
        abs_target_path = os.path.abspath(full_path)
        
        # Check if the target path is within the working directory
        if not abs_target_path.startswith(abs_working_dir):
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
        # Create directory if it doesn't exist
        dir_path = os.path.dirname(abs_target_path)
        if dir_path and not os.path.exists(dir_path):
            os.makedirs(dir_path, exist_ok=True)
        
        # Write the file content
        with open(abs_target_path, 'w', encoding='utf-8') as file:
            file.write(content)
        
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        
    except Exception as e:
        return f"Error: {str(e)}"

import os
import subprocess
from pathlib import Path

# Define the working directory - point to your existing calculator directory
WORKING_DIRECTORY = "./calculator"

def get_files_info(directory: str = ".") -> str:
    """
    Lists files in the specified directory along with their sizes.
    Constrained to the working directory for security.
    """
    try:
        working_dir = os.path.abspath(WORKING_DIRECTORY)
        target_path = Path(working_dir) / directory
        target_path = target_path.resolve()
        
        if not str(target_path).startswith(working_dir):
            return "Error: Cannot access paths outside working directory"
        
        if not target_path.exists():
            return f"Error: Directory '{directory}' does not exist"
        
        if not target_path.is_dir():
            return f"Error: '{directory}' is not a directory"
        
        items = sorted(os.listdir(target_path))
        if not items:
            return f"Directory '{directory}' is empty"
        
        result = []
        result.append(f"Contents of: {directory}")
        result.append("-" * 40)
        
        for item in items:
            item_path = target_path / item
            if item_path.is_dir():
                result.append(f"[DIR]  {item}/")
            else:
                size = item_path.stat().st_size
                result.append(f"[FILE] {item} ({size} bytes)")
        
        return "\n".join(result)
        
    except PermissionError:
        return f"Error: Permission denied accessing '{directory}'"
    except Exception as e:
        return f"Error: {str(e)}"

def get_file_content(file_path: str) -> str:
    """
    Reads and returns the contents of a specified file.
    """
    try:
        working_dir = os.path.abspath(WORKING_DIRECTORY)
        target_path = Path(working_dir) / file_path
        target_path = target_path.resolve()
        
        if not str(target_path).startswith(working_dir):
            return "Error: Cannot access paths outside working directory"
        
        if not target_path.exists():
            return f"Error: File '{file_path}' does not exist"
        
        if not target_path.is_file():
            return f"Error: '{file_path}' is not a file"
        
        with open(target_path, 'r', encoding='utf-8') as file:
            content = file.read()
        
        return f"Contents of {file_path}:\n{'-'*40}\n{content}"
        
    except PermissionError:
        return f"Error: Permission denied reading '{file_path}'"
    except UnicodeDecodeError:
        return f"Error: Cannot read '{file_path}' as text (binary file)"
    except Exception as e:
        return f"Error: {str(e)}"

def run_python_file(file_path: str, args: str = "") -> str:
    """
    Executes a Python file with optional command-line arguments.
    """
    try:
        working_dir = os.path.abspath(WORKING_DIRECTORY)
        target_path = Path(working_dir) / file_path
        target_path = target_path.resolve()
        
        if not str(target_path).startswith(working_dir):
            return "Error: Cannot access paths outside working directory"
        
        if not target_path.exists():
            return f"Error: File '{file_path}' does not exist"
        
        if not target_path.is_file():
            return f"Error: '{file_path}' is not a file"
        
        if not target_path.suffix == '.py':
            return f"Error: '{file_path}' is not a Python file"
        
        # Build command
        cmd = ['python', str(target_path)]
        if args:
            cmd.extend(args.split())
        
        # Execute the Python file
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            cwd=working_dir,
            timeout=30  # 30 second timeout
        )
        
        output = []
        output.append(f"Output from running: {file_path} {args}")
        output.append("-" * 40)
        
        if result.stdout:
            output.append("STDOUT:")
            output.append(result.stdout)
        
        if result.stderr:
            output.append("STDERR:")
            output.append(result.stderr)
        
        if result.returncode != 0:
            output.append(f"Return code: {result.returncode}")
        
        return "\n".join(output)
        
    except subprocess.TimeoutExpired:
        return f"Error: Execution of '{file_path}' timed out after 30 seconds"
    except Exception as e:
        return f"Error: {str(e)}"

def write_file(file_path: str, content: str) -> str:
    """
    Writes or overwrites content to a specified file.
    """
    try:
        working_dir = os.path.abspath(WORKING_DIRECTORY)
        target_path = Path(working_dir) / file_path
        target_path = target_path.resolve()
        
        if not str(target_path).startswith(working_dir):
            return "Error: Cannot access paths outside working directory"
        
        # Create parent directories if they don't exist
        target_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Write the file
        with open(target_path, 'w', encoding='utf-8') as file:
            file.write(content)
        
        return f"Successfully wrote to '{file_path}'"
        
    except PermissionError:
        return f"Error: Permission denied writing to '{file_path}'"
    except Exception as e:
        return f"Error: {str(e)}"

import os
from pathlib import Path
from google.genai import types

def get_files_info(directory: str = ".") -> str:
    """
    Lists files in the specified directory along with their sizes.
    Constrained to the working directory for security.
    """
    try:
        working_dir = os.getcwd()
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

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

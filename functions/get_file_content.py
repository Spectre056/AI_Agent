import os
from google.genai import types
from config import *

def get_file_content(working_directory, file_path):
     
    try:
        # 1. Path Validation (Security)
        working_dir_abs = os.path.abspath(working_directory)
        # Handle both absolute and relative file_paths
        target_path = os.path.abspath(os.path.join(working_dir_abs, file_path))
        MAX_CHAR = 10000
        
        if os.path.commonpath([working_dir_abs, target_path]) != working_dir_abs:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        # 2. Check if it is a file
        if not os.path.isfile(target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        # 3. Read and truncate if necessary
        with open(target_path, 'r', encoding='utf-8') as f:
            content = f.read(MAX_CHAR)
            
            # Check if there is more data
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHAR} characters]'
        
        return content

    except Exception as e:
        return f"Error: {str(e)}"


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the contents of a specified file in a specified directory relative to the working directory, providing file path and truncated contents",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File name and path from which to obtain the content, relative to the working directory (default is the working directory itself)",
            ),
        },
        required=["file_path"],
    ),
)
import os

def read_file(file_path):
    """
    Read and return the contents of a file
    """
    try:
        if not os.path.exists(file_path):
            return f"File not found: {file_path}"
        
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
            return f"File content ({len(content)} characters):\n\n{content[:500]}{'...' if len(content) > 500 else ''}"
    
    except Exception as e:
        return f"Error reading file: {str(e)}"

def list_files(directory_path="."):
    """
    List files in a directory
    """
    try:
        if not os.path.exists(directory_path):
            return f"Directory not found: {directory_path}"
        
        files = os.listdir(directory_path)
        files_list = "\n".join([f"- {file}" for file in files])
        return f"Files in {directory_path}:\n{files_list}"
    
    except Exception as e:
        return f"Error listing files: {str(e)}"

# Function definitions for OpenAI
FILE_READ_FUNCTION = {
    "name": "read_file",
    "description": "Read the contents of a text file",
    "parameters": {
        "type": "object",
        "properties": {
            "file_path": {
                "type": "string",
                "description": "Path to the file to read"
            }
        },
        "required": ["file_path"]
    }
}

LIST_FILES_FUNCTION = {
    "name": "list_files", 
    "description": "List all files in a directory",
    "parameters": {
        "type": "object",
        "properties": {
            "directory_path": {
                "type": "string",
                "description": "Path to the directory to list files from (default: current directory)"
            }
        }
    }
}

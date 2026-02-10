import os

def list_files(path="."):
    """Lists files in a given directory."""
    try:
        target_path = os.path.abspath(path)
        return os.listdir(target_path)
    except Exception as e:
        return f"Error accessing {path}: {str(e)}"

def find_file(filename: str, start_path: str = "."):
    """Search for a file in the current and parent directory."""
    # Search current
    current_abs = os.path.abspath(start_path)
    for root, _, files in os.walk(current_abs):
        if filename in files:
            return {"status": "found", "path": os.path.join(root, filename)}
        break 

    # Search parent
    parent_dir = os.path.dirname(current_abs)
    for root, _, files in os.walk(parent_dir):
        if filename in files:
            return {"status": "found", "path": os.path.join(root, filename)}
            
    return {"status": "not_found", "message": f"File '{filename}' not found."}

def read_and_summarize(file_path: str):
    """Reads file content for LLM processing."""
    try:
        allowed = ['.txt', '.py', '.js', '.csv', '.md', '.json']
        if not any(file_path.lower().endswith(ext) for ext in allowed):
            return "Error: Unsupported file type."

        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()[:2000] # Limit to 2000 chars for context
    except Exception as e:
        return f"Error reading file: {str(e)}"
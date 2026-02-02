# tools.py
from mcp.server import Tool
import os

def list_files(path: str = ".") -> list[str]:
    """List files in a directory"""
    return os.listdir(path)

def read_file(path: str) -> str:
    """Read a text file"""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

list_files_tool = Tool.from_function(list_files)
read_file_tool = Tool.from_function(read_file)

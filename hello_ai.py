import sys  # Built-in module to inspect the running Python interpreter
from pathlib import Path  # Built-in module for clean cross-platform file paths

def check_environment() -> None:
    """Print basic environment details and verify script execution."""
    project_root = Path(__file__).resolve().parent  # Directory containing this .py script
    print("Script directory:", project_root)  # Show where this script is located
    print("Python version:", sys.version.split()[0])  # Show major.minor.patch version
    print("Interpreter path:", sys.executable)  # Show exact Python binary running this script

if __name__ == "__main__":
    # Run check_environment() only when this file is executed directly
    check_environment()
    
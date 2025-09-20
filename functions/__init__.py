from .weather import get_weather, WEATHER_FUNCTION
from .calculator import calculate, CALCULATOR_FUNCTION
from .file_ops import read_file, list_files, FILE_READ_FUNCTION, LIST_FILES_FUNCTION

# Available functions mapping
AVAILABLE_FUNCTIONS = {
    "get_weather": get_weather,
    "calculate": calculate, 
    "read_file": read_file,
    "list_files": list_files
}

# Function definitions for OpenAI API
FUNCTION_DEFINITIONS = [
    WEATHER_FUNCTION,
    CALCULATOR_FUNCTION,
    FILE_READ_FUNCTION,
    LIST_FILES_FUNCTION
]
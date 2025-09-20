import math
import re

def calculate(expression):
    """
    Safely evaluate mathematical expressions
    """
    try:
        # Remove any potentially dangerous characters
        expression = re.sub(r'[^0-9+\-*/().\s]', '', expression)
        
        # Replace common math functions
        expression = expression.replace('sin', 'math.sin')
        expression = expression.replace('cos', 'math.cos')
        expression = expression.replace('sqrt', 'math.sqrt')
        
        result = eval(expression)
        return f"Result: {result}"
    
    except Exception as e:
        return f"Error in calculation: {str(e)}"

# Function definition for OpenAI
CALCULATOR_FUNCTION = {
    "name": "calculate",
    "description": "Perform mathematical calculations including basic arithmetic and simple functions",
    "parameters": {
        "type": "object",
        "properties": {
            "expression": {
                "type": "string", 
                "description": "Mathematical expression to calculate (e.g., '2+2', '10*5', 'sqrt(16)')"
            }
        },
        "required": ["expression"]
    }
}
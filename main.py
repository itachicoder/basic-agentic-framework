from openai import OpenAI
import json
from config import OPENAI_API_KEY
from functions import AVAILABLE_FUNCTIONS, FUNCTION_DEFINITIONS

class SimpleAgent:
    def __init__(self):
        self.client = OpenAI(api_key=OPENAI_API_KEY)
        self.conversation_history = []
        self.functions = AVAILABLE_FUNCTIONS
        self.function_definitions = FUNCTION_DEFINITIONS
        
        print("🤖 Simple AI Agent initialized!")
        print("Available functions: weather, calculator, file operations")
        print("Type 'quit' or 'exit' to stop\n")
    
    def execute_function(self, function_name, arguments):
        """
        Execute a function call and return the result
        """
        try:
            if function_name in self.functions:
                function = self.functions[function_name]
                
                # Parse arguments if they're in string format
                if isinstance(arguments, str):
                    arguments = json.loads(arguments)
                
                # Call the function with unpacked arguments
                result = function(**arguments)
                return result
            else:
                return f"Error: Function '{function_name}' not found"
        
        except Exception as e:
            return f"Error executing {function_name}: {str(e)}"
    
    def chat(self, user_input):
        """
        Process user input and generate response with function calling
        """
        # Add user message to conversation history
        self.conversation_history.append({
            "role": "user", 
            "content": user_input
        })
        
        try:
            # Call OpenAI API with function definitions
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=self.conversation_history,
                tools=[{"type": "function", "function": func} for func in self.function_definitions],
                tool_choice="auto"
            )
            
            message = response.choices[0].message
            
            # Check if AI wants to call a function
            if message.tool_calls:
                # Add assistant's message with tool calls to conversation history
                self.conversation_history.append({
                    "role": "assistant",
                    "content": message.content,
                    "tool_calls": [
                        {
                            "id": tool_call.id,
                            "type": tool_call.type,
                            "function": {
                                "name": tool_call.function.name,
                                "arguments": tool_call.function.arguments
                            }
                        } for tool_call in message.tool_calls
                    ]
                })
                
                # Process each tool call
                for tool_call in message.tool_calls:
                    function_name = tool_call.function.name
                    function_args = tool_call.function.arguments
                    
                    print(f"🔧 Calling function: {function_name}")
                    print(f"📝 Arguments: {function_args}")
                    
                    # Execute the function
                    function_result = self.execute_function(function_name, function_args)
                    
                    # Add function result to conversation history with correct tool_call_id
                    self.conversation_history.append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": function_result
                    })
                
                # Get final response from AI based on function results
                final_response = self.client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=self.conversation_history
                )
                
                final_message = final_response.choices[0].message.content
                self.conversation_history.append({
                    "role": "assistant",
                    "content": final_message
                })
                
                return final_message
            
            else:
                # No function call needed, just return AI's response
                ai_response = message.content
                self.conversation_history.append({
                    "role": "assistant",
                    "content": ai_response
                })
                
                return ai_response
        
        except Exception as e:
            error_msg = f"Error: {str(e)}"
            print(f"❌ {error_msg}")
            return error_msg
    
    def clear_history(self):
        """
        Clear conversation history - useful for debugging
        """
        self.conversation_history = []
        print("🧹 Conversation history cleared!")
    
    def run(self):
        """
        Main chat loop
        """
        while True:
            try:
                user_input = input("\n👤 You: ").strip()
                
                if user_input.lower() in ['quit', 'exit', 'bye']:
                    print("👋 Goodbye!")
                    break
                
                if user_input.lower() == 'clear':
                    self.clear_history()
                    continue
                
                if not user_input:
                    continue
                
                print("🤖 Agent: ", end="")
                response = self.chat(user_input)
                print(response)
            
            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"❌ Unexpected error: {str(e)}")

if __name__ == "__main__":
    agent = SimpleAgent()
    agent.run()
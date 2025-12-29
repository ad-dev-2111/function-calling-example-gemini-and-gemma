import os
import json
from google import genai
from google.genai import types

# Import your function
from tool import add_two_number

# Setup API Key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=GEMINI_API_KEY)

MODEL_ID = 'gemma-3-27b-it'

def gemma_function_calling_with_manual_tool_execution():
    # 1. Define a system prompt that tells Gemma how to use tools.
    # Gemma 3 uses a specific format for tool calls often referred to as "ReAct" or JSON blocks.
    system_instruction = """
    You are a helpful assistant with access to the following functions:

    {
        "name": "add_two_number",
        "description": "Adds two numbers together.",
        "parameters": {
            "type": "object",
            "properties": {
                "a": {"type": "integer"},
                "b": {"type": "integer"}
            },
            "required": ["a", "b"]
        }
    }

    If you need to call a function, return ONLY a JSON object in this format:
    {"call": "function_name", "arguments": {"arg1": value}}

    Once you have the result, provide the final answer to the user.
    """

    user_prompt = "Add 5 and 3"

    # 2. First request: Ask Gemma to decide if a tool is needed
    response = client.models.generate_content(
        model=MODEL_ID,
        contents=f"{system_instruction}\n\nUser: {user_prompt}",
    )

    # 3. Parse the output and manually execute the tool
    text_output = response.text.strip()

    try:
        # Try to parse the response as JSON to see if it's a tool call
        call_data = json.loads(text_output)
        
        if "call" in call_data and call_data["call"] == "add_two_number":
            args = call_data["arguments"]
            # print(f"--- Gemma requested tool: add_two_number with {args} ---")
            
            # Execute the actual Python function
            result = add_two_number(**args)
            
            # 4. Second request: Send the result back to Gemma for a final answer
            final_response = client.models.generate_content(
                model=MODEL_ID,
                contents=(
                    f"{system_instruction}\n\n"
                    f"User: {user_prompt}\n"
                    f"Assistant: {text_output}\n"
                    f"Tool Result: {result}\n"
                    f"Final Answer:"
                ),
            )
            return final_response.text
        else:
            return text_output

    except json.JSONDecodeError:
        # If it's not JSON, Gemma just answered directly
        return text_output
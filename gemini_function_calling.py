import os
from google import genai
from google.genai import types
from tool import add_two_number

GEMINI_API_KEY=os.getenv("GEMINI_API_KEY")
MODEL_ID = 'gemini-flash-lite-latest'

client = genai.Client(api_key=GEMINI_API_KEY)

def gemini_function_calling_example():
  response = client.models.generate_content(
    model=MODEL_ID,
    contents="Add 5 and 3",
    config=types.GenerateContentConfig(
        tools=[add_two_number],
    ),
  )
  return response.text
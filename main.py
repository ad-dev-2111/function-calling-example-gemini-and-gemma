from gemini_function_calling import gemini_function_calling_example
from gemma_function_calling import gemma_function_calling_with_manual_tool_execution

def main():
    gemini_result = gemini_function_calling_example()
    print(f"Gemini Result: {gemini_result}")

    gemma_result = gemma_function_calling_with_manual_tool_execution()
    print(f"Gemma Result: {gemma_result}")


if __name__ == "__main__":
    main()
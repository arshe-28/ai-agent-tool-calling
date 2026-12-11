import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

from tools.calculator import calculator
from tools.file_reader import file_reader
from tools.api_lookup import api_lookup
from schemas import all_tools


# ==========================================
# 1. Load environment variables
# ==========================================

load_dotenv()


# ==========================================
# 2. Function Mapping
# ==========================================

available_functions = {
    "calculator": calculator,
    "file_reader": file_reader,
    "api_lookup": api_lookup
}


# ==========================================
# 3. Required Arguments
# ==========================================

required_arguments = {
    "calculator": ["expression"],
    "file_reader": ["filename"],
    "api_lookup": ["country"]
}


# ==========================================
# 4. Gemini Client Integration
# ==========================================

api_key = os.getenv("GEMINI_API_KEYS")

if not api_key:
    raise ValueError("GEMINI_API_KEYS not found in .env file")

client = genai.Client(api_key=api_key)

MODEL_NAME = "gemini-3.5-flash"


# ==========================================
# 5. Configure Available Tools
# ==========================================

gemini_tools = [
    types.Tool(function_declarations=all_tools)
]

config = types.GenerateContentConfig(
    tools=gemini_tools
)


# ==========================================
# 6. Tool Execution Function
# ==========================================

def execute_tool(function_name, arguments):

    # Check whether the tool exists
    if function_name not in available_functions:
        return {
            "success": False,
            "error": f"Tool '{function_name}' does not exist"
        }

    # Validate argument format
    if not isinstance(arguments, dict):
        return {
            "success": False,
            "error": "Tool arguments must be a dictionary"
        }

    # Check required arguments
    expected = required_arguments[function_name]

    missing = [
        arg for arg in expected
        if arg not in arguments
        or not isinstance(arguments[arg], str)
        or not arguments[arg].strip()
    ]

    if missing:
        return {
            "success": False,
            "error": f"Missing or invalid arguments: {missing}"
        }

    # Execute the requested function
    try:
        function = available_functions[function_name]

        result = function(**arguments)

        return result

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }


# ==========================================
# 7. Main Agent Loop
# ==========================================

def run_agent(user_question, max_iterations=5):

    # Store the conversation
    contents = [
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(text=user_question)
            ]
        )
    ]

    # Repeat the agent process
    for step in range(max_iterations):

        print(f"\n--- Agent Step {step + 1} ---")

        # Send the question to Gemini
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=contents,
            config=config
        )

        # Get Gemini's response
        model_response = response.candidates[0].content

        contents.append(model_response)

        # Identify tool requests
        function_calls = [
            part.function_call
            for part in model_response.parts
            if part.function_call
        ]

        # CASE 1: Gemini provides a final answer
        if not function_calls:

            final_answer = response.text

            print("\nFinal Answer:")
            print(final_answer)

            return final_answer

        # CASE 2: Gemini requests a tool
        for function_call in function_calls:

            function_name = function_call.name
            function_args = dict(function_call.args or {})

            print(f"\nTool Requested: {function_name}")
            print(f"Arguments: {function_args}")

            # Execute the requested tool
            tool_result = execute_tool(
                function_name,
                function_args
            )

            print(f"Tool Result: {tool_result}")

            # Send the tool result back to Gemini
            function_response = types.Part.from_function_response(
                name=function_name,
                response=tool_result
            )

            contents.append(
                types.Content(
                    role="user",
                    parts=[function_response]
                )
            )

    # Stop if maximum iterations are reached
    print("\nAgent stopped: Maximum iterations reached.")

    return "I couldn't complete the request within the allowed steps."
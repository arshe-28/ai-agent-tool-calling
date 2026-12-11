calculator_schema = {
    "name": "calculator",
    "description": "Performs mathematical calculations using a mathematical expression.",
    "parameters": {
        "type": "OBJECT",
        "properties": {
            "expression": {
                "type": "STRING",
                "description": "The mathematical expression to calculate."
            }
        },
        "required": ["expression"]
    }
}

file_reader_schema = {
    "name": "file_reader",
    "description": "Reads and retrieves the contents of a text file.",
    "parameters": {
        "type": "OBJECT",
        "properties": {
            "filename": {
                "type": "STRING",
                "description": "The name of the text file to read."
            }
        },
        "required": ["filename"]
    }
}

api_lookup_schema = {
    "name": "api_lookup",
    "description": "Retrieves information about a country, including its capital, region and population.",
    "parameters": {
        "type": "OBJECT",
        "properties": {
            "country": {
                "type": "STRING",
                "description": "The name of the country to look up."
            }
        },
        "required": ["country"]
    }
}

all_tools = [
    calculator_schema,
    file_reader_schema,
    api_lookup_schema
]
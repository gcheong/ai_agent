from google import genai
from google.genai import types
from functions.get_files_info import *
from functions.run_python_file import *
from functions.write_file import *

FUNCTIONS = {
    "get_file_content":get_file_content,
    "get_files_info":get_files_info,
    "write_file":write_file,
    "run_python_file":run_python_file,
}


def call_function(function_call_part, verbose=False):
    

    if not function_call_part.name in FUNCTIONS:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_call_part.name,
                    response={"error": f"Unknown function: {function_call_part.name}"},
                )
            ],
        )
    

    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")

    function_result = FUNCTIONS[function_call_part.name]("./calculator", **function_call_part.args)

    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_call_part.name,
                response={"result": function_result},
            )
        ],
    )

    
    
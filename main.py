# Sample order database

orders = {
    "A123": {
        "customer": "Riyaz",
        "product": "Laptop",
        "status": "Shipped"
    },
    "A124": {
        "customer": "Rahul",
        "product": "Mobile",
        "status": "Delivered"
    },
    "A125": {
        "customer": "Priya",
        "product": "Headphones",
        "status": "Processing"
    },
    "A126": {
        "customer": "Arun",
        "product": "Keyboard",
        "status": "Out for delivery"
    },
    "A127": {
        "customer": "Sneha",
        "product": "Mouse",
        "status": "Cancelled"
    },
    "A128": {
        "customer": "Kiran",
        "product": "Monitor",
        "status": "Shipped"
    }
}


# Function to look up order status

def lookup_order_status(order_id: str) -> dict:

    if order_id in orders:
        return orders[order_id]

    else:
        return {"status": "Not found"}

# Tool schema

from google.genai import types

lookup_order_tool = types.FunctionDeclaration(
    name="lookup_order_status",
    description="Look up the current status and details of an order using its order ID.",
    parameters={
        "type": "object",
        "properties": {
            "order_id": {
                "type": "string",
                "description": "The unique ID of the order, such as A123."
            }
        },
        "required": ["order_id"]
    }
)

tool = types.Tool(
    function_declarations=[lookup_order_tool]
)


# Connect to Gemini

import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

# Send user question to Gemini

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="What is the status of order Z999?",
    config=types.GenerateContentConfig(
        tools=[tool]
    )
)

# Execute the requested function and send result back to Gemini

for function_call in response.function_calls:

    print("Function Name:", function_call.name)
    print("Function Arguments:", function_call.args)

    if function_call.name == "lookup_order_status":

        order_id = function_call.args["order_id"]

        result = lookup_order_status(order_id)

        print("Tool Result:", result)

        # Prepare the tool response
        function_response = types.Part.from_function_response(
            name=function_call.name,
            response={"result": result}
        )

        # Send the result back to Gemini
        final_response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=[
                "What is the status of order Z999?",
                response.candidates[0].content,
                types.Content(
                    role="user",
                    parts=[function_response]
                )
            ],
            config=types.GenerateContentConfig(
                tools=[tool]
            )
        )

        print("\nGemini's Final Answer:")
        print(final_response.text)

# Inspect Gemini's function call

for function_call in response.function_calls:
    print("Function Name:", function_call.name)
    print("Function Arguments:", function_call.args)
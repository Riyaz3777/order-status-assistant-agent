# Order Status Assistant Agent

A beginner-friendly AI agent built using Python and the Google Gemini API. It uses function calling to retrieve order information from a sample Python database and responds to users in natural language.

## Features

- Retrieves order details using an order ID.
- Uses Gemini function calling to decide when to call the Python tool.
- Handles existing and non-existing order IDs.
- Returns results in natural language.

## Technologies Used

- Python 3.12
- Google Gemini API
- Google GenAI Python SDK
- python-dotenv

## Project Structure

```text
order_status_agent/
│
├── main.py
├── .env
├── .gitignore
└── README.md
```

## Setup and Installation

1. Clone the repository.
2. Install the required packages:

```bash
py -m pip install google-genai python-dotenv
```

3. Create a `.env` file and add your Gemini API key:

```text
GEMINI_API_KEY=your_api_key_here
```

4. Run the application:

```bash
py main.py
```

## Sample Output

**Existing order:**

```text
Order A123 belongs to Riyaz.
Product: Laptop
Status: Shipped
```

**Non-existing order:**

```text
I'm sorry, but I couldn't find an order with the ID "Z999".
```

## Learning Outcome

This project demonstrates the basic tool-calling workflow between a Large Language Model and Python functions.
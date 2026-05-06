from google.adk.agents import Agent

def calculator(expression: str) -> dict:
    """Simple calculator tool."""

    try:
        result = eval(expression)
        return {"result": result}
    except Exception as e:
        return {"error": str(e)}

# Test locally without Gemini
if __name__ == "__main__":
    while True:
        user_input = input("Enter math expression: ")

        if user_input.lower() == "exit":
            break

        response = calculator(user_input)
        print(response)
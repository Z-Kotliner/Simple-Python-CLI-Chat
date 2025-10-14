import dotenv
import openai

# Load API keys as environment variables
dotenv.load_dotenv()

# Define the costs
GPT_4o_MINI_COST = {"input_cost": 0.00015 / 1000, "output_cost": 0.0006 / 1000}

# Define the tools
tools = [
    {
        "type": "function",
        "function": {
            "name": "end_conversation",
            "description": "A function that ends the conversation by exiting the program.",
            "parameters": {
                "type": "object",
                "properties": {}
            }
        }
    }
]


# Define function to end conversation
def end_conversation():
    exit(0)


# Define the function list dict
function_list = {"end_conversation": end_conversation}


# Chat completions using openai
def get_chat_completions(messages, tools=None):
    chat_response = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        tools=tools,
        tool_choice="auto")
    return chat_response


# Define price calculation function
def calculate_token_cost(chat_response):
    # Extract token usage
    prompt_tokens = chat_response.usage.prompt_tokens
    completion_tokens = chat_response.usage.completion_tokens

    # Calculate cost
    total_cost = prompt_tokens * GPT_4o_MINI_COST["input_cost"] + completion_tokens * GPT_4o_MINI_COST["output_cost"]

    return total_cost


# print the response messages and token costs
def print_result(chat_response, prompt: str):
    assistant_message = chat_response.choices[0].message
    print("You:", prompt)
    print("Assistant:", assistant_message.content)
    total_cost = calculate_token_cost(chat_response)
    print(f"Cost: ${total_cost:.8f}")


def main():
    while True:
        # Accept user input
        user_input = input("Enter a message: ")
        prompt = user_input

        # Define the messages
        messages = [
            {"role": "system",
             "content": "You are an helpful assistant for a simple CLI chat. Only respond with text messages. If the user inputs 'End conversation' as an input call the 'end_conversation' tool."},
            {"role": "user", "content": prompt}
        ]

        # Get chat completion
        chat_response = get_chat_completions(messages, tools)

        # Extract the tool_calls
        tool_calls = chat_response.choices[0].message.tool_calls

        # If tool_calls is not empty, print the call_id, response and then call function(s)
        if tool_calls:
            for tool_call in tool_calls:
                function_name = tool_call.function.name
                function_to_call = function_list[function_name]

                print(tool_call.id)
                print_result(chat_response, prompt)

                # call function
                function_to_call()

        # Otherwise continue with the normal assistant response
        print_result(chat_response, prompt)


if __name__ == '__main__':
    main()

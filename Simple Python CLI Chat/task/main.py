from idlelib.autocomplete import completion_kwds

import dotenv
import openai

# Load API keys as environment variables
dotenv.load_dotenv()

# Define the costs
GPT_4o_MINI_COST = {"input_cost": 0.00015 / 1000, "output_cost": 0.0006 / 1000}

# Define the messages for sytem and user role
input = input("Enter a message: ")
prompt = input

# Define the messages
messgs = [
    {"role": "system",
     "content": "You are an helpful assistant for a simple CLI chat. Only respond with text messages. Get creative with the answers!"},
    {"role": "user", "content": prompt}
]

# Create chat completion using openai
chat_response = openai.chat.completions.create(model="gpt-4o-mini", messages=messgs)

# Extract token usage
prompt_tokens = chat_response.usage.prompt_tokens
completion_tokens =  chat_response.usage.completion_tokens

# Calculate cost
total_cost = prompt_tokens * GPT_4o_MINI_COST["input_cost"] + completion_tokens * GPT_4o_MINI_COST["output_cost"]

# Output the response
assistant_message = chat_response.choices[0].message.content
print("You:", prompt)
print("Assistant:", assistant_message)
print(f"Cost: ${total_cost:.8f}")

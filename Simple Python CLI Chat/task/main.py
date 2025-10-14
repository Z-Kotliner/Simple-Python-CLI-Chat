import dotenv
import openai

# Load API keys as environment variables
dotenv.load_dotenv()

# Define the messages for sytem and user role
prompt = "What are you?"
messgs = [
    {"role": "system",
     "content": "You are an helpful assistant for a simple CLI chat. Only respond with text messages. Get creative with the answers!"},
    {"role": "user", "content": prompt}
]

# Create chat completion using openai
chat_response = openai.chat.completions.create(model="gpt-4o-mini", messages=messgs)

# Output the response
assistant_message = chat_response.choices[0].message.content
print("You:", prompt)
print("Assistant:", assistant_message)

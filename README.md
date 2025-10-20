# Simple Python CLI Chat

The **Simple Python CLI Chat** is a simple Python **Command-Line Interface (CLI)** chat program designed to help you get started with the **OpenAI API** — specifically the **Chat Completions API**.  

This program demonstrates how to send and receive messages, maintain conversational context,call functions with **GPT models** directly from the command line, and even **calculate token usage and cost** for every interaction.

---

## Features

-  **Interactive CLI Chat Interface** — Talk to the AI directly from your terminal.
-  **OpenAI API Integration** — Uses the Chat Completions API for natural and dynamic responses.
-  **Function Calling Support** — Demonstrates how GPT models can call and use external Python functions.
-  **Token Usage & Cost Tracking** — Calculates the total tokens (input + output) and estimated cost of each chat interaction.
-  **Lightweight & Beginner-Friendly** — Minimal dependencies and clean, readable Python code.

---

## Tools and Technologies

- **Python 3.9+**
- **OpenAI API** — Provides the Chat Completions endpoint used for generating AI responses.
- **dotenv** — For managing environment variables securely.
- **JSON** — For managing structured responses from the API.

---

## Requirements

- Set up your environment variables by creating a .env file. 

   ```bash
   OPENAI_API_KEY=your-openai-api-key
Replace your-openai-api-key with your actual OPENAI API key.

---
## Usage

- Run the assistant from your terminal:
   
    ```bash
    python main.py

- Then chat freely:

    ```bash
    Enter a message: What is 5 + 10?
    You: What is 5 + 10?
    Assistant: 5 + 10 equals 15.
    Cost: $0.00001860
    
    Enter a message: Hi! Can you help me study Maths?
    You: Hi! Can you help me study Maths?
    Assistant: Of course! What specific math topic or problem do you need help with?
    Cost: $0.00002235
    Enter a message: 

- To exit, simply type:
    ```bash
    You: End conversation
  
---

This project was done as part of the fulfilment of the topics of 'Introduction to AI Engineering with Python' HyperSkill course.
#### Learn more at:
https://hyperskill.org/projects/478
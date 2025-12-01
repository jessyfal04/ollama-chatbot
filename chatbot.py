from ollama import Client

# Define the URL for Ollama's API
client = Client(
  host='https://ollama.jessyfal04.dev/',
)

# Function to interact with the Ollama API in streaming mode
def get_response_from_ollama_stream(prompt):
    # Create the request payload
    stream = client.chat(
        model='llama3.2:1b',
        messages=[{'role': 'user', 'content': prompt}],
        stream=True,
    )

    try:
        print(f"Chatbot: ", end="")
        for chunk in stream:
            print(chunk['message']['content'], end='', flush=True)
        print()
        
    except Exception as e:
        # Handle any connection issues
        print(f"An error occurred: {e}")

# Main chatbot loop
def start_chat():
    print("Chatbot is ready! Type 'exit' to end the session.")

    while True:
        user_input = input("You: ")

        if user_input.lower() == 'exit':
            print("Goodbye!")
            break

        get_response_from_ollama_stream(user_input)

# Run the chatbot
if __name__ == "__main__":
    start_chat()

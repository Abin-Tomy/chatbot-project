import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def main():
    print("Simple Chatbot (type 'quit' to exit)")
    
    # Initialize conversation history
    conversation_history = [
        {"role": "system", "content": "You are a helpful assistant."}
    ]
    
    while True:
        # Get user input
        user_input = input("You: ").strip()
        
        # Check for exit conditions
        if user_input.lower() in ['quit', 'exit']:
            print("Goodbye!")
            break
        
        # Skip empty input
        if not user_input:
            continue
        
        # Add user message to conversation history
        conversation_history.append({"role": "user", "content": user_input})
        
        try:
            # Send request to OpenAI API
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=conversation_history,
                max_tokens=150,
                temperature=0.7
            )
            
            # Get the chatbot's response
            bot_response = response.choices[0].message.content
            
            # Add bot response to conversation history
            conversation_history.append({"role": "assistant", "content": bot_response})
            
            # Display the response
            print(f"Bot: {bot_response}")
            
        except Exception as e:
            print(f"Error: {e}")
            print("Please check your API key and internet connection.")

if __name__ == "__main__":
    main()
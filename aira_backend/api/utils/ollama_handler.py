import ollama

def get_ollama_response(prompt):
    """
    Sends the user's message to Ollama (Phi-3 or LLaMA) and returns AI response.
    """
    try:
        response = ollama.chat(model='phi3', messages=[{'role': 'user', 'content': prompt}])
        return response['message']['content']
    except Exception as e:
        return f"Error connecting to Ollama: {str(e)}"

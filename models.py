import os
from huggingface_hub import InferenceClient

def get_model_response(model_name, prompt):
    """Get response from Hugging Face Inference API (free cloud API)"""
    try:
        api_key = os.getenv('HUGGINGFACE_API_KEY')
        if not api_key:
            return "Error: HUGGINGFACE_API_KEY not found in .env"
        
        client = InferenceClient(api_key=api_key)
        
        # Use Hugging Face's free models
        response = client.text_generation(
            prompt=prompt,
            model=model_name,
            max_new_tokens=200
        )
        
        return response
    except Exception as e:
        return f"Error: {str(e)}"

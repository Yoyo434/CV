from huggingface_hub import InferenceClient
from config import HF_API_KEY
from colorama import Fore, Style, init

init(autoreset=True)
default_model = "google/pegasus-xsum"

def query(payload, model_name=default_model):
    """Summarize text using selected huggingface model."""
    client = InferenceClient(model=model_name, provider="auto", token=HF_API_KEY)
    return client.sumarization(payload["inputs"], parameters=payload.get("parameters"))

def summarize_text(text, min_length, max_length, model_name=default_model):
    payload={
        "inputs": text,
        "parameters": {"min_length": min_length,"max_length": max_length},
    }
    print(Fore.BLUE
          +Style.BRIGHT
          +f"\n???? Performing AI summarization using model: {model_name}")
    result = query(payload, model_name=model_name)

    if isinstance(result, str) and result:
        return result
    print(Fore.RED +"\n❌ Error in summarization response.")
    return None

if __name__ == "__main__":
    print(Fore.YELLOW +Style.BRIGHT +"???? Hi there! What's your name?")
    user_name= input("Your name: ").strip()
    if not user_name:
        user_name = "User"
    print(Fore.GREEN +f"Welcome, {user_name}! Let's give your text some AI summarization magic! ✨")

    print(Fore.YELLOW +Style.BRIGHT +"\nPlease enter the text you want to summarize:")
    user_text = input("> `").strip()
    
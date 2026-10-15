from huggingface_hub import InferenceClient
from config import HF_API_KEY
from colorama import Fore, Style, init

init(autoreset=True)
default_model = "google/pegasus-xsum"

def query(payload, model_name=default_model):
    """Summarize text using selected huggingface model."""
    client = InferenceClient(model=model_name, provider="auto", token=HF_API_KEY)
    params = payload.get("parameters", {}) or {}

    try:
        # call with the expected signature: inputs + parameters dict
        result = client.summarization(inputs=payload["inputs"], parameters=params)
    except Exception as e:
        # log or print the error (you can adjust logging as needed)
        print(Fore.RED + f"\n❌ Summarization request failed: {e}")
        return None

    # handle a few possible response shapes returned by different HF backends
    if isinstance(result, str) and result:
        return result
    if isinstance(result, list) and result:
        first = result[0]
        if isinstance(first, dict):
            for key in ("summary_text", "generated_text", "text"):
                if key in first and first[key]:
                    return first[key]
        # fallback to stringifying the first item
        return str(first)
    if isinstance(result, dict):
        for key in ("summary_text", "generated_text", "text"):
            if key in result and result[key]:
                return result[key]
        return str(result)

    return None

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
    
    if not user_text:
        print(Fore.RED +"\n❌ No text provided. Exiting the program.")
    else:
        print(Fore.YELLOW +"\nEnter the model name you want to use(e.g., facebook/bart-large-cnn):")
        model_choice = input("Model name (press Enter for default): ").strip()
        if not model_choice:
            model_choice = default_model

        print(Fore.YELLOW +"\nChoose your summarization style:")
        print("1.Standard Summary(Quick and concise)")
        print("2.Enhanced Summary(More detailed and refined)")
        style_choice = input("Enter 1 or 2 (default is 1): ").strip()
        if style_choice == "2":
            min_length=80
            max_length=200
            print(Fore.BLUE+"Enhancing summarization progress... ????")
        else:
            min_length=50
            max_length=150
            print(Fore.BLUE+"Performing standard summarization... ????")

        summary=summarize_text(
            user_text,
            min_length,
            max_length,
            model_name=model_choice,
        )

        if summary:
            print(
                Fore.GREEN
                +Style.BRIGHT
                +f"\n???? AI Summarization output for {user_name}:"
            )
            print(Fore.GREEN+ summary)
        else:
            print(Fore.RED +"\n❌ Summarization failed. Please try again.")
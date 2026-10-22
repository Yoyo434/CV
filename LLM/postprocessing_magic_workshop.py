from huggingface_hub import InferenceClient
from PIL import Image,ImageEnhance, ImageFilter
from config import HF_API_KEY

MODELS=[
    "black-forest-labs/FLUX.1-schnell",
    "stabilityai/stable-diffusion-xl-base-1.0",
    "stable-diffusion-v1-5/stable-diffusion-v1-5",
    "CompVis/stable-diffusion-v1-4",
]

def generate_image_from_text(prompt):
    """prompt => PIL.Image (or raises an exception)"""
    last_err=None

    for model in MODELS:
        try:
            client = InferenceClient(model=model, provider="auto", token=HF_API_KEY, timeout=120)
            return client.text_to_image(prompt)
        except Exception as e:
            last_err=e
    if last_err is not None:
        raise RuntimeError(f"All models failed to generate image. Last error: {last_err}")
    raise RuntimeError("No image generation models available.")

def postprocess_image(image):
    """Returns a post-processed PIL.Image"""
    image=ImageEnhance.Brightness(image).enhance(1.2)
    image=ImageEnhance.Contrast(image).enhance(1.3)
    return image.filter(ImageFilter.GaussianBlur(radius=2))

def main():
    print("This program generates an image from a text prompt and applies post-processing.")
    print("Type 'exit' to quit.")

    while True:
        user_input = input("Enter a text prompt: ")
        if user_input.lower() == 'exit':
            print("Exiting the program.")
            break

        try:
            print("Generating image...")
            image = generate_image_from_text(user_input)
            print("Post-processing image...")
            processed_image = postprocess_image(image)
            processed_image.show()

            save_option = input("Do you want to save the image? (yes/no): ").strip().lower()
            if save_option == 'yes':
                file_name= input("Enter the filename to save the image: ").strip()
                processed_image.save(f"{file_name}.png")
                print(f"Image saved as {file_name}.png\n")

            print("_" * 80+"\n")
        except Exception as e:
            print(f"Error: {e}\n")

if __name__ == "__main__":
    main()
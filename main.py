from PIL import ImageEnhance, ImageFilter
from config import HF_KEY
from huggingface_hub import InferenceClient

client =InferenceClient(api_key=HF_KEY)

def generate_image_from_text(prompt):
    return client.text_to_image(
        prompt,
        model="stabilityai/stable-diffusion-xl-base-1.0",
        width=768,
        height=768,
        guidance_scale=7.5
    )
def post_process_image(image):
    enhancer=ImageEnhance.Brightness(image)
    bright=enhancer.enhance(1.2)
    enhancer=ImageEnhance.Contrast(bright)
    contrast=enhancer.enhance(1.3)
    soft=contrast.filter(ImageFilter.GaussianBlur(radius=2))
    return soft
def main():
    print("Welcome to the Post-ProcessingMagic Workshop")
    print("Type 'exit' to quit. \n")
    while True:
        user_input=input("Enter a description for the image.\n")
        if user_input.lower()=="exit":
            print("GOOOOOOOOOOD BYEEEEEEEEEEEEEEEEE!")
            break
        try:
            print("Generating Image.....")
            img=generate_image_from_text(user_input)

            print("Applying post-processing.......")
            final_img=post_process_image(img)
            final_img.show()

            if input("Save Image? (yes/no): ").lower()=="yes":
                name=input("Enter Filename (without ectension): ")
                final_img.save(f"{name}.png")
            print("-"*60) 
        except Exception as e:
            print("error",e)
            print("-"*60)

if __name__=="__main__":
    main()                   
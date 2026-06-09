import requests

# 👉 Paste your NEW API key here
API_KEY = ""

API_URL = "https://router.huggingface.co/hf-inference/models/stabilityai/stable-diffusion-xl-base-1.0"

headers = {
    "Authorization": f"Bearer {API_KEY}"
}

def generate_image(prompt):
    print("Generating image for:", prompt)

    response = requests.post(
        API_URL,
        headers=headers,
        json={"inputs": prompt}
    )

    if response.status_code == 200:
        with open("house.png", "wb") as f:
            f.write(response.content)
        print("Image saved as house.png")
    else:
        print("Error:", response.text)

# 🔥 Change prompt anytime (bookmark style test)
user_input = input("Enter your prompt: ")

# Pre-built format to ensure high-quality building imagery
formatted_prompt = f"high quality architectural rendering of a building, {user_input}, photorealistic, 8k resolution, highly detailed, stunning lighting"

generate_image(formatted_prompt)
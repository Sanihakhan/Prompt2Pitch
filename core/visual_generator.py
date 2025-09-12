import os
import re
import requests
import matplotlib.pyplot as plt
from pptx.util import Inches
from dotenv import load_dotenv
from PIL import Image, ImageDraw
import openai

# Load .env API Key
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

# 🧠 Prompt rewriter for vague DALL·E inputs
def refine_prompt_if_vague(prompt: str) -> str:
    vague_terms = {
        "conclusion": "final thoughts slide for an academic presentation",
        "summary": "summary slide for a presentation",
        "the end": "closing slide with symbolic visuals",
        "closing": "slide summarizing key takeaways",
        "end": "slide showing conclusion of the topic"
    }
    clean = prompt.lower().strip()
    return vague_terms.get(clean, prompt)

# ✅ DALL·E Image Generation
def generate_image(prompt: str, index: int) -> str:
    try:
        prompt = refine_prompt_if_vague(prompt)  # Fix vague prompts
        print(f"🎨 Generating image for: {prompt}")
        response = openai.images.generate(
            model="dall-e-3",
            prompt=prompt,
            n=1,
            size="1024x1024",
            quality="standard"
        )

        image_url = response.data[0].url
        if not image_url:
            raise ValueError("No image URL returned.")

        os.makedirs("output/images", exist_ok=True)
        image_path = f"output/images/slide_{index}.png"

        img_data = requests.get(image_url).content
        with open(image_path, "wb") as handler:
            handler.write(img_data)

        print(f"✅ DALL·E image saved: {image_path}")
        return image_path

    except Exception as e:
        print(f"⚠️ Failed to fetch DALL·E image. Using fallback. → {e}")
        return fetch_placeholder_image(prompt, f"output/images/slide_{index}.png")

# 🖼️ Fallback image generator (mocked)
def fetch_placeholder_image(query, output_path="output/images/image.png"):
    print(f"🪄 Using fallback image for: {query}")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    img = Image.new("RGB", (512, 300), color="lightgray")
    d = ImageDraw.Draw(img)
    d.text((10, 140), f"Image for: {query}", fill=(0, 0, 0))
    img.save(output_path)
    return output_path

# 📊 Chart Generator
def generate_chart(data, title="Chart", output_path="output/images/chart.png"):
    print(f"📊 Generating chart: {title}")
    os.makedirs("output/images", exist_ok=True)

    x = list(data.keys())
    y = list(data.values())

    plt.figure(figsize=(6, 4))
    plt.bar(x, y, color='skyblue')
    plt.title(title)
    plt.xlabel("Categories")
    plt.ylabel("Values")
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
    return output_path

# 🧠 Detect & generate chart from bullets
def detect_and_generate_chart(bullets, index):
    chart_data = {}
    pattern = re.compile(r"([A-Za-z\s]+)[\:\-]?\s*(\d+\.?\d*)")

    for bullet in bullets:
        match = pattern.search(bullet)
        if match:
            key = match.group(1).strip()
            val = float(match.group(2))
            chart_data[key] = val

    if len(chart_data) >= 2:
        chart_path = f"output/images/chart_{index}.png"
        return generate_chart(chart_data, title="Auto Chart", output_path=chart_path)

    return None  # No chart generated

# core/slide_planner.py

import openai
import os
from dotenv import load_dotenv

# Load API key
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

# Generate slide plan from cleaned input

def generate_slide_plan(cleaned_text, theme_settings=None):
    try:
        print("🤖 Asking GPT to plan your slides...")

        prompt = f"""
You are an expert presentation designer.
Based on the following topic, generate a slide-by-slide structure.

Each slide should have a:
- Title
- 3-5 bullet points

Only return JSON in the format:
[
  {{"title": "...", "bullets": ["...", "..."]}},
  ...
]

Topic:
{cleaned_text}
"""

        response = openai.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.7,
        )

        content = response.choices[0].message.content.strip()

        # Convert string to actual Python list
        import json
        slides = json.loads(content)

        # 🪄 Attach animation style if passed from theme_settings
        if theme_settings and "animation" in theme_settings:
            animation_style = theme_settings["animation"]
            for slide in slides:
                slide["animation"] = animation_style

        return slides

    except Exception as e:
        print(f"❌ GPT Slide Planning failed: {e}")
        return []

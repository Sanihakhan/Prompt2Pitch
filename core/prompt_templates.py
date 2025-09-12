# core/prompt_templates.py

def get_slide_planning_prompt(text):
    return f"""
You are an expert presentation assistant.

Convert the following text into a professional slide outline for a PowerPoint presentation. 
Each slide should have:
- A Slide Title
- 3–5 concise bullet points

Respond in JSON format like:
[
  {{
    "title": "Slide Title Here",
    "bullets": ["point 1", "point 2", "point 3"]
  }},
  ...
]

Text:
{text}
"""

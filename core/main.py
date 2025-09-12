import os
from core.slide_planner import generate_slide_plan
from core.ppt_generator import create_presentation
from utils.text_cleaner import clean_text
from utils.prompt_logger import log_prompt
from datetime import datetime


def generate_ppt(raw_text, theme_settings):
    """
    Main logic to generate PowerPoint presentation from a raw input prompt
    and selected theme settings.
    """
    # Log prompt history
    log_prompt(raw_text)

    # Clean and preprocess text
    cleaned_text = clean_text(raw_text)

    # Step 1: Generate slide structure using GPT
    slides = generate_slide_plan(cleaned_text, theme_settings)

    if not slides:
        print("⚠️  Failed to generate slide structure. Exiting.")
        return None

    # Step 2: Generate the PPT from slides
    print("✨ Generating your themed deck...")

    output_dir = "output"
    os.makedirs(output_dir, exist_ok=True)

    # Use theme and timestamp for filename to avoid overwrite
    theme_name = theme_settings.get("color_scheme", "default").replace(" ", "_")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_filename = f"generated_{theme_name}_{timestamp}.pptx"
    output_path = os.path.join(output_dir, output_filename)

    ppt_path = create_presentation(slides, output_path=output_path, theme_settings=theme_settings)
    print(f"✅ Presentation saved at: {ppt_path}")
    return ppt_path


# Optional CLI execution block for direct terminal usage
if __name__ == "__main__":
    input_path = "examples/sample_input.txt"
    with open(input_path, "r", encoding="utf-8") as file:
        raw_text = file.read()

    theme_settings = {
        "font": "Georgia",
        "color_scheme": "dark academia",
        "animation": "zoom",
    }

    generate_ppt(raw_text, theme_settings)

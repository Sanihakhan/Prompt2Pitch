# core/ppt_generator.py

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor
from core.visual_generator import generate_image, detect_and_generate_chart

# 🎨 Theme style presets
THEME_STYLES = {
    "default": {
        "title_color": "000000",
        "bullet_color": "333333",
        "bg_color": "FFFFFF"
    },
    "coquette": {
        "title_color": "C71585",
        "bullet_color": "800080",
        "bg_color": "FFF0F5"
    },
    "minimalist": {
        "title_color": "000000",
        "bullet_color": "444444",
        "bg_color": "FFFFFF"
    },
    "dark academia": {
        "title_color": "D8BFD8",
        "bullet_color": "D8BFD8",
        "bg_color": "1E1E1E"
    },
    "pastel goth": {
        "title_color": "DDA0DD",
        "bullet_color": "CCCCFF",
        "bg_color": "2E2E2E"
    },
    "retro": {
        "title_color": "FF8C00",
        "bullet_color": "DAA520",
        "bg_color": "FAFAD2"
    }
}

def create_presentation(slides, output_path="output/generated_deck.pptx", theme_settings=None):
    prs = Presentation()

    font_name = theme_settings.get("font", "Arial")
    theme_name = theme_settings.get("color_scheme", "default").lower()
    style = THEME_STYLES.get(theme_name, THEME_STYLES["default"])

    for idx, slide_data in enumerate(slides):
        slide = prs.slides.add_slide(prs.slide_layouts[1])  # Title and Content layout

        # Set background color
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = RGBColor.from_string(style["bg_color"])

        # Title placeholder
        title_placeholder = slide.shapes.title
        title_placeholder.text = slide_data["title"]
        title_font = title_placeholder.text_frame.paragraphs[0].runs[0].font
        title_font.name = font_name
        title_font.size = Pt(32)
        title_font.bold = True
        title_font.color.rgb = RGBColor.from_string(style["title_color"])

        # Content placeholder
        content_placeholder = slide.placeholders[1]
        content_text_frame = content_placeholder.text_frame
        content_text_frame.clear()

        for bullet in slide_data["bullets"]:
            p = content_text_frame.add_paragraph()
            p.text = bullet
            p.level = 0
            p.font.name = font_name
            p.font.size = Pt(20)
            p.font.color.rgb = RGBColor.from_string(style["bullet_color"])

        # Add visual - image or chart
        image_path = detect_and_generate_chart(slide_data["bullets"], index=idx)
        if not image_path:
            image_path = generate_image(slide_data["title"], index=idx)

        if os.path.exists(image_path):
            left = Inches(6.5)
            top = Inches(2.5)
            width = Inches(2.5)
            slide.shapes.add_picture(image_path, left, top, width=width)

        # Add animation tag as a custom property (simulate)
        slide.notes_slide.notes_text_frame.text = f"Animation: {slide_data.get('animation', 'none')}"

    prs.save(output_path)
    return output_path

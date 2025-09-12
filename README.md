🔁 How it Works (Simple Workflow)
You describe → We design → You download

User Prompt
You enter a topic in natural language (e.g., "sales summary for Q2", "How AI is changing education").

Slide Planning
We use GPT-4 to break the topic into a structured slide plan — each with a title and key bullet points.

Theme & Style Selection
You choose the look and feel — fonts, animations, and themes like Coquette, Retro, or Dark Academia.

Image & Chart Generation

Each slide is visually enriched with DALL·E 3 generated images.

If bullets contain numeric data, the app auto-generates a chart.

PowerPoint Assembly
Slides are generated using Python’s python-pptx and styled dynamically based on your selections.

Download & Reuse
The presentation is saved instantly. You can:

Download it (.pptx format)

Regenerate it from your prompt history

🧩 Tech Stack
Frontend: Streamlit (UI)

Backend Logic: Python

LLMs: OpenAI GPT-4 (for slide planning), DALL·E 3 (for image generation)

Libraries: python-pptx, matplotlib, Pillow, dotenv, requests

Bonus: Smart fallback for DALL·E safety failures, prompt logging, and chart detection





📌 Code Breakdown & Responsibilities

app/app.py (Streamlit frontend)

Provides a clean interface for user interaction.

Allows users to enter casual prompts (not structured ones).

Lets users select font, theme (like Coquette, Dark Academia, etc.), and animation style.

Displays buttons for generating and downloading the presentation.

Maintains prompt history with regenerate option.


core/main.py (Central controller)

Acts as the backend brain that connects everything together.

Cleans the user prompt and routes it through all necessary stages.

Passes theme/font/animation choices to other components.

Saves the final PowerPoint file after generation.


core/slide_planner.py (GPT-based slide structure)

Uses OpenAI GPT-4 to convert the user’s topic into slide-by-slide structure in JSON.

Adds animations to each slide based on user preference.

Keeps content generation structured and AI-powered.


core/visual_generator.py (Image & chart enhancer)

Uses DALL·E 3 to generate visuals for each slide title.

Detects if slide bullets contain data and auto-generates charts using Matplotlib.

Falls back to placeholder images if DALL·E rejects the prompt.


core/ppt_generator.py (Presentation builder)

Builds the actual PowerPoint slides using python-pptx.

Applies selected font, theme (custom styles for each), and animations.

Places titles, bullet points, charts, and images on the right slide layout.


utils/prompt_logger.py

Logs every user prompt with timestamp into a CSV.

Supports “Regenerate” from prompt history in the app.


utils/text_cleaner.py

Cleans up raw user text to make it GPT-friendly (removes noise, corrects format, etc.).





🧱 1. Frontend – Streamlit App Interface
Built using Streamlit for quick UI prototyping and interaction.

User customizes:

Prompt input (natural language)

Theme (e.g., Dark Academia, Minimalist)

Font and animation style

Trigger: On clicking “Generate Presentation”, the backend pipeline is initiated.

🧠 2. Prompt Processing & LLM Orchestration
The raw user prompt is cleaned and passed to OpenAI GPT-4 via API.

Prompt format: Instructs GPT to return structured JSON:

json
Copy
Edit
[
  {"title": "...", "bullets": ["...", "..."], "animation": "zoom"},
  ...
]
This ensures deterministic output usable for slide generation.

🎨 3. Dynamic Theme & Styling Engine
Theme settings are passed from the frontend:

python
Copy
Edit
theme_settings = {
    "font": "Comic Sans MS",
    "color_scheme": "dark academia",
    "animation": "zoom"
}
A THEME_STYLES map applies color palette, background, and accent color based on selected theme.

These styles are injected slide-wise using python-pptx.

🖼️ 4. Visual Generation (Image & Charts)
For each slide:

We extract the main idea to send as a prompt to DALL·E 3.

If DALL·E fails due to safety filters, a fallback image is programmatically generated using Pillow.

Chart Detection:

A regex parser scans bullet points for numeric patterns (e.g., "Sales increased: 45%").

Detected data is auto-visualized using matplotlib and added to the relevant slide.

🧩 5. PPT Assembly via Python-PPTX
The generated content (titles, bullets, visuals, charts) is assembled into a presentation:

Each slide is styled based on the theme settings.

Animations are simulated or annotated as per user selection.

Final .pptx is exported and made available for download.

🔁 6. Prompt History & Regeneration
Prompt logs are saved to a CSV file.

Last 5 prompts are shown in a sidebar with regenerate buttons for rapid re-use.

🧪 Key Highlights
✅ Modular pipeline (clean separation of prompt planning, styling, and generation)

✅ Thematic customization at scale (via config-driven design)

✅ Graceful fallback design (DALL·E & charting)

✅ LLM + traditional scripting hybrid stack







inputs:

Create a dark academia-themed presentation about the rise of classical literature in modern pop culture. Include insights into top authors, popular books, and how social media trends (like BookTok) have contributed to the revival. Add stats like: Sales in 2023 - 12.5M, TikTok mentions - 3.2M, Library checkouts - 5.8M.







Title: Social Media Platform Growth Analysis

Slide 1:
Title: Global Social Media Trends
Bullets:
- Facebook: 2.9 billion users
- Instagram: 2.35 billion users
- TikTok: 1.7 billion users
- Snapchat: 750 million users

Slide 2:
Title: Engagement Rates by Platform
Bullets:
- Instagram: 4.2% engagement rate
- TikTok: 5.1% engagement rate
- Facebook: 1.9% engagement rate

Slide 3:
Title: Monthly Active User Growth
Bullets:
- Instagram grew by 5% in Q1 2025
- TikTok increased by 8% in Q1 2025
- Facebook saw 2% rise in Q1 2025

Slide 4:
Title: Key Takeaways
Bullets:
- TikTok has the highest engagement
- Instagram leads in user count growth
- Facebook retains largest user base










Topic: The Rise of Cottagecore Aesthetic

Cottagecore is a visual and lifestyle movement celebrating simple rural life, soft nature-inspired visuals, and an escape from fast-paced modernity. This aesthetic became massively popular during the pandemic and continues to thrive online.

We'll explore the origins of Cottagecore, how social media platforms accelerated its growth, and how Gen Z embraced it through fashion, home decor, and media. We'll also discuss how it contrasts the hustle culture, and the criticism it receives around privilege and idealization of the past.

Finally, we’ll highlight ways brands are tapping into this trend, and what the future of “aesthetic living” might look like in digital-first generations.







Title: The Rise of Sustainable Fashion

Sustainable fashion is a growing movement in the clothing industry focused on reducing environmental impact. Fast fashion has led to overconsumption, textile waste, and poor labor practices. Consumers are now turning toward eco-friendly alternatives.

Key factors driving this shift include:
- Increased awareness about climate change
- Ethical consumerism
- Innovations in recycled and biodegradable materials
- Government regulations
- Circular economy practices like resale, rental, and upcycling

Big brands like H&M and Levi’s are launching conscious collections. Startups like Pangaia and ThredUp are also pioneering this space.

Sustainable fashion is more than a trend — it’s a cultural shift. It's not just about what you wear, but how it was made and its impact on the planet.










Quarterly Sales Report for Dreamy Delights Bakery

This quarter, Dreamy Delights saw a 25% increase in total sales. The breakdown is as follows:
Cupcakes: 1200 units sold
Macarons: 950 units sold
Cakes: 750 units sold

Customer satisfaction scores reached an average of 4.8/5. Our pink-themed packaging received positive feedback for aesthetic appeal.

We also launched a new loyalty program, which enrolled over 500 customers in the first month.

For the next quarter, we aim to introduce a new product line, improve delivery speed, and enhance our online ordering platform.

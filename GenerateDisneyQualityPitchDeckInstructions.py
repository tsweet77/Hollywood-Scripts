"""
==============================================================================
OPERATION: GREENLIGHT - PRO EDITION GENERATOR
==============================================================================

Idea from Thomas Sweet.

We are not just making files; we are saving projects and bringing dreams to life.

This script generates a tactical PDF manual that guides creators through
building a Disney-Quality Pitch Deck and Series Bible using AI heuristics.

It is the bridge between your chaos and your greenlight.

==============================================================================
"""

import os
from reportlab.lib.pagesizes import LETTER
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Frame, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch

def generate_pro_manual():
    print("Initializing Operation: Greenlight (Pro Edition)...")
    filename = "Operation_Greenlight_Pro.pdf"
    
    doc = SimpleDocTemplate(filename, pagesize=LETTER,
                            rightMargin=72, leftMargin=72,
                            topMargin=72, bottomMargin=72)
    
    Story = []
    styles = getSampleStyleSheet()

    # --- STYLING (Cinematic & Clean) ---
    title_style = ParagraphStyle('Title', parent=styles['Title'], fontName='Helvetica-Bold', fontSize=26, leading=32, spaceAfter=24, textColor=colors.HexColor("#003366"))
    header_style = ParagraphStyle('Header', parent=styles['Heading2'], fontName='Helvetica-Bold', fontSize=16, leading=20, spaceBefore=24, spaceAfter=12, textColor=colors.black)
    body_style = ParagraphStyle('Body', parent=styles['Normal'], fontName='Helvetica', fontSize=11, leading=15, spaceAfter=12)
    warning_style = ParagraphStyle('Warning', parent=styles['Normal'], fontName='Helvetica-Oblique', fontSize=10, leading=12, textColor=colors.red, spaceAfter=12)
    
    # Code Blocks
    code_style = ParagraphStyle('Code', parent=styles['Code'], fontName='Courier-Bold', fontSize=11, leading=14, backColor=colors.HexColor("#333333"), textColor=colors.white, borderPadding=12, leftIndent=10, rightIndent=10, spaceBefore=10, spaceAfter=15)
    
    # The AI Prompt Box
    prompt_style = ParagraphStyle('Prompt', parent=styles['Normal'], fontName='Courier', fontSize=9, leading=11, backColor=colors.HexColor("#f4f9ff"), borderColor=colors.HexColor("#0044cc"), borderWidth=1, borderPadding=15, leftIndent=0, rightIndent=0, spaceBefore=10, spaceAfter=15)

    # --- CONTENT ---

    # PAGE 1: INTRO
    Story.append(Paragraph("OPERATION: GREENLIGHT", title_style))
    Story.append(Paragraph("The Pro-Tier Guide to Automating Your Pitch", styles['Heading3']))
    Story.append(Spacer(1, 12))
    Story.append(Paragraph("You are here because 'good enough' doesn't get funded. You want accuracy. "
                           "We are going to take your raw creative files and use <b>Actual AI Heuristics</b> to sort them. "
                           "This requires an OpenAI API Key, but it means the computer will <i>understand</i> what your files are.", body_style))

    # PHASE 1
    Story.append(Paragraph("PHASE 1: THE ASSET HARVEST", header_style))
    Story.append(Paragraph("We need to map your creative soul without uploading gigabytes of data.", body_style))
    Story.append(Paragraph("1. Open Command Prompt (Win) or Terminal (Mac).<br/>"
                           "2. Go to your project folder.<br/>"
                           "3. Run this command to map your files:", body_style))
    Story.append(Paragraph("dir /s > ASSETS.TXT", code_style))
    Story.append(Paragraph("(Mac/Linux users: <code>find . -maxdepth 3 > ASSETS.TXT</code>)", body_style))

    # PHASE 2
    Story.append(Paragraph("PHASE 2: THE API KEY", header_style))
    Story.append(Paragraph("To get 'Disney Accuracy', we need a brain. You need an OpenAI API Key.", body_style))
    Story.append(Paragraph("1. Go to <u>platform.openai.com</u><br/>"
                           "2. Sign up/Log in and create a new <b>Secret Key</b>.<br/>"
                           "3. Copy it. You will need it for the script below.", body_style))

    Story.append(PageBreak())

    # PHASE 3: THE MEGA PROMPT
    Story.append(Paragraph("PHASE 3: THE CODE GENERATION", header_style))
    Story.append(Paragraph("Upload <b>ASSETS.TXT</b> to ChatGPT (GPT-4) or Claude 3.5. Paste this exact prompt:", body_style))

    # THE PRO PROMPT
    prompt_text = (
        "<b>ROLE:</b> Python Automation Expert / Hollywood Pitch Consultant.<br/><br/>"
        "<b>INPUT:</b> I have attached a file 'ASSETS.TXT' representing my project's file structure.<br/><br/>"
        "<b>TASK:</b> Write a Python script to generate a <b>Pitch Deck (PPTX)</b> and a <b>Series Bible (PDF)</b>.<br/><br/>"
        "<b>REQUIREMENTS (THE 'SMART' ENGINE):</b><br/>"
        "1. <b>OpenAI Heuristics:</b> The script must use the <code>openai</code> library. It should ask the user for their API Key at runtime.<br/>"
        "2. <b>Intelligent Sorting:</b> Do not use Regex or simple guessing. Send the list of filenames from ASSETS.TXT to the OpenAI API (gpt-4o-mini or gpt-3.5-turbo). "
        "Ask the model to return a JSON object categorizing each file into: ['Characters', 'Environments', 'Logos', 'Scripts', 'Mood'].<br/>"
        "3. <b>The Deck (python-pptx):</b><br/>"
        "   - Slide 1: Title (Use 'Logos' image).<br/>"
        "   - Slide 2: Logline.<br/>"
        "   - Slide 3: The World (Use 'Environments' images, full bleed).<br/>"
        "   - Slide 4: The Cast (Use 'Characters' images, side-by-side).<br/>"
        "4. <b>The Bible (reportlab):</b><br/>"
        "   - A professional PDF summarizing the show assets.<br/><br/>"
        "<b>CRITICAL:</b> Handle the API response robustly (JSON parsing). "
        "Make the output look cinematic (16:9 aspect ratio). Use high-quality fonts."
    )
    Story.append(Paragraph(prompt_text, prompt_style))
    
    Story.append(Paragraph("<b>WHY DO THIS?</b><br/>"
                           "Standard scripts just guess that 'hero.jpg' is a character. "
                           "This script sends the name to an AI that knows 'Darth_Vader.png' is a Villain and 'Tatooine.jpg' is a Location. "
                           "It prevents embarrassing mistakes.", warning_style))

    # PHASE 4
    Story.append(Paragraph("PHASE 4: EXECUTION", header_style))
    Story.append(Paragraph("1. Copy the code the AI gives you into a file named <code>build_pitch.py</code>.<br/>"
                           "2. Run it: <code>python build_pitch.py</code><br/>"
                           "3. Paste your API key when asked.<br/>"
                           "4. Watch it build your career.", body_style))
    
    doc.build(Story)
    print(f"Success! '{filename}' has been created.")
    print("Go save their lives.")

if __name__ == "__main__":
    generate_pro_manual()
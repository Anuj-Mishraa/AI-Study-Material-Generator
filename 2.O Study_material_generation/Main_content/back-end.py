import vertexai
from vertexai.language_models import TextGenerationModel
from google.cloud import aiplatform
from google.auth import exceptions
import Key_points
import gradio as gr
import PyPDF2
import sumerize
import os
from pdfminer.high_level import extract_text

# Authenticate using the API key
# Set the API key as an environment variable
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "/home/anuj/Desktop/Testings/key.json"

vertexai.init(project="study-material-generator", location="us-central1")

def extract_text_from_pdf(pdf_file):
    text = ""
    with open(pdf_file, "rb") as file:
        pdf_reader = PyPDF2.PdfReader(file)
        for page_num in range(len(pdf_reader.pages)):
            page = pdf_reader.pages[page_num]
            text += page.extract_text()
    return text

def get_prompt(text, subject, topic):
    prompt = f"""
    You are given a {subject} topic: {topic}.
    {text}
    Create well-structured detailed notes as HTML code using the following template. Consider these points:
    1. Introduction part must have a minimum of 500 words.
    2. In the notes part, describe each topic in detail with a word count of 1000.
    3. Key points part must have a minimum of 250 words.
    4. The notes should be on topic.

    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>Chapter Study Material</title>
    </head>
    <body>
        <h1>Study Material</h1>
        <h3>1. Introduction</h3>
        <p>
            <!-- Replace with your introduction content -->
        </p>

        <h3>2. Important Topics in detail from the chapter.</h3>
        <!-- Describe the Important topics, don't forget the equations, formulas, and other things related to the topic. Describe and elaborate on each topic, formula, and equation -->
        <h4><!-- Heading of topic 1 --></h4>
        <p>
           <!-- Describe the topic in 100 words and bullet out the subtopic and describe if any -->
           <!-- Equations and formulas if any -->
        </p>
        <h4><!-- Heading of topic 2 --></h4>
        <p>
           <!-- Describe the topic in 100 words, bullet out the subtopic and describe if any -->
           <!-- Equations and formulas if any -->
        </p>
        <h4><!-- Heading of topic 3 --></h4>
        <p>
           <!-- Describe the topic in 100 words, bullet out the subtopic and describe if any -->
           <!-- Equations and formulas if any -->
        </p>
        <!-- Likewise, add all possible topics from the chapter -->
        <h3>Key Points from the chapter</h3>
        <p> <!-- Replace with your key points content in bullet points -->
    </body>
    </html>
    """
    return prompt

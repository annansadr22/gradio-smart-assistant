from google import genai
import os
from dotenv import load_dotenv
import gradio as gr

load_dotenv()


client = genai.Client(api_key=os.getenv('GEMINI_API_KEY'))

def generate_content(user_prompt):
    response = client.models.generate_content(
        model = 'gemini-2.5-flash',
        contents = user_prompt
    )
    return response.text


# print(generate_content("What is my name?"))

demo = gr.Interface(
    fn=generate_content,
    inputs=gr.Textbox(label='Question', placeholder="Enter text here...", lines= 4),
    outputs=gr.Markdown(label="Response"),
    title='Smart Assistant',
    description='Ask a question and get your answer within seconds. Powered by Gemini'
)

demo.launch(debug=True)
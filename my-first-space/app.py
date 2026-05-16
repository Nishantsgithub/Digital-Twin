import gradio as gr

def respond(message, history):
    response = f"You said: {message}\
        n\nThis is my first deployment."
    return response
    
gr.ChatInterface(fn=respond).launch()
import gradio as gr
from speech import speech_to_text
from command import execute_command

def process_audio(audio):
    if audio is None:
        return "No Audio"
    command=speech_to_text(audio)
    action=execute_command(command.lower())
    return command,action
def process_text(command):
    if not command:
        return "No Command", ""
    action = execute_command(command.lower())
    return command, action

# ui=gr.Interface(
#     fn=process_audio,
#     inputs=gr.Audio(sources=["microphone"],type="filepath",label="Speak..."),
    
#     outputs=[
#         gr.Textbox(label="Recognized Command"),
#         gr.Textbox(label="Response")
#     ],
#     title="Voice command Assistant"
# )
# if __name__=="__main__":
#     ui.launch()
with gr.Blocks() as app:
    gr.Markdown("Voice + Text Command Assistant")

    with gr.Tab("Voice Command"):
        audio_in = gr.Audio(sources=["microphone"], type="filepath", label="Speak Now")
        voice_cmd = gr.Textbox(label="Recognized Command")
        voice_res = gr.Textbox(label="Response")
        audio_in.change(fn=process_audio, inputs=audio_in, outputs=[voice_cmd, voice_res])

    with gr.Tab("Text Command"):
        text_in = gr.Textbox(label="Type Command", placeholder="Example: open notepad")
        text_cmd = gr.Textbox(label="Command")
        text_res = gr.Textbox(label="Response")
        text_in.submit(fn=process_text, inputs=text_in, outputs=[text_cmd, text_res])

app.launch()
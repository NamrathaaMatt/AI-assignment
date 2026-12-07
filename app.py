"""
Plant / Product Image Explainer - Gradio app (Member 3)

Step 3: basic interface connected to Member 1's analyze_image().
The reliability layer (Member 2) is added in the next step.
"""

import os

import gradio as gr
from PIL import Image

# ---------------------------------------------------------------------------
# Load Member 1's module safely.
# Importing it raises ValueError if GEMINI_API_KEY is missing, so we catch
# that here and show a friendly message in the app instead of crashing.
# ---------------------------------------------------------------------------
ANALYZER_ERROR = None
try:
    from ai.image_analyzer import analyze_image
except Exception as error:  # noqa: BLE001 - we want to catch everything here
    analyze_image = None
    ANALYZER_ERROR = str(error)

ALLOWED_EXTENSIONS = (".jpg", ".jpeg", ".png", ".webp", ".bmp")
ERROR_PREFIX = "Image analysis error:"


def validate_image(image_path):
    """Return an error message if the image is not usable, otherwise None."""
    if not image_path:
        return "Please upload an image first."

    if not os.path.isfile(image_path):
        return "The uploaded image could not be found. Please upload it again."

    if not image_path.lower().endswith(ALLOWED_EXTENSIONS):
        return "Unsupported file type. Please upload a JPG, PNG, WEBP or BMP image."

    try:
        with Image.open(image_path) as img:
            img.verify()  # checks the file is a real, readable image
    except Exception:  # noqa: BLE001
        return "This file could not be read as an image. Please try another one."

    return None


def ask_question(image_path, question, chat_display, history):
    """Handle one question: validate, call the AI module, update the chat."""
    chat_display = chat_display or []
    history = history or []
    question = (question or "").strip()

    # --- Input validation (nothing is sent to the AI if these fail) ---
    problem = validate_image(image_path)
    if problem:
        gr.Warning(problem)
        return chat_display, history, question

    if not question:
        gr.Warning("Please type a question about the image.")
        return chat_display, history, question

    if analyze_image is None:
        gr.Warning("The AI module could not be loaded.")
        chat_display = chat_display + [
            {"role": "user", "content": question},
            {
                "role": "assistant",
                "content": "The AI module could not be loaded: " + str(ANALYZER_ERROR),
            },
        ]
        return chat_display, history, ""

    # --- Call Member 1's module (history gives it context for follow-ups) ---
    try:
        answer = analyze_image(image_path, question, history)
    except Exception as error:  # noqa: BLE001
        answer = ERROR_PREFIX + " " + str(error)

    chat_display = chat_display + [
        {"role": "user", "content": question},
        {"role": "assistant", "content": answer},
    ]

    # Only real answers are stored as context for follow-up questions.
    if not answer.startswith(ERROR_PREFIX):
        history = history + [{"question": question, "answer": answer}]

    return chat_display, history, ""


def reset_conversation():
    """Start a fresh conversation (used when the image changes or is cleared)."""
    return [], []


def build_app():
    with gr.Blocks(title="Plant / Product Image Explainer") as demo:
        gr.Markdown(
            "# Plant / Product Image Explainer\n"
            "Upload a photo of a plant leaf, circuit board or laboratory "
            "instrument, then ask questions about it. "
            "If the image does not show enough evidence, the assistant "
            "will say it is unclear instead of guessing."
        )

        if ANALYZER_ERROR:
            gr.Markdown(
                "**Setup problem:** " + ANALYZER_ERROR + "\n\n"
                "Check that your `.env` file contains `GEMINI_API_KEY`."
            )

        history_state = gr.State([])

        with gr.Row():
            with gr.Column(scale=1):
                image_input = gr.Image(
                    label="Upload an image",
                    type="filepath",
                    sources=["upload"],
                    height=350,
                )
            with gr.Column(scale=2):
                chatbot = gr.Chatbot(label="Conversation", height=350)
                question_box = gr.Textbox(
                    label="Your question",
                    placeholder="e.g. What is wrong with this leaf?",
                    lines=1,
                )
                with gr.Row():
                    ask_button = gr.Button("Ask", variant="primary")
                    clear_button = gr.Button("Clear conversation")

        ask_inputs = [image_input, question_box, chatbot, history_state]
        ask_outputs = [chatbot, history_state, question_box]

        ask_button.click(ask_question, ask_inputs, ask_outputs)
        question_box.submit(ask_question, ask_inputs, ask_outputs)

        # A new (or removed) image means a new conversation.
        image_input.change(reset_conversation, None, [chatbot, history_state])
        clear_button.click(reset_conversation, None, [chatbot, history_state])

    return demo


if __name__ == "__main__":
    build_app().launch()
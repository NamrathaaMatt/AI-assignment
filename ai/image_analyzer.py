
import os
from dotenv import load_dotenv
from google import genai
from PIL import Image

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY is missing. Check your .env file.")

client = genai.Client(api_key=API_KEY)

MODEL_NAME = "gemini-3.5-flash-lite"


def analyze_image(image_path, question, chat_history=None):

    try:
        image = Image.open(image_path).convert("RGB")

        # Include previous conversation for follow-up questions
        history_text = ""

        if chat_history:
            history_text = "\nPrevious conversation:\n"

            for item in chat_history[-6:]:
                history_text += (
                    f"User: {item['question']}\n"
                    f"Assistant: {item['answer']}\n"
                )

        prompt = f"""
        You are an intelligent Plant and Product Image Explainer.

        Analyse the uploaded image and answer questions using
        only the visible evidence.

        Supported categories:
        - Plants and leaves
        - Circuit boards and electronic components
        - Laboratory instruments

        {history_text}

        Current user question: {question}

        Instructions:
        1. Describe only what is visible.
        2. Answer clearly and simply.
        3. Use previous conversation when answering follow-up questions.
        4. Never invent plant names, component numbers or instrument types.
        5. If the image is blurry or evidence is insufficient,
           respond with UNCLEAR and explain why.
        6. Mention uncertainty when identification is not certain.
        """

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=[prompt, image]
        )

        answer = response.text

        if not answer:
            return "UNCLEAR: No reliable answer was generated."

        return answer

    except Exception as e:
        return f"Image analysis error: {str(e)}"

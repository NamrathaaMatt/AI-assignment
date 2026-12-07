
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

        Analyse the uploaded image carefully and identify the object
        using visible visual features.

        Supported categories:
        - Plants and leaves
        - Circuit boards and electronic components
        - Laboratory instruments

        {history_text}

        Current user question: {question}

        Instructions:
        1. Identify the most likely common plant name whenever
           sufficient visual evidence exists.
        2. Consider leaf shape, size, arrangement, edges, veins,
           midrib and stem.
        3. For banana leaves, consider their large elongated shape,
           prominent central midrib and parallel side veins.
        4. For neem, consider its compound leaves and small
           serrated leaflets.
        5. Give the likely common name first, followed by evidence.
        6. Do not invent an identification.
        7. If multiple plants look equally likely, mention them.
        8. If the image is too blurry, respond with UNCLEAR.
        9. Mention uncertainty when necessary.
        10. Use previous conversation for follow-up questions.
        11. Identify electronic components and laboratory
            instruments using visible features without guessing
            exact model numbers.

        Format:
        Likely identification: [Name]
        Explanation: [Visible characteristics]
        Confidence: [High / Medium / Low]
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

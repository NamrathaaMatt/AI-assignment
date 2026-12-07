
from pathlib import Path
from ai.image_analyzer import analyze_image

print("\nPLANT / PRODUCT IMAGE EXPLAINER")
print("--------------------------------")

image_path = input("Enter image path: ").strip().strip('"')

if not Path(image_path).is_file():
    print("Image file not found!")
    raise SystemExit

chat_history = []

print("\nImage loaded successfully!")
print("You can ask multiple questions.")
print("Type 'exit' only when you want to stop.\n")

while True:
    question = input("You: ").strip()

    if question.lower() == "exit":
        print("Conversation ended.")
        break

    if not question:
        continue

    print("\nAnalysing...")

    answer = analyze_image(
        image_path,
        question,
        chat_history
    )

    print("\nAI:", answer)

    chat_history.append({
        "question": question,
        "answer": answer
    })

    print("\nYou can ask another question!\n")

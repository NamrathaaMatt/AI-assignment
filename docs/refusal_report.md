
# Member 1 - AI and Image Analysis

## 1. Overview
Implemented the AI image analysis module for the
Plant or Product Image Explainer project.

The module allows users to upload images and ask
questions about their contents.

## 2. Technologies Used
- Python
- Google Gemini Vision API
- Google GenAI SDK
- Pillow
- Python-dotenv

## 3. Model
Gemini 3.5 Flash Lite

## 4. Main Features
- Image understanding and analysis
- Plant and leaf identification
- PCB and electronic component analysis
- Laboratory instrument identification
- Natural language question answering
- Follow-up question support
- Uncertainty-aware responses
- Refusal to guess when image evidence is insufficient

## 5. Testing Performed

| Test Case | Expected Behaviour | Result |
|---|---|---|
| Plant image | Describe and identify visible features | Passed |
| PCB image | Analyse electronic components | Passed |
| Lab instrument | Identify and explain instrument | Passed |
| Blurry image | Respond with UNCLEAR | Passed |
| Follow-up questions | Answer using previous context | Passed |

## 6. Main Python Module
ai/image_analyzer.py

## 7. Testing File
test_image.py

## 8. API Configuration
The Gemini API key is stored in the .env file.
It is excluded from Git using .gitignore.

## 9. Conclusion
The image analysis module successfully processes
images, answers user questions and supports
follow-up conversations while avoiding unsupported
identifications when visual evidence is insufficient.

# CodeAlpha_LanguageTranslationTool
Language Translation Tool: 
This is a web-based Language Translation Tool built using Python (Flask), HTML, CSS, and JavaScript.
It allows users to translate text between multiple languages, copy the translated result, and listen to it using text-to-speech.

Features: 
1. Translate text between English, Hindi, Marathi, and Tamil
2. Simple and clean user interface
3. Prevents selecting the same source and target language
4. Copy translated text using a button
5. Text-to-speech feature for translated text

Technologies Used:
Frontend
    1. HTML5
    2. CSS3
    3. JavaScript
Backend
    1. Python
    2. Flask
    3. googletrans (googletrans==4.0.0-rc1)

How to Run the Project: 
1. Install required libraries: pip install flask googletrans==4.0.0-rc1
2. Run the Python file: python lang_trans.py
3. Open the browser and go to: http://127.0.0.1:5000/

Project Structure:
lang_translator_tool/
│
├── lang_trans.py
│
└── templates/
      └── lang.html

How It Works: 
1. User enters text.
2. Selects source and target language.
3. Clicks Translate.
4. Backend processes translation.
5. Translated text is displayed.
6. User can:
    * Click 📋 to copy text.
    * Click 🔊 to hear pronunciation.

Description:
This application accepts user input text and translates it using the googletrans library.
The backend is handled by Flask, and the frontend is created using HTML, CSS, and JavaScript.
After translation, users can copy the translated text or use the text-to-speech feature to hear the output.

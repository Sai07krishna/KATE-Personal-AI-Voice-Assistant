# KATE – Personal AI Voice Assistant

KATE is a Python-based personal AI voice assistant developed as a project during my undergraduate studies. It allows users to interact with a computer through voice commands and provides useful responses using speech recognition, text-to-speech, and Google's Gemini AI.

## Features

- **Voice Recognition:** Converts spoken commands into text using SpeechRecognition.
- **Text-to-Speech:** Responds verbally using pyttsx3.
- **AI Conversations:** Uses Google's Gemini API to generate conversational responses.
- **Wikipedia Search:** Retrieves information from Wikipedia.
- **Time Information:** Provides the current time.
- **Jokes:** Tells random jokes.
- **Voice Reminders:** Allows users to create reminders and receive notifications through voice.
- **Background Reminder Checking:** Uses Python threading to check scheduled reminders.

## Technologies Used

- Python
- SpeechRecognition
- pyttsx3
- Google Gemini API
- Wikipedia API
- Threading

## Project Structure

```text
KATE-Personal-AI-Voice-Assistant/
│
├── kate.py
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Sai07krishna/KATE-Personal-AI-Voice-Assistant.git
```

### 2. Navigate to the project folder

```bash
cd KATE-Personal-AI-Voice-Assistant
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Create a `.env` file in the project directory and add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Make sure you never upload your actual API key to GitHub.

### 5. Run the assistant

```bash
python kate.py
```

## Important Notes

- A working microphone and speaker are required.
- An internet connection is required for online services such as Gemini and Wikipedia.
- Reminders are stored in memory and are not permanently saved after the application closes.
- The Gemini API key must be configured separately.

## Future Improvements

- Improve natural language understanding.
- Add persistent reminder storage.
- Improve error handling and voice recognition accuracy.
- Add more useful voice-controlled features.

## Author

**Sai Krishna**

GitHub: [Sai07krishna](https://github.com/Sai07krishna)

---

*An undergraduate Python project exploring voice automation and AI-powered interaction.*
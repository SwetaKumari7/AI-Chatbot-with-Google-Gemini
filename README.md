#  AI Chatbot with Google Gemini

An intelligent AI chatbot built using **Python** and the **Google Gemini API**. The application allows users to interact with Google's latest generative AI models through a simple command-line interface.

##  Features

*  Interactive AI conversation
*  Powered by Google Gemini
*  Secure API key management using `.env`
*  Built with Python
*  Virtual environment support using `uv`
* Easy to set up and run

## Tech Stack

* Python
* Google Gemini API
* Google GenAI SDK
* python-dotenv
* uv (Python package manager)

##  Project Structure

```text
proj1/
│── main.py
│── .env
│── pyproject.toml
│── uv.lock
│── README.md
```

##  Installation

Clone the repository:

```bash
git clone https://github.com/your-username/your-repository.git
```

Navigate to the project folder:

```bash
cd your-repository
```

Install dependencies:

```bash
uv sync
```

Create a `.env` file and add your API key:

```env
GOOGLE_API_KEY=YOUR_API_KEY
```

Run the project:

```bash
uv run python main.py
```

## 📸 Demo

```text
You: Who created the world?

Gemini:
The answer depends on the perspective—scientific, religious, philosophical, or cultural...
```

##  Future Improvements

* Flask web interface
* Chat history
* User authentication
* Resume analysis
* AI Career Copilot features
* PDF and DOCX support
* Database integration
* Voice interaction

## 📄 License

This project is intended for learning, experimentation, and portfolio purposes.

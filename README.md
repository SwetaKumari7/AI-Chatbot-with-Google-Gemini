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

One of the biggest advantages of uv is that you usually do not need to activate the virtual environment manually.
```
Here's how it works:

Option 1: Recommended (No manual activation)
Go to your project folder:

cd "C:\Users\Sweta kumari\Downloads\project1\proj1"
Run your project:

uv run python main.py
uv will automatically detect and use the .venv in your project.

Option 2: Activate the virtual environment yourself
.\.venv\Scripts\Activate.ps1
Then you can simply run:

python main.py
If there is no virtual environment yet
You can create one with:

uv venv
Then install dependencies:

uv sync
or

uv add google-genai python-dotenv
Summary
Task	Command
Create virtual environment	uv venv
Install dependencies	uv sync
Run project (no activation needed)	uv run python main.py
Activate manually (optional)	.\.venv\Scripts\Activate.ps1
Run after activation	python main.py
Can you use uv without any virtual environment?
Yes, uv can run Python commands without you manually activating a virtual environment.

However, for a project, uv will normally create and use a project-specific .venv automatically (for example when you run uv add or uv sync). This keeps your project's packages separate from the rest of your system, which is the recommended practice.

So the normal workflow is:

cd "C:\Users\Sweta kumari\Downloads\project1\proj1"
uv run python main.py
No manual activation is required.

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

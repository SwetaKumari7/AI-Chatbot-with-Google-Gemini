
from dotenv import load_dotenv
from google import genai
from datetime import datetime
import os

load_dotenv()

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

print("=" * 50)
print("Gemini AI Chatbot")
print("Type 'quit' to exit")
print("=" * 50)

while True:
    user_input = input("\nYou: ").strip()

    # Exit
    if user_input.lower() in ["quit", "exit"]:
        print("Goodbye!")
        break
    from datetime import datetime

# Handle date-related questions
    if "date" in user_input.lower():
        current_date = datetime.now().strftime("%d %B %Y")
        print(f"\nGemini: Today's date is {current_date}")
        continue

# Handle time-related questions
    if "time" in user_input.lower():
        current_time = datetime.now().strftime("%I:%M:%S %p")
        print(f"\nGemini: The current time is {current_time}")
        continue

    
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=user_input,
        )

        print("\nGemini:", response.text)

    except Exception as e:
        print("\nError:", e)
    
    #to run the code, open a terminal and navigate to the directory where the main.py file is located. Then, run the following command:
    # cd .\proj1
   # dir
#    If dir shows:
# main.py
# pyproject.toml
# .venv
# uv.lock
# then run:
# uv run python main.py
# _____________________________________________________________________________________________________________________________________________
# Step 1: Install Python

# Download Python from:

# https://www.python.org/downloads/

# While installing Python, make sure to check:

# ✅ Add Python to PATH

# Verify the installation:

# python --version

# or

# py --version
# Step 2: Install uv

# Install uv using pip:

# pip install uv

# Verify installation:

# uv --version
# Step 3: Clone the Repository
# git clone https://github.com/your-username/your-repository.git

# Go to the project folder:

# cd your-repository
# Step 4: Install Project Dependencies

# Install all required packages:

# uv sync

# If uv sync does not work, install manually:

# uv add google-genai python-dotenv
# Step 5: Get a Google Gemini API Key
# Open Google AI Studio:

# https://aistudio.google.com/app/apikey

# Sign in using your Google account.
# Click Create API Key.
# Copy the generated API key.
# Step 6: Create a .env File

# Create a file named:

# .env

# Add the following:

# GOOGLE_API_KEY=YOUR_API_KEY_HERE

# Example:

# GOOGLE_API_KEY=AIzaSyXXXXXXXXXXXXXXXXXXXXXXXXXXXX

# ⚠️ Never upload your .env file or API key to GitHub.

# Step 7: Run the Project

# Start the chatbot:

# uv run python main.py

# If you are not using uv:

# python main.py
# _________________________________________________________________________________________________________________________________________
#  for me 

# # ▶️ How to Run This Project Again

# If you have already downloaded or cloned this project and want to run it again later, follow these steps.

# ## Step 1: Open Terminal / PowerShell

# Open **PowerShell**, **Command Prompt**, or **VS Code Terminal**.

# ---

# ## Step 2: Go to the Project Folder

# Example:

# ```bash
# cd "C:\Users\Sweta kumari\Downloads\project1\proj1"
# ```

# Replace the path with your project location if it is different.

# ---

# ## Step 3: Verify the Project Files

# Run:

# ```bash
# dir
# ```

# You should see files like:

# ```text
# main.py
# pyproject.toml
# uv.lock
# .env
# ```

# ---

# ## Step 4: Install Dependencies (Only if Needed)

# If this is the first time running the project on your computer or you deleted the virtual environment:

# ```bash
# uv sync
# ```

# ---

# ## Step 5: Run the Project

# Start the chatbot using:

# ```bash
# uv run python main.py
# ```

# ---

# ## Step 6: Start Chatting

# Example:

# ```text
# You: Hello

# Gemini: Hi! How can I help you today?
# ```

# ---

# ## Step 7: Exit the Chatbot

# Type:

# ```text
# quit
# ```

# or

# ```text
# exit
# ```

# ---

# # If You Move the Project to Another Computer

# 1. Clone or copy the project.
# 2. Open the project folder.
# 3. Run:

# ```bash
# uv sync
# ```

# 4. Create a `.env` file:

# ```env
# GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
# ```

# 5. Start the project:

# ```bash
# uv run python main.py
# ```

# ---

# # If You Get an Error

# ### Missing packages

# ```bash
# uv sync
# ```

# ### Wrong folder

# Check your location:

# ```bash
# pwd
# ```

# List files:

# ```bash
# dir
# ```

# ### Python not found

# Check Python:

# ```bash
# python --version
# ```

# or

# ```bash
# py --version
# ```

# ### Check uv

# ```bash
# uv --version
# ```

# ---

# # Quick Commands

# ```bash
# cd "C:\Users\Sweta kumari\Downloads\project1\proj1"

# uv sync

# uv run python main.py
# ```

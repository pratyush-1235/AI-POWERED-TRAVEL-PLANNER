# AI-Powered Travel Planner

A Streamlit application that uses Google's Gemini model through LangChain to generate AI-assisted travel suggestions for a route.

## Features

- Collects a source and destination.
- Generates a structured overview of possible transport options.
- Prompts the model to consider flights, trains, buses and taxis.
- Reminds users to verify prices and schedules with travel providers.

## Tech stack

- Python
- Streamlit
- LangChain
- langchain-google-genai
- Google Gemini API

## Run locally

1. Clone the repository:

   ```bash
   git clone https://github.com/pratyush-1235/AI-POWERED-TRAVEL-PLANNER.git
   cd AI-POWERED-TRAVEL-PLANNER
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   # Windows PowerShell
   .venv\Scripts\Activate.ps1
   # macOS/Linux
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a local `.env` file:

   ```env
   GOOGLE_API_KEY=your_api_key
   ```

5. Start the application:

   ```bash
   streamlit run app.py
   ```

## Important

This project generates AI-assisted suggestions, not live booking availability or verified fares. Confirm routes, schedules and prices with transport providers before making travel decisions. Keep API credentials out of source control.

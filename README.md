# Personal Research Assistant

A simple Streamlit app that answers research questions with a short summary, cited sources, and the tools used to generate the response.

## What it does

- Chat-style interface built with Streamlit
- Uses Groq-powered LLM responses through LangChain
- Pulls recent information from web search
- Uses Wikipedia for background and definition lookups
- Keeps conversation history in the current Streamlit session

## Project Files

- `main.py` - Streamlit app entry point and agent setup
- `tools.py` - Web search and Wikipedia tools used by the agent
- `requirements.txt` - Python dependencies

## Requirements

- Python 3.10+ recommended
- A Groq API key
- A Tavily API key for web search

## Setup

1. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the project root and add your API keys:

   ```env
   GROQ_API_KEY=your_groq_api_key
   TAVILY_API_KEY=your_tavily_api_key
   ```

## Run the app

Start Streamlit with:

```bash
streamlit run main.py
```

Then open the local URL shown in the terminal.

## How it works

When you ask a question, the agent first searches the web for current information and may use Wikipedia for background context. It then returns a structured response with:

- a concise summary
- a list of sources
- a list of tools used

## Notes

- Recent or time-sensitive questions should rely on web search results.
- The app stores chat messages in `st.session_state`, so the conversation persists while the page is open.
- If a key is missing or invalid, the app will return an error message in the chat.

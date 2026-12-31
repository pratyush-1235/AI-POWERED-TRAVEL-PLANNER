import os

import streamlit as st
from dotenv import load_dotenv
from langchain.prompts import PromptTemplate
from langchain_google_genai import GoogleGenerativeAI

load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

st.set_page_config(page_title="AI-Powered Travel Planner", layout="centered")
st.title("🌍 AI-Powered Travel Planner")
st.write("Explore suggested travel options between two locations.")

if not GOOGLE_API_KEY:
    st.error("GOOGLE_API_KEY is missing. Add it to your environment or local .env file.")
    st.stop()

llm = GoogleGenerativeAI(
    model="gemini-1.5-pro",
    google_api_key=GOOGLE_API_KEY,
)

prompt_template = PromptTemplate(
    input_variables=["source", "destination"],
    template=(
        "You are a travel planning assistant. Suggest possible travel options "
        "between {source} and {destination}. Consider flights, trains, buses "
        "and taxis where relevant. Clearly label estimates and explain that "
        "prices and schedules must be verified with providers."
    ),
)


def get_travel_options(source: str, destination: str) -> str:
    """Generate AI-assisted travel suggestions for a route."""
    prompt = prompt_template.format(source=source, destination=destination)
    response = llm.invoke(prompt)
    return str(response)


source = st.text_input("Enter source location")
destination = st.text_input("Enter destination")

if st.button("Find Travel Options"):
    if source.strip() and destination.strip():
        with st.spinner("Generating travel suggestions..."):
            try:
                st.subheader("Suggested travel options")
                st.write(get_travel_options(source, destination))
            except Exception as exc:
                st.error(f"Unable to generate travel suggestions: {exc}")
    else:
        st.warning("Please enter both a source and a destination.")

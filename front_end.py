import streamlit as st
from dotenv import load_dotenv

# Load environment variables at the very start
load_dotenv()

from mistral_client import analyze_code
from choose_model import select_model
from app import robust_json_parse

st.title("📝 AI Detector")

# Input area for code
code = st.text_area("Paste your code here:", height=200)

if code.strip():  # Only run if user has pasted code
    model_choice, lines, complexity = select_model(code)

    if model_choice == "na":
        st.json({
            "classification": "human",
            "confidence": 100,
            "AI probability": "low",
            "evidence": ["Code too short"]
        })
    else:
        st.write(f"Model selected: `{model_choice}` "
                 f"(Lines: {lines}, Complexity: {complexity})")

        if st.button("Analyze Code"):
            with st.spinner("Analyzing..."):
                summary = robust_json_parse(analyze_code(model_choice, code))
            st.subheader("📊 Summary")
            st.json(summary)
else:
    st.info("Paste your code above to begin analysis.")

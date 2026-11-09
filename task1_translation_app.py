import streamlit as st
from deep_translator import GoogleTranslator

st.set_page_config(page_title="Language Translation Tool", page_icon="🌐", layout="centered")

LANGUAGES = {
    "Auto Detect": "auto",
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "Kannada": "kn",
    "Malayalam": "ml",
    "Bengali": "bn",
    "Marathi": "mr",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Arabic": "ar",
    "Japanese": "ja",
    "Chinese (Simplified)": "zh-CN",
}

st.title("🌐 Language Translation Tool")
st.write("Enter text, choose the languages, and translate it.")

source_name = st.selectbox("Translate from", list(LANGUAGES.keys()), index=0)
target_options = [name for name in LANGUAGES if name != "Auto Detect"]
target_name = st.selectbox("Translate to", target_options, index=1)
text_input = st.text_area("Text to translate", placeholder="Type a sentence here...", height=150)

if st.button("Translate", type="primary", use_container_width=True):
    if not text_input.strip():
        st.warning("Please enter some text first.")
    elif source_name == target_name:
        st.info("The source and target languages are the same. Choose a different target language.")
    else:
        try:
            translated = GoogleTranslator(
                source=LANGUAGES[source_name],
                target=LANGUAGES[target_name]
            ).translate(text_input.strip())
            st.subheader("Translated text")
            st.success(translated)
            st.session_state["translated_text"] = translated
        except Exception as error:
            st.error("Translation failed. Check your internet connection and try again.")
            st.caption(f"Technical detail: {error}")

if st.session_state.get("translated_text"):
    if st.button("Clear translated result"):
        st.session_state.pop("translated_text", None)
        st.rerun()

st.caption("Note: This demo uses an online translation service, so an internet connection is required.")

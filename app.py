import streamlit as st
from deep_translator import GoogleTranslator

# Page Settings
st.set_page_config(
    page_title="Language Translation Tool",
    page_icon="🌍",
    layout="centered"
)

# Title
st.title("🌍 Language Translation Tool")
st.write("Translate text from one language to another.")

# Languages
languages = {
    "English": "en",
    "Telugu": "te",
    "Hindi": "hi",
    "Tamil": "ta",
    "Kannada": "kn",
    "Malayalam": "ml",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Japanese": "ja",
    "Chinese": "zh-CN",
    "Arabic": "ar"
}

# Language Selection
source_language = st.selectbox(
    "Select Source Language",
    list(languages.keys())
)

target_language = st.selectbox(
    "Select Target Language",
    list(languages.keys()),
    index=1
)

# User Input
text = st.text_area(
    "Enter Text",
    height=150
)

# Translate Button
if st.button("Translate"):

    if text.strip() == "":
        st.warning("Please enter some text.")
    else:
        try:
            translated = GoogleTranslator(
                source=languages[source_language],
                target=languages[target_language]
            ).translate(text)

            st.success("Translation Successful!")

            st.subheader("Translated Text")
            st.text_area(
                "",
                translated,
                height=150
            )

        except Exception as e:
            st.error(f"Error: {e}")


st.markdown("---")
st.caption("Developed using Python, Streamlit and Deep Translator")
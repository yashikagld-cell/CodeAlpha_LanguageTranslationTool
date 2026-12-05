
import streamlit as st
from deep_translator import MyMemoryTranslator

st.set_page_config(
    page_title="LinguaAI - Language Translator",
    page_icon="🌍",
    layout="centered"
)

# Custom styling
st.markdown("""
<style>
.main {
    background-color: #101827;
}
h1 {
    text-align: center;
    color: #7dd3fc;
}
.subtitle {
    text-align: center;
    color: #cbd5e1;
    font-size: 17px;
}
.stButton button {
    background: linear-gradient(90deg, #2563eb, #7c3aed);
    color: white;
    border-radius: 10px;
    border: none;
    padding: 12px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# Supported languages
languages = [
    "English",
    "Hindi",
    "French",
    "Spanish",
    "German",
    "Japanese",
    "Chinese Simplified",
    "Arabic",
    "Bengali",
    "Urdu",
    "Portuguese",
    "Russian",
    "Tamil India",
    "Telugu",
    "Marathi",
    "Gujarati",
    "Punjabi",
    "Kannada",
    "Malayalam"
]

# Header
st.title("🌍 LinguaAI")
st.markdown(
    '<p class="subtitle">Break language barriers with AI-powered translation.</p>',
    unsafe_allow_html=True
)

st.divider()

# Language selection
col1, col2 = st.columns(2)

with col1:
    source = st.selectbox(
        "Translate from",
        languages,
        index=0
    )

with col2:
    target = st.selectbox(
        "Translate to",
        languages,
        index=1
    )

# Text input
st.subheader("✍️ Enter Your Text")

input_text = st.text_area(
    "Source text",
    placeholder="Type or paste your text here...",
    height=150,
    label_visibility="collapsed"
)

st.caption(f"Characters: {len(input_text)}")

# Translate
if st.button("🚀 Translate Now", use_container_width=True):

    if not input_text.strip():
        st.warning("Please enter some text first.")

    elif source == target:
        st.warning("Please select two different languages.")

    else:
        try:
            with st.spinner("Translating your text..."):

                translator = MyMemoryTranslator(
                    source=source.lower(),
                    target=target.lower()
                )

                result = translator.translate(input_text)

            st.session_state["translation"] = result
            st.session_state["target_language"] = target

            st.success("Translation completed successfully!")

        except Exception as error:
            st.error("Translation could not be completed.")
            st.info("Please check your internet connection or try again later.")
            st.caption(f"Technical details: {error}")

# Output
if "translation" in st.session_state:

    st.subheader("✨ Translated Result")

    st.text_area(
        "Translation",
        value=st.session_state["translation"],
        height=150,
        disabled=True
    )

    st.caption("Use the copy icon below to copy your translation.")

    st.code(
        st.session_state["translation"],
        language=None
    )

    st.caption(
        f"Translated into {st.session_state['target_language']}"
    )

st.divider()

st.markdown(
    "<center>Built with ❤️ using Python and Streamlit</center>",
    unsafe_allow_html=True
)

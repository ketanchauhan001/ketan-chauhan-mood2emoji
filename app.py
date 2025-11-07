import streamlit as st
from textblob import TextBlob


#Kid-safe Text Mood Detector (Mood2Emoji)

# A simple Streamlit app that takes a short sentence,
# checks if it’s safe for kids, and shows a mood emoji
# with a friendly explanation.


# Page setup (UI)
st.set_page_config(page_title="Mood2Emoji", page_icon="😊")

st.title("Kid-safe Text Mood Detector")
st.write("Type a short sentence below and I’ll guess its mood as an emoji!")


# Safety Setup

# List of words we don’t want to allow in the app
BAD_WORDS = ["stupid", "idiot", "hate", "kill", "dumb", "badword1"]


def is_safe(text: str) -> bool:
    """
    Check if the sentence contains any inappropriate words.
    Returns False if text is unsafe, True otherwise.
    """
    text = text.lower()
    for bad in BAD_WORDS:
        if bad in text:
            return False
    return True



# Mood Analysis Function
def analyze_mood(text: str):
    """
    Analyze the mood of the given text using TextBlob.
    Returns an emoji and a short explanation.
    """
    # Empty input
    if not text.strip():
        return "😐", "Please type something first!"

    # Unsafe or inappropriate content
    if not is_safe(text):
        return "😐", "Let's keep it friendly and safe 🙂"

    # Sentiment analysis using TextBlob
    polarity = TextBlob(text).sentiment.polarity

    # Interpret polarity score
    if polarity > 0.2:
        return "😀", "Sounds happy!"
    elif polarity < -0.2:
        return "😞", "Oh, that sounds sad."
    else:
        return "😐", "Seems neutral."



# Streamlit User Interface

user_text = st.text_input("Enter a sentence:")

if st.button("Detect Mood"):
    emoji, message = analyze_mood(user_text)
    st.markdown(f"## {emoji} {message}")


# Teacher Mode (optional)
with st.expander("Teacher Mode – How it works"):
    st.markdown("""
    **Mood Detection Flow:**
    1. You type a short sentence.  
    2. The app checks if it’s kid-safe.  
    3. TextBlob measures the mood (polarity).  
    4. The app shows an emoji and a one-line explanation.  

    **Mood Scale:**  
    - Positive → 😀  
    - Neutral → 😐  
    - Negative → 😞
    """)

st.caption("Made by Ketan Chauhan — for learners aged 12–16.")

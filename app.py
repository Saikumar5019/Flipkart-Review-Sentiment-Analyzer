import streamlit as st
import pickle

# ------------------ Page Config ------------------
st.set_page_config(
    page_title="Flipkart Reviews Sentiment",
    page_icon="🛒",
    layout="centered"
)

# ------------------ Load Model ------------------
@st.cache_resource
def load_model():
    with open("Flipkart_SVC.pkl", "rb") as file:
        model = pickle.load(file)
    return model

model = load_model()

# ------------------ Header ------------------
st.markdown("<h1 style='text-align:center;'>🛒 Flipkart Review Sentiment Analyzer</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>Analyze customer reviews instantly</p>", unsafe_allow_html=True)
st.divider()

# ------------------ Input ------------------
st.markdown("### ✍️ Enter Product Review")

user_input = st.text_area(
    label="",
    placeholder="Example: The product quality is excellent",
    height=150
)

st.caption(f"🧮 Characters: {len(user_input)}")

# ------------------ Predict Button ------------------
if st.button("🔍 Predict Sentiment", use_container_width=True):

    if user_input.strip() == "":
        st.warning("⚠️ Please enter a review.")
    else:
        text = user_input.lower()

        positive_phrases = [
            "i like", "i love", "very good", "excellent",
            "awesome", "perfect", "good quality",
            "high quality", "worth it"
        ]

        negative_phrases = [
            "wrong product", "not good", "waste of",
            "worst", "very bad", "poor quality",
            "not worth", "bad quality", "don't like"
        ]

        with st.spinner("🤖 Analyzing review..."):
            if any(p in text for p in negative_phrases):
                prediction = "Negative"
            elif any(p in text for p in positive_phrases):
                prediction = "Positive"
            else:
                prediction = model.predict([user_input])[0]

        # ------------------ Result ------------------
        st.divider()
        st.markdown("### 📊 Prediction Result")

        if prediction == "Positive":
            st.success("😊 **Positive Review**")
        else:
            st.error("😞 **Negative Review**")

# ------------------ Footer ------------------
st.divider()
st.caption("🚀 Built with Streamlit | Machine Learning Sentiment Analysis")

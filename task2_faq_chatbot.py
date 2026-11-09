import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(page_title="FAQ Chatbot", page_icon="💬", layout="centered")

FAQS = [
    {
        "question": "What is this chatbot?",
        "answer": "This is a simple FAQ chatbot that matches your question with a prepared list of frequently asked questions."
    },
    {
        "question": "What is artificial intelligence?",
        "answer": "Artificial intelligence (AI) is a field of computer science that enables machines to perform tasks that normally require human intelligence."
    },
    {
        "question": "What is machine learning?",
        "answer": "Machine learning is a branch of AI in which computers learn patterns from data and use them to make predictions or decisions."
    },
    {
        "question": "How do I contact support?",
        "answer": "Please contact the support team or administrator for help. Replace this answer with your organisation's actual contact details before submission."
    },
    {
        "question": "What are the project requirements?",
        "answer": "This demo requires Python, Streamlit, and scikit-learn. Install the packages listed in requirements.txt."
    },
    {
        "question": "How does the chatbot work?",
        "answer": "It converts the FAQ questions and the user's question into TF-IDF vectors, compares them using cosine similarity, and returns the answer with the closest match."
    },
    {
        "question": "Is the chatbot always correct?",
        "answer": "No. It selects the closest prepared FAQ and may not understand questions outside its FAQ list. Add more FAQs to improve its usefulness."
    },
    {
        "question": "How can I run this project?",
        "answer": "Open a terminal in the project folder, install the requirements, and run: streamlit run task2_faq_chatbot.py"
    },
]

st.title("💬 FAQ Chatbot")
st.write("Ask a question about AI or this project. The chatbot will find the closest matching FAQ.")

@st.cache_resource
def build_search_model():
    questions = [item["question"] for item in FAQS]
    vectorizer = TfidfVectorizer(lowercase=True, stop_words="english")
    matrix = vectorizer.fit_transform(questions)
    return vectorizer, matrix

vectorizer, faq_matrix = build_search_model()

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_question = st.chat_input("Type your question...")
if user_question:
    st.session_state.chat_history.append({"role": "user", "content": user_question})
    user_vector = vectorizer.transform([user_question])
    scores = cosine_similarity(user_vector, faq_matrix)[0]
    best_index = int(scores.argmax())
    best_score = float(scores[best_index])

    if best_score < 0.12:
        answer = "Sorry, I could not find a close FAQ for that question. Try asking about AI, machine learning, project requirements, or how the chatbot works."
    else:
        answer = FAQS[best_index]["answer"]

    st.session_state.chat_history.append({"role": "assistant", "content": answer})
    st.rerun()

with st.expander("View the prepared FAQs"):
    for item in FAQS:
        st.markdown(f"**Q: {item['question']}**")
        st.write(f"A: {item['answer']}")

if st.button("Clear chat"):
    st.session_state.chat_history = []
    st.rerun()

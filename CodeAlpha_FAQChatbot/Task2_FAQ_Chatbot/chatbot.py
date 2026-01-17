print("Chatbot started")

import string
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer

faqs = {
    "What is your name?": "I am a FAQ Chatbot.",
    "What services do you offer?": "We offer AI and web development services.",
    "How can I contact support?": "You can contact support via email.",
    "What is your refund policy?": "Refunds are available within 7 days."
}

def preprocess(text):
    text = text.lower()
    for char in string.punctuation:
        text = text.replace(char, "")
    return text

questions = list(faqs.keys())
processed_questions = [preprocess(q) for q in questions]

vectorizer = TfidfVectorizer()
tfidf = vectorizer.fit_transform(processed_questions)

def chatbot_response(user_input):
    user_input = preprocess(user_input)
    user_vec = vectorizer.transform([user_input])
    similarity = cosine_similarity(user_vec, tfidf)
    index = similarity.argmax()
    return faqs[questions[index]]

print("FAQ Chatbot (type 'exit' to quit)")

while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        break
    print("Bot:", chatbot_response(user_input))

import re

# Knowledge Base
responses = {
    "greeting": "Hello! Welcome to our customer support. How can I help you today?",
    
    "order": "You can check your order status by logging into your account and visiting the Orders section.",
    
    "return": "Our return policy allows returns within 30 days of purchase with a valid receipt.",
    
    "product": "Please tell me the product name, and I'll provide information about it.",
    
    "contact": "You can contact our support team at support@example.com or call 1800-123-456.",
    
    "thanks": "You're welcome! Happy to help.",
    
    "bye": "Thank you for visiting. Have a great day!"
}

# Keyword Mapping
keywords = {
    "greeting": ["hello", "hi", "hey"],
    "order": ["order", "delivery", "shipping", "status"],
    "return": ["return", "refund", "exchange"],
    "product": ["product", "item", "details"],
    "contact": ["contact", "support", "help", "phone"],
    "thanks": ["thanks", "thank you"],
    "bye": ["bye", "goodbye", "exit"]
}

def preprocess(text):
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)
    return text

def chatbot_response(user_input):
    user_input = preprocess(user_input)

    for intent, words in keywords.items():
        if any(word in user_input for word in words):
            return responses[intent]

    return "Sorry, I couldn't understand your query. Please rephrase it."

# Chat Loop
print("Customer Support Chatbot")
print("Type 'exit' to quit.\n")

while True:
    user = input("You: ")

    response = chatbot_response(user)
    print("Bot:", response)

    if user.lower() == "exit":
        break
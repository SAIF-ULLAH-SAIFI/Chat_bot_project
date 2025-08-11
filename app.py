from flask import Flask, request, render_template

app = Flask(__name__)

 
faq = {
    "hi": "Hello! How can I help you?",
    "hello": "Hi there! How can I assist you today?",
    "what is your name": "I am a simple chatbot created using Python and Flask.",
    "how are you": "I'm doing great, thanks for asking!",
    "what can you do": "I can answer basic questions and help with general information.",
    "what is python": "Python is a high-level programming language used for web development, AI, data science, and more.",
    "what is flask": "Flask is a lightweight Python web framework for building web applications.",
    "who created you": "I was created by a developer using Python and Flask.",
    "tell me a joke": "Why dont skeletons fight each other? They dont have the guts! ",
    "bye": "Goodbye! Have a great day!",
    "thank you": "You're welcome! ",
    "good morning": "Good morning! Hope you have a fantastic day ahead!",
    "good night": "Good night! Sweet dreams!"
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["GET"])
def get_bot_response():
    user_input = request.args.get("msg", "").strip().lower()

     
    if user_input in faq:
        return faq[user_input]
    else:
        return "Sorry, I didn't understand that. Can you rephrase?"

if __name__ == "__main__":
    app.run(debug=True)

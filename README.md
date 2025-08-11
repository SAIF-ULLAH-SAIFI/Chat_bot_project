 Flask FAQ Chatbot — Modern UI

A simple FAQ-based chatbot built using Python Flask for the backend and TailwindCSS for a clean, responsive frontend design.
This bot can answer predefined questions instantly, with a modern chat UI that works on both desktop and mobile.

---

 📌 Features

 💬 Real-time chatbot responses using Flask
 🎨 Responsive UI with TailwindCSS
 📱 Mobile-friendly layout
 ⚡ No database required — FAQ dictionary-based answers
 🔄 Easy to customize and expand

---

 🖼 Demo Screenshot

(Add your screenshot here after running the project)

---

 🚀 Installation & Setup

 1. Clone the Repository

```bash
git clone https://github.com/yourusername/flask-faq-chatbot.git
cd flask-faq-chatbot
```

 2. Create Virtual Environment (Optional but Recommended)

```bash
python -m venv venv
venv\Scripts\activate    On Windows
source venv/bin/activate   On Mac/Linux
```

 3. Install Dependencies

```bash
pip install flask
```

 4. Run the App

```bash
python app.py
```

---

 📂 Project Structure

```
flask-faq-chatbot/
│── templates/
│   └── index.html        Chatbot frontend
│── app.py                Flask backend
│── README.md             Project documentation
```

---

 🌐 Usage

1. Start the server:

   ```bash
   python app.py
   ```
2. Open your browser and go to:

   ```
   http://127.0.0.1:5000
   ```
3. Type a question like:

    `hi`
    `what is flask`
    `tell me a joke`
4. The bot will instantly reply based on the FAQ dictionary.

---

 🛠 Customization

 To add more answers, edit the `faq` dictionary inside `app.py`:

```python
faq = {
    "hi": "Hello! How can I help you?",
    "tell me a joke": "Why don’t skeletons fight each other? They don’t have the guts! 😂"
}
```

---

 📜 License

This project is licensed under the MIT License — you can freely use and modify it.

---
  

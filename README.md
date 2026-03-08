# 🤖 MyAgent — AI Website Q&A Agent

An AI Agent built with Python that scrapes any website and answers questions about it using **LLaMA 3.3 70B** via the **Groq API**.

---

## 💡 What It Does

- 🌐 **Scrapes** any website you give it automatically
- 🧠 **Understands** the content using LLaMA 3.3 70B
- 💬 **Answers** your questions based on the website content
- 🔁 **Remembers** chat history within the session

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Core language |
| Groq API | Free & fast LLM inference |
| LLaMA 3.3 70B | AI model for answering questions |
| urllib | Built-in web scraping |
| BeautifulSoup | HTML parsing & cleaning |

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/Sivaranjani257/MyAgent.git
cd MyAgent
```

### 2. Install dependencies
```bash
python -m pip install groq beautifulsoup4
```

### 3. Get your free Groq API key
- Go to [console.groq.com](https://console.groq.com)
- Sign up for free (no credit card needed)
- Create an API key

### 4. Add your API key
Open `project1.py` and replace:
```python
GROQ_API_KEY = "YOUR_GROQ_API_KEY"
```
with your actual key.

### 5. Run the agent
```bash
python project1.py
```

---

## 💬 Example Usage

```
🤖 AI Agent — Powered by Groq + LLaMA 3
🔗 Enter website URL: https://wikipedia.org

✅ Scraped 5800 characters of content
✅ Ready! You can now ask questions about the website.

You: What is this site about?
🤖 Agent: Wikipedia is a free online encyclopedia that anyone can edit...

You: Give me a summary in 100 words.
🤖 Agent: Wikipedia is a free online encyclopedia with over 7 million articles...
```

---

## Project Structure

```
MyAgent/
│
├── project1.py       # Main agent script
└── README.md         # You are here!
```

---

## 🔮 What's Next

- [ ] Multi-page website crawling
- [ ] Chat UI with Streamlit
- [ ] PDF document support
- [ ] Task automation (click, fill forms)
- [ ] Multi-agent system

---

##  Author

Built by **Sivaranjani Gunasekaran** as a first step into AI Agent development.

---

## ⭐ If you found this useful, give it a star!
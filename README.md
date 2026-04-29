# 🎯 NextAction

> **Stuck, not lazy. Get one clear next step.**

A calm, empowering Streamlit app that uses **Groq (LLaMA 3.3 70B)** + **LangChain** to give you one crystal-clear next action when you're feeling stuck.

---

## Stack

| Layer | Technology |
|---|---|
| UI | Streamlit + custom CSS |
| LLM | Groq API-LLaMA 3.3 70B Versatile |
| Prompt chaining | LangChain with chat history |
| Tracing / evals | LangSmith (optional) |
| Env management | python-dotenv |

---

## Quick Start

### 1. Clone & install

```bash
git clone https://github.com/YOUR_USERNAME/nextaction.git
cd nextaction
pip install -r requirements.txt
```

### 2. Set up environment

```bash
cp .env.example .env
# Edit .env and add your keys
```

Get a **free** Groq API key → https://console.groq.com  
Get a **free** LangSmith key → https://smith.langchain.com (optional)

### 3. Run

```bash
streamlit run app.py
```

Open http://localhost:8501

---

## Project Structure

```
nextaction/
├── app.py           # Streamlit UI + layout
├── chain.py         # LangChain chain, Groq LLM, memory, research queries
├── styles.py        # Custom CSS (light + dark mode)
├── requirements.txt
├── .env.example     # Template — copy to .env and fill in keys
├── .gitignore
└── README.md
```

---

## Features

- 💬 **Chat-style interface** Describe what you're stuck on in plain English
- ⚙️ **Context sidebar** set available time, energy level, and category
- ✦ **Action card** one clear, time-boxed next step
- 💡 **Why this?** brief science-backed explanation
- 🔍 **Research Helper** AI-generated search queries + related visuals
- 🧠 **Conversation memory** remembers the last 6 exchanges
- 🌙 **Dark / Light mode** toggle
- 📊 **LangSmith tracing** every prompt logged automatically when the key is set

---

## Environment Variables

| Variable | Required | Description |
|---|---|---|
| `GROQ_API_KEY` | ✅ Yes | From https://console.groq.com |
| `LANGSMITH_API_KEY` | No | From https://smith.langchain.com |
| `LANGSMITH_PROJECT` | No | Project name (default: `nextaction`) |

> ⚠️ Never commit your `.env` file. It's in `.gitignore`.

## Contributing
- Contributions are welcome! Here's how to get started:
1. Fork & clone
- `git clone https://github.com/YOUR_USERNAME/nextaction.git`
- cd nextaction
2. Create a branch
- `git checkout -b feature/your-feature-name`
3. Make your changes, then commit
- `git add .`
- `git commit -m "feat: describe your change"`
- `git push origin feature/your-feature-name`
4. Open a Pull Request
- Go to your fork on GitHub and click "Compare & pull request". Please include a short description of what you changed and why.

## Contribution Ideas
- AreaIdeas🧠 Prompts: Improve the system prompt for better, more specific actions🎨 UI: Improve mobile responsiveness, add animations🌍 i18nAdd support for other languages📊 HistoryAdd a session history / past actions log🔗 IntegrationsConnect to Notion, Todoist, or Google Calendar🧪 TestsAdd unit tests for chain.py parsing logic
- Code Style
- Keep functions small and focused
- Add a short docstring to any new function
- Test your changes locally with streamlit run app.py before submitting
- Reporting Issues
- Found a bug or have a feature request? Open an issue and include:
- What you expected to happen
- What actually happened
- Your Python version and OS


## 📄 License
-MIT License
```
Copyright (c) 2026 NextAction Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including, without limitation, the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES, OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT, OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

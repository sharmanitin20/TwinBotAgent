<div align="center">

# 🤖 TwinAgent — Nitin Sharma's Digital Twin

**An AI-powered chatbot that thinks, talks, and answers *as me* — 24/7**

[![Live Demo](https://img.shields.io/badge/🌐_Live_Demo-EC2-4f46e5?style=for-the-badge)](http://13.63.155.128:7860)
[![Telegram](https://img.shields.io/badge/✈️_Telegram_Bot-active-0088cc?style=for-the-badge)](https://t.me/)
[![Python](https://img.shields.io/badge/Python-3.14-3776ab?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Groq](https://img.shields.io/badge/LLM-Groq-f55036?style=for-the-badge)](https://groq.com)
[![Gradio](https://img.shields.io/badge/UI-Gradio_6-ff7c00?style=for-the-badge)](https://gradio.app)
[![AWS EC2](https://img.shields.io/badge/Deploy-AWS_EC2-ff9900?style=for-the-badge&logo=amazonaws&logoColor=white)](https://aws.amazon.com)

<br/>

> *"Instead of copy-pasting my resume to every recruiter, I built an AI that does it better."*

</div>

---

## ✨ What is TwinAgent?

TwinAgent is a **personal digital twin** — a chatbot trained on my background, experience, projects, and personality. Ask it anything about me and it answers *as Nitin*, grounded in real context from my data.

It runs 24/7 on AWS EC2, accessible via a Gradio web UI and a Telegram bot.

---

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        INPUTS                               │
│           🌐 Gradio Web UI    ✈️ Telegram Bot               │
└──────────────────┬──────────────────┬───────────────────────┘
                   │                  │
                   ▼                  ▼
┌─────────────────────────────────────────────────────────────┐
│                     CORE PIPELINE                           │
│                                                             │
│  🛡️ Guardrail  →  📚 RAG (BM25)  →  🧠 LLM (Groq)  ⇄  🔧 Tools │
│  Block bad         Fetch context     gpt-oss-120b      🔍 Search  │
│  input             from my data      via LangChain     🧮 Calc    │
│                                                        📅 Date    │
└──────────────────────────────┬──────────────────────────────┘
                               │
              ┌────────────────┴──────────────────┐
              │                                   │
              ▼                                   ▼
    ✅ Answer found                    ⚠️ LLM doesn't know
    ✨ clean_output()                  ✈️ Telegram → 🔔 Pushover
    💬 Reply to visitor                📱 Nitin's phone notified
                                       (only when truly stuck)
              │
              ▼
┌─────────────────────────────────────────────────────────────┐
│              ASYNC BACKGROUND (every reply)                 │
│       📊 Evaluate quality   💾 Save Q&A   🔁 Feedback loop │
└─────────────────────────────────────────────────────────────┘
```

---

## 🧩 Key Components

| Module | File | What it does |
|---|---|---|
| **App** | `app.py` | Gradio UI with sidebar — profile, links, companies, architecture |
| **Context & RAG** | `context.py` | BM25 retrieval over Nitin's personal data |
| **Tools** | `tools.py` | `record_user_details`, `record_unknown_question` |
| **Guardrail** | `guardrail.py` | Blocks off-topic / harmful input before it hits the LLM |
| **Evaluator** | `Evaluators.py` | Async quality scoring of every response |
| **Styling** | `styling.py` | CSS + JS for the dark-themed Gradio UI |
| **Telegram** | `telegram_bot/listener.py` | Listens for messages, routes to same LLM pipeline |

---

## 🚀 Features

- 🧠 **Groq-powered LLM** — blazing fast inference with `gpt-oss-120b`
- 📚 **RAG with BM25** — answers grounded in real personal context, not hallucinations
- 🛡️ **Guardrails** — filters bad input before it reaches the model
- 🔧 **Tool use** — web search, calculator, date/time via LangChain tool loop
- 📊 **Async evaluator** — logs and scores every Q&A for continuous improvement
- ✈️ **Telegram bot** — same twin accessible via Telegram
- 🔔 **Pushover alerts** — Nitin gets a phone notification only when LLM can't answer
- 🌐 **24/7 on AWS EC2** — systemd services auto-restart on crash or reboot
- 🖼️ **Sidebar UI** — profile photo, LinkedIn/GitHub/HuggingFace, company cards, app links

---

## 🖥️ UI Preview

```
┌──────────────────┬──────────────────────────────────────────┐
│  [Profile Photo] │  Nitin Sharma                            │
│  Nitin Sharma    │  AI & ML Student · ask me anything       │
│  AI & ML Student │                                          │
│                  │  ┌──────────────────────────────────┐    │
│  🔗 LinkedIn     │  │  Hi! I'm Nitin's digital twin... │    │
│  ⌥  GitHub       │  └──────────────────────────────────┘    │
│  🤗 HuggingFace  │                                          │
│                  │  [Type a message...          ] [ → ]     │
│  Experience      │                                          │
│  • Mylo          │  Tell me about your AI journey           │
│  • Jungleworks   │  What projects are you building?         │
│                  │  What tools do you use?                  │
│  Apps            │  How can I collaborate with you?         │
│  📱 Play Store   │                                          │
│                  │                                          │
│  ⚙️ How it works │                                          │
└──────────────────┴──────────────────────────────────────────┘
```

---

## ⚡ Quick Start (local)

```bash
# 1. Clone
git clone https://github.com/sharmanitin20/TwinBotAgent.git
cd TwinBotAgent

# 2. Create venv & install
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 3. Set up secrets
cp .env.example .env
# Fill in your GROQ_API_KEY, PUSHOVER_TOKEN, TELEGRAM_BOT_TOKEN

# 4. Run
python app.py
# → open http://localhost:7860
```

---

## ☁️ Deployment (AWS EC2)

Runs on **t3.micro Ubuntu** (free tier) in eu-north-1 with two systemd services:

```bash
# Gradio web app
sudo systemctl status twinagent

# Telegram bot listener
sudo systemctl status twinagent-listener
```

Both auto-restart on crash or server reboot.

---

## 🔐 Environment Variables

Create a `.env` file (never commit this):

```env
GROQ_API_KEY=your_groq_key
PUSHOVER_TOKEN=your_pushover_token
PUSHOVER_USER=your_pushover_user
TELEGRAM_BOT_TOKEN=your_telegram_token
```

---

## 🗂️ Project Structure

```
TwinBotAgent/
├── app.py                  # Main Gradio app
├── context.py              # System prompt + BM25 RAG
├── tools.py                # LangChain tools
├── guardrail.py            # Input/output safety
├── Evaluators.py           # Async quality evaluation
├── styling.py              # CSS + JS theming
├── requirements.txt
├── telegram_bot/
│   └── listener.py         # Telegram bot
└── Data_me/                # Personal context data (gitignored)
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| LLM | Groq — `gpt-oss-120b` |
| Orchestration | LangChain |
| Retrieval | BM25 (rank_bm25) |
| UI | Gradio 6 |
| Notifications | Pushover API |
| Messaging | Telegram Bot API |
| Infra | AWS EC2 t3.micro |
| Process mgmt | systemd |
| Language | Python 3.14 |

---

## 👤 About Nitin

**Nitin Sharma** — AI & ML Student · Builder

[![LinkedIn](https://img.shields.io/badge/LinkedIn-nitin--sharma-0077b5?style=flat&logo=linkedin)](https://www.linkedin.com/in/nitin-sharma-938591242)
[![GitHub](https://img.shields.io/badge/GitHub-sharmanitin20-181717?style=flat&logo=github)](https://github.com/sharmanitin20)
[![HuggingFace](https://img.shields.io/badge/HuggingFace-NitinSharmaDS-ff9d00?style=flat)](https://huggingface.co/NitinSharmaDS)

Previously at **[Mylo](https://mylofamily.com/)** and **[Jungleworks](https://jungleworks.com/)**.

---

<div align="center">

Built with ❤️ by Nitin Sharma · [Live Demo](http://13.63.155.128:7860)

</div>

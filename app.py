import os
import base64
import threading
from langchain_groq import ChatGroq
from context import TWIN_SYSTEM_PROMPT, get_context
from tools import tools, handle_tool_calls
from styling import CSS, JS
from guardrail import check_input, clean_output
from Evaluators import evaluate
from dotenv import load_dotenv
import gradio as gr

load_dotenv(override=True)

MODEL_NAME = 'openai/gpt-oss-120b'
groq_api_key = os.getenv("GROQ_API_KEY")
system = [{"role": "system", "content": TWIN_SYSTEM_PROMPT}]
llm = ChatGroq(groq_api_key=groq_api_key, model=MODEL_NAME)
llm = llm.bind_tools(tools)

# Load profile photo if available, else use None
_photo_path = next((p for p in ["Data_me/nitin.jpeg", "Data_me/nitin.jpeg"] if os.path.exists(p)), None)
if _photo_path:
    with open(_photo_path, "rb") as f:
        _b64 = base64.b64encode(f.read()).decode()
    PHOTO_HTML = f'<img src="data:image/jpeg;base64,{_b64}" class="profile-photo" alt="Nitin Sharma"/>'
else:
    PHOTO_HTML = '<div class="profile-avatar">NS</div>'

SIDEBAR_HTML = f"""
<div class="sidebar">
  <div class="profile-section">
    <div class="profile-photo-wrapper">
      {PHOTO_HTML}
    </div>
    <h2 class="profile-name">Nitin Sharma</h2>
    <p class="profile-tagline">AI &amp; ML Student · Builder</p>
  </div>

  <div class="links-section">
    <a href="https://www.linkedin.com/in/nitin-sharma-938591242" target="_blank" class="profile-link">
      <span class="link-icon">🔗</span> LinkedIn
    </a>
    <a href="https://github.com/sharmanitin20" target="_blank" class="profile-link">
      <span class="link-icon">⌥</span> GitHub
    </a>
    <a href="https://huggingface.co/NitinSharmaDS" target="_blank" class="profile-link">
      <span class="link-icon">🤗</span> HuggingFace
    </a>
  </div>

  <div class="companies-section">
    <h3 class="section-title">Experience</h3>
    <a href="https://mylofamily.com/" target="_blank" class="company-card">
      <div class="company-name">Mylo</div>
      <div class="company-desc">Parenting &amp; Family Platform</div>
    </a>
    <a href="https://jungleworks.com/" target="_blank" class="company-card">
      <div class="company-name">Jungleworks</div>
      <div class="company-desc">SaaS &amp; Logistics Tech</div>
    </a>
  </div>

  <div class="apps-section">
    <h3 class="section-title">Apps</h3>
    <a href="https://play.google.com/store/apps/details?id=in.mylo.pregnancy.baby.app" target="_blank" class="app-badge">
      📱 Mylo on Play Store
    </a>
  </div>

  <div class="arch-section">
    <details>
      <summary class="arch-summary">⚙️ How it works</summary>
      <div class="arch-diagram">
        <div class="arch-row">
          <div class="arch-chip chip-indigo">🌐 Web UI</div>
          <div class="arch-chip chip-blue">✈️ Telegram</div>
        </div>
        <div class="arch-arrow">↓</div>
        <div class="arch-chip chip-red">🛡️ Guardrail</div>
        <div class="arch-arrow">↓</div>
        <div class="arch-chip chip-amber">📚 RAG (BM25)</div>
        <div class="arch-arrow">↓</div>
        <div class="arch-chip chip-purple arch-main">🧠 LLM — Groq</div>
        <div class="arch-arrow">⇄</div>
        <div class="arch-tools">
          <span class="arch-tool">🔍 Search</span>
          <span class="arch-tool">🧮 Calc</span>
          <span class="arch-tool">📅 Date</span>
        </div>
        <div class="arch-arrow">↓</div>
        <div class="arch-chip chip-cyan">✨ clean_output</div>
        <div class="arch-arrow">↓</div>
        <div class="arch-row">
          <div class="arch-chip chip-indigo">💬 Reply</div>
          <div class="arch-chip chip-red arch-small">⚠️ → 🔔 Pushover</div>
        </div>
        <div class="arch-note">Pushover alerts Nitin only when LLM can't answer</div>
        <div class="arch-row" style="margin-top:6px">
          <span class="arch-tool">📊 Eval</span>
          <span class="arch-tool">💾 Save</span>
          <span class="arch-tool">🔁 Loop</span>
        </div>
        <div class="arch-note">async background after every reply</div>
      </div>
    </details>
  </div>
</div>
"""

EXAMPLES = [
    "Tell me about your journey into AI and machine learning.",
    "What projects are you currently building?",
    "What AI tools and frameworks do you work with?",
    "How can I get in touch or collaborate with you?",
]


def chat(message: str, history: list) -> str:
    allowed, block_reason = check_input(message)
    if not allowed:
        return block_reason

    context = get_context(message, top_k=3)
    rag_block = f"\n\n**Relevant context:**\n{context}" if context else ""

    user_message = {"role": "user", "content": message + rag_block}
    messages = system + history + [user_message]

    response = llm.invoke(messages)

    while getattr(response, "tool_calls", None):
        tool_calls = response.tool_calls
        results = handle_tool_calls(tool_calls)
        messages.append(response)
        messages.extend(results)
        response = llm.invoke(messages)

    final = clean_output(response.content)

    threading.Thread(
        target=evaluate,
        args=(message, context, final),
        daemon=True,
    ).start()

    return final


def respond(message, history):
    if not message.strip():
        return "", history
    dict_history = []
    for item in (history or []):
        if isinstance(item, dict):
            dict_history.append(item)
        else:
            u, a = item
            if u: dict_history.append({"role": "user", "content": u})
            if a: dict_history.append({"role": "assistant", "content": a})
    bot_response = chat(message, dict_history)
    new_history = dict_history + [
        {"role": "user", "content": message},
        {"role": "assistant", "content": bot_response},
    ]
    return "", new_history


if __name__ == "__main__":
    with gr.Blocks() as demo:
        with gr.Row(elem_id="main-row"):
            with gr.Column(scale=1, min_width=260, elem_id="sidebar-col"):
                gr.HTML(SIDEBAR_HTML)
            with gr.Column(scale=3, elem_id="chat-col"):
                gr.HTML('<h1 class="chat-title">Nitin Sharma</h1><p class="chat-subtitle">AI &amp; ML Student · ask me anything about my background</p>')
                chatbot = gr.Chatbot(
                    show_label=False,
                    elem_id="chatbot",
                    height=460,
                )
                with gr.Row(elem_id="input-row"):
                    msg = gr.Textbox(
                        placeholder="Type a message...",
                        show_label=False,
                        elem_id="msg-box",
                        scale=10,
                    )
                    submit = gr.Button("→", variant="primary", elem_id="submit-btn", scale=1)
                gr.Examples(examples=EXAMPLES, inputs=msg)

        submit.click(respond, [msg, chatbot], [msg, chatbot])
        msg.submit(respond, [msg, chatbot], [msg, chatbot])

    demo.launch(server_name="0.0.0.0", css=CSS, js=JS, theme=gr.themes.Base())

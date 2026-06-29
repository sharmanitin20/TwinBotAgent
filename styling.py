"""Styling constants for Nitin Sharma's digital twin Gradio app."""

# ── Accent palette (classy / elegant) ─────────────────────────────────────────
CHAMPAGNE  = "#c9a84c"   # primary — warm champagne gold
SLATE_BLUE = "#3d6e8f"   # user bubbles — muted slate blue
MAUVE      = "#7a5c8a"   # assistant stripe — dusty mauve

EXAMPLES = [
    "Tell me about your journey into AI and machine learning.",
    "What projects are you currently building?",
    "What AI tools and frameworks do you work with?",
    "How can I get in touch or collaborate with you?",
]

CSS = """
:root {
  --twin-gold:    #c9a84c;
  --twin-blue:    #3d6e8f;
  --twin-purple:  #7a5c8a;
  --twin-bg:      #080b12;
  --twin-surface: #0f1220;
  --twin-surface-2: #151825;
  --twin-border:  #252836;
  --twin-border-strong: #353848;
  --twin-text:    #e5e3de;
  --twin-muted:   #7a7a88;
}

/* Light mode palette — accents unchanged */
body:not(.dark) {
  --twin-bg:       #f2f1ee;
  --twin-surface:  #ffffff;
  --twin-surface-2: #eae9e5;
  --twin-border:   #d8d6d0;
  --twin-border-strong: #b0aea6;
  --twin-text:     #1a1814;
  --twin-muted:    #6a6860;
}

footer, .built-with, .show-api, .api-docs { display: none !important; }

html, body, gradio-app { background: var(--twin-bg) !important; }

/* ── Layout ─────────────────────────────────────────────────────────────────── */
.gradio-container {
  background: var(--twin-bg) !important;
  color: var(--twin-text) !important;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
  width: 100% !important;
  max-width: 880px !important;
  min-width: 0 !important;
  margin: 0 auto !important;
  padding: 36px 28px 52px !important;
}
.gradio-container .main,
.gradio-container .contain,
.gradio-container .wrap { width: 100% !important; max-width: 100% !important; min-width: 0 !important; }
.gradio-container * { min-width: 0; }

/* ── Header ─────────────────────────────────────────────────────────────────── */
.gradio-container h1 {
  color: var(--twin-text) !important;
  font-size: 24px !important;
  font-weight: 700 !important;
  letter-spacing: -0.02em !important;
  border-left: 3px solid var(--twin-gold);
  padding-left: 12px !important;
  margin: 4px 0 4px !important;
  text-align: left !important;
}
/* Subtitle paragraph rendered just below h1 */
.gradio-container .subtitle,
.gradio-container h1 + p {
  color: var(--twin-muted) !important;
  font-size: 13px !important;
  padding-left: 15px !important;
  margin: 0 0 20px !important;
  letter-spacing: 0.04em !important;
}

/* ── Sharp corners everywhere ────────────────────────────────────────────────── */
.chatbot, .chatbot *, .block, .form,
button, input, textarea, .examples button { border-radius: 0 !important; }

/* ── Block surfaces ─────────────────────────────────────────────────────────── */
.block, .form { background: transparent !important; box-shadow: none !important; }

/* ── Hide chatbot label strip ───────────────────────────────────────────────── */
.chatbot > .block-label, .chatbot > label,
.chatbot .label-wrap, .chatbot .block-label,
.chatbot > .label-container { display: none !important; }

/* ── Chatbot frame ──────────────────────────────────────────────────────────── */
.chatbot, .chatbot.block {
  background: var(--twin-surface) !important;
  border: 1px solid var(--twin-border) !important;
  min-height: 460px !important;
  box-shadow: none !important;
}
.chatbot .placeholder, .chatbot .placeholder * { color: var(--twin-muted) !important; }

/* ── Message rows ───────────────────────────────────────────────────────────── */
.message-row, .message-row > div, .message-row .role,
.message-wrap, .bubble-wrap {
  background: transparent !important; border: 0 !important; box-shadow: none !important;
}

.message-row .message, .message-row .message-bubble, .message-row .bubble {
  border: 0 !important; box-shadow: none !important; padding: 6px 10px !important;
}

/* User bubbles — slate blue */
.message-row.user-row .message,
.message-row.user-row .message-bubble,
.message-row.user-row .bubble,
.message-row[data-role="user"] .message,
.message-row[data-role="user"] .message-bubble {
  background: var(--twin-blue) !important;
  color: #ffffff !important;
}

/* Assistant bubbles — deep surface */
.message-row.bot-row .message,
.message-row.bot-row .message-bubble,
.message-row.bot-row .bubble,
.message-row[data-role="assistant"] .message,
.message-row[data-role="assistant"] .message-bubble {
  background: var(--twin-surface-2) !important;
  color: var(--twin-text) !important;
}

/* Mauve left stripe on assistant messages */
.message-row.bot-row .message,
.message-row.bot-row .bubble,
.message-row.bot-row .message-bubble,
.message-row[data-role="assistant"] .message,
.message-row[data-role="assistant"] .bubble,
.message-row[data-role="assistant"] .message-bubble {
  border-left: 2px solid var(--twin-purple) !important;
}

/* Suppress stripe on nested elements */
.message-row.bot-row .message .message,
.message-row.bot-row .message .bubble,
.message-row.bot-row .message .message-bubble,
.message-row.bot-row .bubble .message,
.message-row.bot-row .bubble .bubble,
.message-row.bot-row .bubble .message-bubble,
.message-row.bot-row .message-bubble .message,
.message-row.bot-row .message-bubble .bubble,
.message-row.bot-row .message-bubble .message-bubble,
.message-row[data-role="assistant"] .message .message,
.message-row[data-role="assistant"] .message .bubble,
.message-row[data-role="assistant"] .message .message-bubble,
.message-row[data-role="assistant"] .bubble .message,
.message-row[data-role="assistant"] .bubble .bubble,
.message-row[data-role="assistant"] .bubble .message-bubble,
.message-row[data-role="assistant"] .message-bubble .message,
.message-row[data-role="assistant"] .message-bubble .bubble,
.message-row[data-role="assistant"] .message-bubble .message-bubble {
  border-left: 0 !important;
}

/* ── Uniform bubble typography ───────────────────────────────────────────────── */
.message-row .message,
.message-row .message-bubble,
.message-row .bubble { font-size: 14px !important; line-height: 1.6 !important; }

.message-row .message p,
.message-row .message-bubble p,
.message-row .bubble p,
.message-row .prose p {
  font-size: 14px !important; line-height: 1.6 !important;
  margin: 0 0 8px !important; color: inherit !important;
}
.message-row .message p:last-child,
.message-row .message-bubble p:last-child,
.message-row .bubble p:last-child,
.message-row .prose p:last-child { margin-bottom: 0 !important; }

/* Strip internal borders / backgrounds inside bubbles */
.message-row .message *,
.message-row .message-bubble *,
.message-row .bubble * {
  background: transparent !important;
  border-color: transparent !important;
  box-shadow: none !important;
  color: inherit !important;
}
.message-row .message a,
.message-row .message-bubble a { color: var(--twin-gold) !important; text-decoration: underline; }

/* ── Input area ─────────────────────────────────────────────────────────────── */
.input-row, .gr-input-row, .chat-input-row,
form[class*="input"] { align-items: stretch !important; }

textarea, input[type="text"] {
  background: var(--twin-surface) !important;
  border: 1px solid var(--twin-border) !important;
  color: var(--twin-text) !important;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
  font-size: 14px !important;
  padding: 12px 14px !important;
  line-height: 1.45 !important;
  min-height: 48px !important;
}
textarea:focus, input[type="text"]:focus {
  border-color: var(--twin-gold) !important;
  outline: none !important;
  box-shadow: 0 0 0 1px var(--twin-gold) !important;
}
textarea::placeholder, input::placeholder { color: var(--twin-muted) !important; }

/* ── Buttons ────────────────────────────────────────────────────────────────── */
button {
  font-family: 'JetBrains Mono', 'SF Mono', Menlo, monospace !important;
  letter-spacing: 0.10em !important;
  text-transform: uppercase !important;
  font-size: 11px !important;
  font-weight: 600 !important;
  border: 1px solid var(--twin-border) !important;
  background: transparent !important;
  color: var(--twin-text) !important;
  padding: 0 16px !important;
  min-height: 48px !important;
  align-self: stretch !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
  cursor: pointer;
  transition: background 0.12s ease, color 0.12s ease, border-color 0.12s ease;
}
button:hover { border-color: var(--twin-gold) !important; color: var(--twin-gold) !important; }

button.primary, button[variant="primary"], button.submit,
button.submit-button, .submit-button, button.lg.primary {
  background: var(--twin-gold) !important;
  border: 1px solid var(--twin-gold) !important;
  color: #0d0d0d !important;
  min-height: 48px !important;
  align-self: stretch !important;
  padding: 0 14px !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
}
button.primary:hover, button.submit:hover,
.submit-button:hover, button.lg.primary:hover {
  background: #dfc06a !important;
  border-color: #dfc06a !important;
  color: #0d0d0d !important;
}

button.submit svg, button.submit-button svg, .submit-button svg,
button.primary svg, button[variant="primary"] svg {
  width: 18px !important; height: 18px !important;
  margin: 0 auto !important; display: block !important;
  align-self: center !important;
  color: #0d0d0d !important;
  fill: currentColor !important; stroke: currentColor !important;
}

/* ── Examples ───────────────────────────────────────────────────────────────── */
.examples, .examples-holder, [data-testid="examples"] {
  background: transparent !important; padding: 0 !important; margin-top: 16px !important;
}
.examples table, .examples-table { background: transparent !important; border: 0 !important; }
.examples button, .example, .examples td button, [data-testid="examples"] button {
  background: var(--twin-surface) !important;
  border: 1px solid var(--twin-border) !important;
  color: var(--twin-muted) !important;
  text-transform: none !important;
  letter-spacing: 0 !important;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
  font-size: 13px !important;
  font-weight: 400 !important;
  padding: 10px 14px !important;
  text-align: left !important;
  min-height: 0 !important;
  align-self: auto !important;
  display: inline-block !important;
}
.examples button:hover, .example:hover, [data-testid="examples"] button:hover {
  border-color: var(--twin-gold) !important;
  color: var(--twin-gold) !important;
  background: var(--twin-surface) !important;
}

/* ── Icon buttons ───────────────────────────────────────────────────────────── */
.icon-button, .chatbot .icon-button {
  color: var(--twin-muted) !important; background: transparent !important;
  border: 0 !important; min-height: 0 !important; align-self: auto !important;
  padding: 4px !important; display: inline-flex !important;
  align-items: center !important; justify-content: center !important;
}
.icon-button:hover, .chatbot .icon-button:hover { color: var(--twin-gold) !important; }

/* ── Scrollbar ──────────────────────────────────────────────────────────────── */
::-webkit-scrollbar { width: 8px; height: 8px; }
::-webkit-scrollbar-track { background: var(--twin-bg); }
::-webkit-scrollbar-thumb { background: var(--twin-border-strong); }
::-webkit-scrollbar-thumb:hover { background: var(--twin-purple); }

/* ── Selection ──────────────────────────────────────────────────────────────── */
::selection { background: var(--twin-gold); color: #0d0d0d; }

/* ── Wide layout for sidebar ─────────────────────────────────────────────────── */
.gradio-container {
  max-width: 1200px !important;
  padding: 24px 20px 40px !important;
}

/* ── Chat title / subtitle (inside Blocks) ───────────────────────────────────── */
.chat-title {
  color: var(--twin-text) !important;
  font-size: 22px !important;
  font-weight: 700 !important;
  border-left: 3px solid var(--twin-gold) !important;
  padding-left: 12px !important;
  margin: 0 0 4px !important;
}
.chat-subtitle {
  color: var(--twin-muted) !important;
  font-size: 13px !important;
  padding-left: 15px !important;
  margin: 0 0 16px !important;
}

/* ── Sidebar ─────────────────────────────────────────────────────────────────── */
#sidebar-col {
  border-right: 1px solid var(--twin-border) !important;
  padding-right: 24px !important;
  padding-top: 8px !important;
}

.sidebar {
  display: flex;
  flex-direction: column;
  gap: 28px;
  position: sticky;
  top: 24px;
}

/* Profile section */
.profile-section { text-align: center; }

.profile-photo-wrapper {
  width: 110px;
  height: 110px;
  border-radius: 50%;
  overflow: hidden;
  margin: 0 auto 14px;
  border: 2px solid var(--twin-gold);
}
.profile-photo {
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: top center;
}
.profile-avatar {
  width: 110px;
  height: 110px;
  border-radius: 50%;
  background: var(--twin-surface-2);
  border: 2px solid var(--twin-gold);
  margin: 0 auto 14px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 28px;
  font-weight: 700;
  color: var(--twin-gold);
  letter-spacing: 0.05em;
}
.profile-name {
  color: var(--twin-text) !important;
  font-size: 17px !important;
  font-weight: 700 !important;
  margin: 0 0 4px !important;
  border: none !important;
  padding: 0 !important;
}
.profile-tagline {
  color: var(--twin-muted) !important;
  font-size: 12px !important;
  margin: 0 !important;
  letter-spacing: 0.03em !important;
}

/* Links */
.links-section { display: flex; flex-direction: column; gap: 8px; }

.profile-link {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 9px 12px;
  background: var(--twin-surface);
  border: 1px solid var(--twin-border);
  color: var(--twin-text) !important;
  text-decoration: none !important;
  font-size: 13px;
  transition: border-color 0.15s, color 0.15s;
}
.profile-link:hover {
  border-color: var(--twin-gold);
  color: var(--twin-gold) !important;
}
.link-icon { font-size: 14px; }

/* Section title */
.section-title {
  color: var(--twin-muted) !important;
  font-size: 10px !important;
  font-weight: 600 !important;
  letter-spacing: 0.12em !important;
  text-transform: uppercase !important;
  margin: 0 0 10px !important;
  border: none !important;
  padding: 0 !important;
}

/* Companies */
.companies-section { display: flex; flex-direction: column; gap: 0; }

.company-card {
  display: block;
  padding: 10px 12px;
  border: 1px solid var(--twin-border);
  border-bottom: none;
  text-decoration: none !important;
  transition: border-color 0.15s, background 0.15s;
}
.company-card:last-child { border-bottom: 1px solid var(--twin-border) !important; }
.company-card:hover { border-color: var(--twin-gold) !important; background: var(--twin-surface); }

.company-name {
  color: var(--twin-text);
  font-size: 13px;
  font-weight: 600;
  margin-bottom: 2px;
}
.company-desc {
  color: var(--twin-muted);
  font-size: 11px;
}

/* Apps */
.apps-section { display: flex; flex-direction: column; gap: 0; }

.app-badge {
  display: block;
  padding: 9px 12px;
  background: var(--twin-surface);
  border: 1px solid var(--twin-border);
  color: var(--twin-text) !important;
  text-decoration: none !important;
  font-size: 12px;
  transition: border-color 0.15s, color 0.15s;
}
.app-badge:hover { border-color: var(--twin-gold); color: var(--twin-gold) !important; }

/* ── Architecture diagram ────────────────────────────────────────────────────── */
.arch-section { margin-top: 18px; }
.arch-summary {
  font-size: 11px; font-weight: 700; color: var(--twin-muted);
  cursor: pointer; list-style: none; padding: 6px 0;
  border-top: 1px solid var(--twin-border);
  letter-spacing: .3px;
}
.arch-summary:hover { color: var(--twin-gold); }
.arch-diagram {
  display: flex; flex-direction: column; align-items: center;
  gap: 4px; padding: 10px 4px 6px; font-size: 10px;
}
.arch-row { display: flex; gap: 6px; justify-content: center; flex-wrap: wrap; }
.arch-chip {
  border-radius: 6px; border: 1px solid; padding: 4px 8px;
  font-size: 10px; font-weight: 600; text-align: center;
}
.arch-main { font-size: 11px; padding: 5px 12px; border-width: 1.5px; }
.arch-small { font-size: 9px; }
.arch-arrow { color: var(--twin-muted); font-size: 12px; line-height: 1; }
.arch-tools { display: flex; gap: 5px; flex-wrap: wrap; justify-content: center; }
.arch-tool {
  background: #05966915; border: 1px solid #059669; color: #059669;
  border-radius: 12px; padding: 2px 7px; font-size: 9px; font-weight: 600;
}
.arch-note { font-size: 8.5px; color: var(--twin-muted); text-align: center; max-width: 180px; line-height: 1.4; }
.chip-indigo { border-color:#4f46e5; color:#4f46e5; background:#4f46e510; }
.chip-blue   { border-color:#0088cc; color:#0088cc; background:#0088cc10; }
.chip-red    { border-color:#dc2626; color:#dc2626; background:#dc262610; }
.chip-amber  { border-color:#d97706; color:#d97706; background:#d9770610; }
.chip-purple { border-color:#7c3aed; color:#7c3aed; background:#7c3aed12; }
.chip-cyan   { border-color:#0891b2; color:#0891b2; background:#0891b210; }

/* ── Mobile ─────────────────────────────────────────────────────────────────── */
@media (max-width: 768px) {
  .gradio-container { padding: 16px 12px 32px !important; }
  #sidebar-col { border-right: none !important; border-bottom: 1px solid var(--twin-border) !important; padding-right: 0 !important; padding-bottom: 20px !important; }
  .sidebar { flex-direction: row; flex-wrap: wrap; gap: 16px; }
  .profile-section { flex: 0 0 100%; }
}
"""

JS = """
() => {
  document.title = 'Nitin Sharma | Digital Twin';

  const focusInput = () => {
    const areas = document.querySelectorAll('textarea');
    if (areas.length) areas[areas.length - 1].focus();
  };
  setTimeout(focusInput, 300);

  // Re-focus input after assistant finishes responding
  const watchTextarea = (area) => {
    if (area.dataset.twinWatched) return;
    area.dataset.twinWatched = '1';
    let wasDisabled = area.disabled || area.readOnly;
    new MutationObserver(() => {
      const isDisabled = area.disabled || area.readOnly;
      if (wasDisabled && !isDisabled) area.focus();
      wasDisabled = isDisabled;
    }).observe(area, { attributes: true, attributeFilter: ['disabled', 'readonly'] });
  };

  const scan = () => document.querySelectorAll('textarea').forEach(watchTextarea);
  setTimeout(scan, 500);
  new MutationObserver(scan).observe(document.body, { childList: true, subtree: true });
}
"""

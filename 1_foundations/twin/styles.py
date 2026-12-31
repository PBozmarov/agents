"""Styling constants for the digital twin Gradio app."""

OFF_WHITE = "#faf9f5"
MINT = "#a5e8ce"
MINT_DEEP = "#0f6149"

EXAMPLES = [
    "Tell me about your background and experience.",
    "What kinds of projects are you working on now?",
    "What are your strongest technical skills?",
    "How can I get in touch with you?",
]

CSS = """
/* Off-white + mint. One light palette, used even when the system is in dark mode.
   Gradio splits selectors on commas and prefixes each part, so avoid :is(a, b),
   and avoid .gradio-container inside @media (it would never match). */
:root, .dark {
  --twin-bg: #faf9f5;
  --twin-surface: #fffefc;
  --twin-sunken: #f4f3ed;
  --twin-border: #e8e6dd;
  --twin-mint: #a5e8ce;
  --twin-mint-hover: #8fdfc0;
  --twin-mint-soft: #ddf6ec;
  --twin-mint-deep: #0f6149;
  --twin-text: #17231e;
  --twin-muted: #64716b;
  --twin-font: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
  --twin-mono: 'JetBrains Mono', 'SF Mono', Menlo, monospace;
  --twin-shadow: 0 1px 2px rgba(23, 35, 30, 0.03), 0 16px 40px -16px rgba(23, 35, 30, 0.10);
  color-scheme: light;
}

/* Gradio's own theme variables, so parts not styled below still match */
body, body.dark, .gradio-container, .dark .gradio-container {
  --body-background-fill: var(--twin-bg) !important;
  --body-text-color: var(--twin-text) !important;
  --body-text-color-subdued: var(--twin-muted) !important;
  --background-fill-primary: var(--twin-surface) !important;
  --background-fill-secondary: var(--twin-sunken) !important;
  --block-background-fill: var(--twin-surface) !important;
  --block-label-text-color: var(--twin-muted) !important;
  --border-color-primary: var(--twin-border) !important;
  --border-color-accent: var(--twin-mint) !important;
  --color-accent: var(--twin-mint-deep) !important;
  --color-accent-soft: var(--twin-mint-soft) !important;
  --link-text-color: var(--twin-mint-deep) !important;
  --link-text-color-hover: var(--twin-text) !important;
}

footer, .built-with, .show-api, .api-docs { display: none !important; }

html, body, gradio-app { background: var(--twin-bg) !important; }

/* ---------- Layout ---------- */
.gradio-container {
  background: var(--twin-bg) !important;
  color: var(--twin-text) !important;
  font-family: var(--twin-font) !important;
  -webkit-font-smoothing: antialiased;
  width: 100% !important;
  max-width: 880px !important;
  min-width: 0 !important;
  margin: 0 auto !important;
  padding: clamp(24px, 4vw, 40px) clamp(14px, 3vw, 24px) 24px !important;
}
.gradio-container .main, .gradio-container .contain {
  width: 100% !important;
  max-width: 100% !important;
  min-width: 0 !important;
  padding: 0 !important;
}
.gradio-container .block, .gradio-container .form,
.gradio-container .gr-group, .gradio-container .styler {
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
}

/* ---------- Title: two overlapping circles, a person and their twin ---------- */
.gradio-container h1 {
  display: flex !important;
  align-items: center;
  gap: 14px;
  color: var(--twin-text) !important;
  font-size: clamp(27px, 4vw, 32px) !important;
  font-weight: 600 !important;
  line-height: 1.15 !important;
  letter-spacing: -0.03em !important;
  margin: 0 !important;
  text-align: left !important;
}
.gradio-container h1::before {
  content: "";
  flex: none;
  width: 42px;
  height: 26px;
  background:
    radial-gradient(circle at 13px 13px, var(--twin-mint-deep) 12.5px, transparent 13px),
    radial-gradient(circle at 29px 13px, var(--twin-mint) 12.5px, transparent 13px);
}
.gradio-container h1 + p, .gradio-container .hide-container .prose > .md > p {
  color: var(--twin-muted) !important;
  font-size: 15px !important;
  line-height: 1.5 !important;
  margin: 0 !important;
}

/* ---------- Chat card ---------- */
.gradio-container .block:has(> .wrapper > .bubble-wrap) {
  height: max(300px, calc(100dvh - 160px - clamp(48px, 8vw, 80px))) !important;
  background: var(--twin-surface) !important;
  border: 1px solid var(--twin-border) !important;
  border-radius: 24px !important;
  box-shadow: var(--twin-shadow) !important;
  overflow: hidden !important;
}
.bubble-wrap { background: transparent !important; }
.message-wrap { padding: 28px 28px 20px !important; }

/* ---------- Example questions ---------- */
.placeholder-content {
  height: 100% !important;
  justify-content: center !important;
  padding: 28px !important;
}
.placeholder-content .examples {
  display: grid !important;
  grid-template-columns: 1fr 1fr !important;
  gap: 12px !important;
  width: 100% !important;
  max-width: 640px !important;
  margin: auto !important;
  padding: 0 !important;
}
.placeholder-content .example {
  background: var(--twin-bg) !important;
  border: 1px solid var(--twin-border) !important;
  border-radius: 16px !important;
  padding: 14px 20px !important;
  display: flex !important;
  flex-direction: column !important;
  justify-content: center !important;
  min-height: 76px;
  text-align: left !important;
  cursor: pointer;
  box-shadow: none !important;
  transition: background 0.18s ease, border-color 0.18s ease;
}
.placeholder-content .example:hover {
  background: var(--twin-mint-soft) !important;
  border-color: var(--twin-mint) !important;
  transform: none !important;
}
.placeholder-content .example-content, .placeholder-content .example-text-content {
  flex: none !important;
  width: 100% !important;
  height: auto !important;
  margin: 0 !important;
}
.placeholder-content .example-text {
  color: var(--twin-text) !important;
  font-family: var(--twin-font) !important;
  font-size: 14.5px !important;
  font-weight: 450 !important;
  line-height: 1.45 !important;
}

/* ---------- Messages: visitor in a mint bubble, twin as plain text ---------- */
.message-row, .message-row .message, .message-row .role {
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
}
.message-row .message { padding: 0 !important; }
.message-row.user-row .user.message {
  background: var(--twin-mint-soft) !important;
  border-radius: 20px 20px 6px 20px !important;
  padding: 11px 18px !important;
}
.message-row .prose,
.message-row .prose p, .message-row .prose li,
.message-row .prose td, .message-row .prose th,
.message-row .prose h1, .message-row .prose h2,
.message-row .prose h3, .message-row .prose h4 {
  color: var(--twin-text) !important;
  font-family: var(--twin-font) !important;
  font-size: 15px !important;
  line-height: 1.65 !important;
  opacity: 1 !important;
}
.message-row .prose p { margin: 0 0 12px !important; }
.message-row .prose ul, .message-row .prose ol { margin: 0 0 12px !important; padding-left: 20px !important; }
.message-row .prose ul { list-style: disc !important; }
.message-row .prose li { margin: 4px 0 !important; padding-left: 4px !important; }
.message-row .prose li::marker { color: var(--twin-mint-deep); }
.message-row .prose > :last-child { margin-bottom: 0 !important; }
.message-row .prose h1, .message-row .prose h2,
.message-row .prose h3, .message-row .prose h4 {
  font-size: 16px !important;
  font-weight: 600 !important;
  letter-spacing: -0.01em !important;
  margin: 18px 0 6px !important;
}
.gradio-container .message-row h1::before { content: none; }
.message-row .prose strong { font-weight: 600 !important; color: inherit !important; }
.message-row .prose a {
  color: var(--twin-mint-deep) !important;
  text-decoration: underline !important;
  text-decoration-color: var(--twin-mint) !important;
  text-decoration-thickness: 2px !important;
  text-underline-offset: 3px;
}
.message-row .prose a:hover { text-decoration-color: var(--twin-mint-deep) !important; }

/* ---------- Code and tables inside answers ---------- */
.message-row .prose code {
  background: var(--twin-sunken) !important;
  border: 0 !important;
  border-radius: 6px !important;
  color: var(--twin-text) !important;
  font-family: var(--twin-mono) !important;
  font-size: 13px !important;
  padding: 2px 6px !important;
}
.message-row .prose pre {
  background: var(--twin-sunken) !important;
  border: 0 !important;
  border-radius: 14px !important;
  margin: 0 0 14px !important;
  padding: 16px 18px !important;
}
.message-row .prose pre code { background: transparent !important; padding: 0 !important; }
.message-row .prose table {
  border: 0 !important;
  border-collapse: collapse !important;
  margin: 0 0 14px !important;
}
.message-row .prose tr { background: transparent !important; border: 0 !important; }
.message-row .prose th, .message-row .prose td {
  background: transparent !important;
  border: 0 !important;
  border-bottom: 1px solid var(--twin-border) !important;
  padding: 8px 28px 8px 0 !important;
  text-align: left !important;
}
.message-row .prose th { color: var(--twin-muted) !important; font-size: 13px !important; font-weight: 500 !important; }

.message-row .prose .token { background: transparent !important; color: var(--twin-text) !important; }
.message-row .prose .token.keyword, .message-row .prose .token.builtin,
.message-row .prose .token.boolean, .message-row .prose .token.tag { color: var(--twin-mint-deep) !important; font-weight: 600; }
.message-row .prose .token.string, .message-row .prose .token.number { color: #2b7f64 !important; }
.message-row .prose .token.comment, .message-row .prose .token.punctuation { color: var(--twin-muted) !important; }
.message-row .prose .copy_code_button { color: var(--twin-muted) !important; margin: 8px !important; }

/* ---------- Waiting for an answer ---------- */
.message.pending { background: transparent !important; border: 0 !important; box-shadow: none !important; padding: 8px 0 !important; }
.gradio-container .progress-text {
  color: var(--twin-muted) !important;
  font-family: var(--twin-font) !important;
  font-size: 12px !important;
  font-variant-numeric: tabular-nums;
  padding: 0 20px 14px !important;
}
.message.pending .dot { background: var(--twin-mint-deep) !important; }

/* ---------- Copy, retry, undo, clear ---------- */
.icon-button-wrapper {
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
}
.icon-button-wrapper.top-panel {
  background: var(--twin-surface) !important;
  border-radius: 12px !important;
  top: 10px !important;
  right: 12px !important;
}
.icon-button-wrapper .icon-button {
  background: transparent !important;
  border: 0 !important;
  border-radius: 8px !important;
  color: var(--twin-muted) !important;
  transition: background 0.18s ease, color 0.18s ease;
}
.icon-button-wrapper .icon-button::after { display: none !important; }
.icon-button-wrapper .icon-button:hover {
  background: var(--twin-mint-soft) !important;
  color: var(--twin-mint-deep) !important;
}

/* ---------- Message field ---------- */
.gradio-container .gr-group, .gradio-container .styler { overflow: visible !important; }
.gradio-container .block:has(.input-container) { padding: 0 !important; overflow: visible !important; }
.gradio-container .form { overflow: visible !important; }
.input-container {
  align-items: flex-end !important;
  background: var(--twin-surface) !important;
  border: 1px solid var(--twin-border) !important;
  border-radius: 28px !important;
  box-shadow: var(--twin-shadow) !important;
  padding: 7px !important;
  transition: border-color 0.18s ease, box-shadow 0.18s ease;
}
.input-container:focus-within {
  border-color: var(--twin-mint-hover) !important;
  box-shadow: 0 0 0 4px var(--twin-mint-soft), var(--twin-shadow) !important;
}
.input-container textarea {
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
  outline: none !important;
  color: var(--twin-text) !important;
  font-family: var(--twin-font) !important;
  font-size: 16px !important;
  line-height: 24px !important;
  min-height: 40px !important;
  padding: 8px 12px 8px 16px !important;
}
.input-container textarea::placeholder { color: var(--twin-muted) !important; opacity: 1; }

/* ---------- Send and stop ---------- */
.input-container .submit-button, .input-container .stop-button {
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
  flex: none !important;
  width: 40px !important;
  height: 40px !important;
  min-width: 0 !important;
  margin: 0 !important;
  padding: 0 !important;
  background: var(--twin-mint) !important;
  border: 0 !important;
  border-radius: 50% !important;
  box-shadow: none !important;
  color: var(--twin-text) !important;
  cursor: pointer;
  transition: background 0.18s ease;
}
.input-container .submit-button:hover, .input-container .stop-button:hover { background: var(--twin-mint-hover) !important; }
.input-container .submit-button svg, .input-container .stop-button svg { width: 18px !important; height: 18px !important; margin: 0 !important; }

/* ---------- Error message ---------- */
.toast-body { border-radius: 16px !important; }

/* ---------- Keyboard focus ---------- */
.gradio-container button:focus-visible, .gradio-container a:focus-visible {
  outline: 2px solid var(--twin-mint-deep) !important;
  outline-offset: 2px !important;
}

/* ---------- Scrollbar and selection ---------- */
* { scrollbar-width: thin; scrollbar-color: var(--twin-border) transparent; }
::selection { background: var(--twin-mint); color: var(--twin-text); }

/* ---------- Mobile ---------- */
@media (max-width: 640px) {
  .message-wrap { padding: 48px 8px 14px !important; }
  .placeholder-content { padding: 16px !important; }
  .placeholder-content .examples { grid-template-columns: 1fr !important; gap: 10px !important; }
  .placeholder-content .example { min-height: 0; padding: 15px 18px !important; }
}

@media (prefers-reduced-motion: reduce) {
  * { transition: none !important; }
}
"""

JS = """
() => {
  document.title = 'Digital Twin';

  const focusInput = () => {
    const areas = document.querySelectorAll('textarea');
    if (areas.length) areas[areas.length - 1].focus();
  };
  setTimeout(focusInput, 300);

  // Re-focus the message field whenever Gradio re-enables it
  // (i.e. after the assistant finishes responding).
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

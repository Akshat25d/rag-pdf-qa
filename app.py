import html
import gradio as gr
from rag import answer_question

CSS = """
.gradio-container { max-width: 880px !important; margin: auto !important; }
.hero { text-align: center; padding: 24px 0 8px; }
.hero h1 { font-size: 2.2rem; margin: 0;
           background: linear-gradient(90deg, #6366f1, #38bdf8);
           -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
.hero p { opacity: .75; margin: 6px 0 0; }
.card { background: #1e293b; color: #e2e8f0; border-radius: 14px;
        padding: 14px 18px; margin: 10px 0; line-height: 1.55; }
.card.answer { border-left: 5px solid #6366f1; font-size: 1.05rem; }
.card.source { border-left: 5px solid #38bdf8; font-size: .9rem; }
.card b { color: #a5b4fc; }
.tag { display: inline-block; background: #334155; border-radius: 20px;
       padding: 2px 10px; font-size: .75rem; margin-right: 8px; }
"""

HERO = """<div class="hero"><h1>📄 PDF Q&amp;A Bot</h1>
<p>Ask the Nimbus Labs handbook. Every answer shows the text it came from.</p></div>"""


def render(result):
    answer = html.escape(result["answer"])          # never insert model text unescaped
    out = f'<div class="card answer"><b>Answer</b><br>{answer}</div>'
    if "don't know" in result["answer"].lower():
        return out          # TODO: return a short note about sources instead, in your own words
    for s in result["sources"]:
        text = html.escape(s["text"])
        out += f'<div class="card source"><span class="tag">Page {s["page"]}</span>{text}…</div>'
    return out


def ask(question):
    if not question.strip():
        return "<p>Please type a question.</p>"
    return render(answer_question(question))


with gr.Blocks() as demo:
    gr.HTML(HERO)
    question = gr.Textbox(label="Your question", placeholder="e.g. What is the hotel limit in the USA?")
    button = gr.Button("Ask", variant="primary")
    output = gr.HTML()
    gr.Examples(["What are the core working hours?",
                 "How much leave does the non-primary parent get after a baby?",
                 "What is the hotel limit per night in the USA?"], inputs=question)
    button.click(ask, question, output)
    question.submit(ask, question, output)

if __name__ == "__main__":
    demo.launch(theme=gr.themes.Soft(primary_hue="indigo"), css=CSS)
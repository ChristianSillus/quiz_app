import gradio as gr
from .db import init_db
from .logic import get_random_question, add_question_to_db

init_db()

# === Spiellogik ===
def load_question():
    data = get_random_question()
    if not data:
        return "Keine Fragen vorhanden.", gr.update(choices=[]), "", [], ""
    text, answers, correct_idx = data
    return text, gr.update(choices=answers, value=None), correct_idx, answers, ""

def check_answer(selected, correct_idx, answers):
    """Vergleicht die gewählte Antwort mit der korrekten."""
    if not answers or selected is None:
        return "Bitte eine Antwort auswählen."
    try:
        if selected == answers[int(correct_idx)]:
            return "✅ Richtig!"
        else:
            return f"❌ Falsch. Richtige Antwort: {answers[int(correct_idx)]}"
    except Exception as e:
        return f"Fehler: {e}"

# === Admin: Frage hinzufügen ===
def add_question_ui(question_text, ans1, ans2, ans3, ans4, correct):
    if not question_text or not all([ans1, ans2, ans3, ans4]) or not correct:
        return "Bitte alle Felder ausfüllen."
    correct_index = int(correct) - 1
    answers = [
        (ans1, correct_index == 0),
        (ans2, correct_index == 1),
        (ans3, correct_index == 2),
        (ans4, correct_index == 3)
    ]
    add_question_to_db(question_text, answers)
    return "✅ Frage erfolgreich hinzugefügt."

# === Gradio Oberfläche ===
with gr.Blocks() as demo:
    gr.Markdown("# 🧠 Quiz-App")
    gr.Markdown("Beantworte Fragen oder füge neue hinzu.")

    with gr.Tab("🎮 Quiz spielen"):
        q_text = gr.Textbox(label="Frage", interactive=False)
        q_answers = gr.Radio(label="Antwortmöglichkeiten", choices=[])
        correct_idx = gr.State()
        current_answers = gr.State([])
        feedback = gr.Textbox(label="Ergebnis", interactive=False)

        load_btn = gr.Button("Neue Frage laden")
        submit_btn = gr.Button("Antwort prüfen")

        load_btn.click(
            fn=load_question,
            outputs=[q_text, q_answers, correct_idx, current_answers, feedback]
        )

        submit_btn.click(
            fn=check_answer,
            inputs=[q_answers, correct_idx, current_answers],
            outputs=[feedback]
        )

    with gr.Tab("📝 Neue Frage hinzufügen"):
        new_q = gr.Textbox(label="Fragetext")
        ans1 = gr.Textbox(label="Antwort 1")
        ans2 = gr.Textbox(label="Antwort 2")
        ans3 = gr.Textbox(label="Antwort 3")
        ans4 = gr.Textbox(label="Antwort 4")
        correct = gr.Radio(
            label="Welche Antwort ist richtig?", choices=["1", "2", "3", "4"]
        )
        submit_new = gr.Button("Frage speichern")
        result = gr.Textbox(label="Status", interactive=False)

        submit_new.click(
            fn=add_question_ui,
            inputs=[new_q, ans1, ans2, ans3, ans4, correct],
            outputs=[result]
        )

if __name__ == "__main__":
    demo.launch()

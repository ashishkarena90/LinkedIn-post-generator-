import gradio as gr
from itrative_tools import app_1


def generate_post(topic):

    if not topic.strip():
        return "Please enter a topic.", "", ""

    initial_state = {
        "topic": topic,
        "messages": [],
        "draft": "",
        "review_feedback": "",
        "is_approved": False,
        "attempt": 0,
    }

    final_state = app_1.invoke(initial_state)

    status = "✅ Approved" if final_state["is_approved"] else "❌ Rejected"

    return (
        final_state["draft"],
        final_state["review_feedback"],
        f"{status}\nAttempts: {final_state['attempt']}"
    )


with gr.Blocks(title="LinkedIn AI Post Generator") as demo:

    gr.Markdown(
        """
        # ✍️ LinkedIn AI Post Generator

        ### Iterative Multi-Agent Workflow

        Writer Agent ➜ Search Tool ➜ Reviewer Agent ➜ Rewrite Loop
        """
    )

    topic = gr.Textbox(
        label="Topic",
        placeholder="Example: Agentic AI in Healthcare"
    )

    generate_btn = gr.Button("Generate", variant="primary")

    draft = gr.Textbox(
        label="Generated LinkedIn Post",
        lines=15
    )

    feedback = gr.Textbox(
        label="Reviewer Feedback",
        lines=6
    )

    status = gr.Textbox(
        label="Status"
    )

    generate_btn.click(
        fn=generate_post,
        inputs=topic,
        outputs=[draft, feedback, status]
    )

demo.launch()
import gradio as gr
from agents.research_agent import research_pipeline
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Debug print
print("DEBUG: API Key Loaded?", os.getenv("OPENAI_API_KEY") is not None)


def research_agent_ui(topic):
    """Gradio interface handler"""
    try:
        # Call pipeline
        results, file_path = research_pipeline(topic)

        # Handle case where no papers found
        if not results:
            return "**No papers found for this topic. Try another search.**", None

        # Build markdown output
        display_text = ""
        for r in results:
            display_text += (
                f"**{r['title']}**\n"
                f"- Authors: {', '.join(r['authors'])}\n"
                f"- AI Summary: {r['ai_summary']}\n"
                f"- [Read Paper]({r['url']})\n\n"
            )

        return display_text, file_path

    except Exception as e:
        # Show detailed error message in UI
        return f"**Error:** {str(e)}", None


# Gradio UI
with gr.Blocks() as demo:
    gr.Markdown("# 🧠 Personal Research Assistant\nEnter a topic and get summarized research papers!")

    topic_input = gr.Textbox(
        label="Research Topic",
        placeholder="e.g., Quantum Computing in Healthcare"
    )
    output_summary = gr.Markdown()
    output_file = gr.File(label="Download Summary")

    submit_btn = gr.Button("Fetch & Summarize Papers")
    submit_btn.click(research_agent_ui, inputs=topic_input, outputs=[output_summary, output_file])

if __name__ == "__main__":
    demo.launch()

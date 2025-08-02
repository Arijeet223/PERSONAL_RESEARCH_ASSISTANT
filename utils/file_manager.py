import os

def save_summary(topic, summaries):
    try:
        folder = os.path.join(os.getcwd(), "research_notes", topic.replace(' ', '_'))
        os.makedirs(folder, exist_ok=True)
        filepath = os.path.join(folder, "summary.txt")

        with open(filepath, "w", encoding="utf-8") as f:
            for s in summaries:
                f.write(f"Title: {s['title']}\n")
                f.write(f"Authors: {', '.join(s['authors'])}\n")
                f.write(f"Summary: {s['summary']}\n")
                f.write(f"AI Insights: {s['ai_summary']}\n\n")

        return filepath
    except Exception as e:
        return f"Error saving file: {str(e)}"

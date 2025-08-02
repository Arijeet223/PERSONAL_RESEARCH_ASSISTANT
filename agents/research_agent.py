import os
from openai import OpenAI
from utils.fetch_papers import fetch_papers_from_arxiv
from utils.file_manager import save_summary
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Initialize OpenAI client
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OPENAI_API_KEY not found in environment variables. Add it to your .env file.")
client = OpenAI(api_key=api_key)


def summarize_with_ai(paper_summary: str) -> str:
    """Summarize paper using OpenAI LLM"""
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are an AI research assistant."},
                {"role": "user", "content": f"Summarize this research abstract and highlight its key contributions:\n\n{paper_summary}"}
            ]
        )
        # FIX: Use .content instead of ["content"]
        return response.choices[0].message.content
    except Exception as e:
        return f"Error summarizing with AI: {e}"


def research_pipeline(topic: str):
    """Fetch papers, summarize with AI, and save results"""
    # Fetch papers
    papers = fetch_papers_from_arxiv(topic)

    if not papers:
        return [], None

    summarized_papers = []

    for paper in papers:
        ai_summary = summarize_with_ai(paper["summary"])
        paper["ai_summary"] = ai_summary
        summarized_papers.append(paper)

    # Save summaries to file
    file_path = save_summary(topic, summarized_papers)

    return summarized_papers, file_path
    
import arxiv

def fetch_papers_from_arxiv(query, max_results=5):
    client = arxiv.Client()  # New client-based API
    search = arxiv.Search(
        query=query,
        max_results=max_results,
        sort_by=arxiv.SortCriterion.Relevance
    )
    papers = []
    for result in client.results(search):
        papers.append({
            "title": result.title,
            "authors": [str(a) for a in result.authors],
            "summary": result.summary,
            "url": result.entry_id
        })
    return papers

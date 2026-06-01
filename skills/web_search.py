from tavily import TavilyClient
import os
from dotenv import load_dotenv

load_dotenv()

client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

def search(query: str) -> str:
    try:
        # Make location-aware — default to Gurugram/Delhi for local queries
        location_keywords = ["weather", "temperature", "forecast", "raining", "hot", "cold"]
        if any(kw in query.lower() for kw in location_keywords):
            if "delhi" not in query.lower() and "gurugram" not in query.lower() and "gurgaon" not in query.lower():
                query = query + " in Gurugram Delhi India"

        print(f"🔍 Searching: {query}")

        result = client.search(
            query=query,
            search_depth="basic",
            max_results=5,
            include_answer=True  # Tavily generates a direct answer
        )

        # Use Tavily's direct answer if available
        if result.get("answer"):
            return result["answer"]

        # Otherwise combine top results
        snippets = []
        for r in result.get("results", [])[:3]:
            if r.get("content"):
                snippets.append(r["content"][:400])

        return "\n".join(snippets) if snippets else "No results found."

    except Exception as e:
        return f"Search error: {str(e)}"
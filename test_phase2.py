from tools.search import web_search
from tools.fetch import fetch_page
from tools.notes import save_notes, get_notes

def main():
    print("="*20)
    print("Phase-2 Resarch tool test")
    print("="*20)

    print("\n[1] Searching the web...") # Searching the web
    results = web_search(
        "Application of AI Agent", max_result=3
    )
    if not results:
        print("No result such found.")
        return
    for index, result in enumerate(results, start=1): #Displaying search results
        print(f"\nResult {index}")
        print("Title: ",result["title"])
        print("URL: ",result["url"])

    print("\n[2] Fetching the page...")
    first_url = results[0]["url"]
    page = fetch_page(first_url)
    print("Extracted Content")
    print(page["content"[:500]])

    print("\n[3] Saving the Resarch notes...")
    note = save_notes(
        text=page["content"][:1000],
        source=page["url"],
        title=results[0]["title"],
        topic="Agentic AI"
    )
    print("Note saved: ", note["id"])

    print("\n[4] All resarch notes:")
    for item in get_notes():
        print("\nTitle: ",item["title"])
        print("Source: ",item["source"])

if __name__ == "__main__":
    main()
from dotenv import load_dotenv
load_dotenv()

from scraper import scrape_all
from rag import create_vectorstore
from graph import build_graph

def main():

    print("🔄 Scraping website...")
    data = scrape_all()

    print("🧠 Creating vector DB...")
    db = create_vectorstore(data)

    graph = build_graph(db)

    print("\n🤖 Debales AI Assistant Ready (type exit)\n")

    while True:
        q = input("You: ")
        if q.lower() == "exit":
            break

        result = graph.invoke({
            "question": q,
            "context": "",
            "answer": "",
            "route": ""
        })

        print("\nBot:", result["answer"], "\n")


if __name__ == "__main__":
    main()
import feedparser
from config.sources import RSS_SOURCES


def collect_articles():
    articles = []

    for source in RSS_SOURCES:
        print(f"Checking: {source['name']}")

        try:
            feed = feedparser.parse(source["url"])

            if feed.bozo and not feed.entries:
                print(f"Could not read feed: {source['name']}")
                continue

            for entry in feed.entries:
                article = {
                    "title": entry.get("title", "Untitled"),
                    "link": entry.get("link", ""),
                    "summary": entry.get("summary", ""),
                    "source": source["name"],
                    "category": source["category"],
                    "published": entry.get("published", "Unknown"),
                }

                if article["link"]:
                    articles.append(article)

        except Exception as error:
            print(f"Error reading {source['name']}: {error}")

    print(f"\nTotal articles collected: {len(articles)}")

    return articles
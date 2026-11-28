
from collections import defaultdict

from collectors.rss_collector import collect_articles
from agents.tech_trends import rank_articles
from storage.database import (
    initialize_database,
    article_exists,
    save_article,
)
from notification.telegram_bot import send_telegram_message
from config.sources import MAX_ARTICLES


def select_diverse_articles(articles, limit):
    selected = []
    source_counts = defaultdict(int)

    # First pass: maximum 3 articles per source.
    for article in articles:
        source = article["source"]

        if source_counts[source] < 3:
            selected.append(article)
            source_counts[source] += 1

        if len(selected) == limit:
            return selected

    # Second pass: fill remaining slots if needed.
    selected_links = {
        article["link"] for article in selected
    }

    for article in articles:
        if article["link"] not in selected_links:
            selected.append(article)
            selected_links.add(article["link"])

        if len(selected) == limit:
            break

    return selected


def generate_report(articles):
    report = "🚀 PERSONAL CAREER INTELLIGENCE\n"
    report += "=" * 35 + "\n\n"

    if not articles:
        return (
            report
            + "No new relevant articles found in this run."
        )

    for index, article in enumerate(articles, start=1):
        report += f"{index}. {article['title']}\n"
        report += f"Source: {article['source']}\n"
        report += f"Relevance score: {article['score']}\n"
        report += (
            f"Career relevance: "
            f"{article['career_relevance']}\n"
        )
        report += (
            f"Skills: "
            f"{', '.join(article['matched_skills']) or 'General'}\n"
        )
        report += f"Importance: {article['importance']}\n"
        report += f"Learning angle: {article['career_angle']}\n"
        report += f"Published: {article['published']}\n"
        report += f"Link: {article['link']}\n"
        report += "-" * 35 + "\n"

    return report


def main():
    print("\nStarting Career Intelligence Agent...\n")

    initialize_database()

    # 1. Collect articles.
    articles = collect_articles()

    # 2. Score and rank articles.
    ranked_articles = rank_articles(articles)

    # 3. Remove previously processed articles.
    new_articles = [
        article for article in ranked_articles
        if not article_exists(article["link"])
    ]

    # 4. Select up to 10 diverse articles.
    selected_articles = select_diverse_articles(
        new_articles,
        MAX_ARTICLES,
    )

    # 5. Generate and display report.
    report = generate_report(selected_articles)
    print("\n" + report)

    # 6. Send report.
    telegram_sent = send_telegram_message(report)

    # 7. Save only after successful notification.
    if telegram_sent and selected_articles:
        for article in selected_articles:
            save_article(article)

        print("Article history updated successfully.")

    elif not telegram_sent:
        print(
            "Articles were not marked as processed. "
            "They can be retried later."
        )

    print("\nCareer Intelligence Agent completed!")


if __name__ == "__main__":
    main()

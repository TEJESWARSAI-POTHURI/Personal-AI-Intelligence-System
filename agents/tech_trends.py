
from config.sources import (
    SKILL_AREAS,
    CAREER_SIGNALS,
    IMPORTANCE_SIGNALS,
    LOW_IMPACT_SIGNALS,
    MIN_SCORE,
)


def contains_any(text, keywords):
    return [word for word in keywords if word in text]


def score_article(article):
    title = article.get("title", "").lower()
    summary = article.get("summary", "").lower()
    full_text = f"{title} {summary}"

    score = 0
    matched_skills = []
    matched_career_signals = []

    # Score technical skill areas.
    for area, keywords in SKILL_AREAS.items():
        matches = contains_any(full_text, keywords)

        if matches:
            matched_skills.append(area)
            score += 2

            # Give extra weight when the skill appears in the title.
            if contains_any(title, keywords):
                score += 1

    # Give additional weight to career-oriented content.
    matched_career_signals = contains_any(
        full_text, CAREER_SIGNALS
    )
    score += min(len(matched_career_signals), 3) * 2

    # Recognize important product and technology announcements.
    importance_matches = contains_any(
        full_text, IMPORTANCE_SIGNALS
    )
    score += min(len(importance_matches), 2)

    # Reduce the score for minor regional availability updates.
    low_impact_matches = contains_any(
        title, LOW_IMPACT_SIGNALS
    )

    if low_impact_matches:
        score -= 2

    # Assign career relevance.
    if score >= 7:
        career_relevance = "High"
    elif score >= 4:
        career_relevance = "Medium"
    else:
        career_relevance = "Low"

    # Create a practical learning direction.
    if matched_skills:
        career_angle = (
            "Potential learning area: "
            + ", ".join(matched_skills)
        )
    else:
        career_angle = (
            "Explore whether this development "
            "offers a useful engineering skill."
        )

    article["score"] = max(score, 0)
    article["matched_skills"] = matched_skills
    article["career_signals"] = matched_career_signals
    article["career_relevance"] = career_relevance
    article["career_angle"] = career_angle

    if importance_matches:
        article["importance"] = "Major development signal"
    else:
        article["importance"] = "General update"

    return article


def rank_articles(articles):
    scored_articles = [
        score_article(article)
        for article in articles
    ]

    relevant_articles = [
        article for article in scored_articles
        if article["score"] >= MIN_SCORE
    ]

    relevant_articles.sort(
        key=lambda article: (
            article["score"],
            article["career_relevance"] == "High",
        ),
        reverse=True,
    )

    return relevant_articles

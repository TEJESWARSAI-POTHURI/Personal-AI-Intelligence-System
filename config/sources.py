
import os
from dotenv import load_dotenv

load_dotenv()

RSS_SOURCES = [
    {
        "name": "AWS What's New",
        "url": "https://aws.amazon.com/about-aws/whats-new/recent/feed/",
        "category": "Cloud",
    },
    {
        "name": "Snowflake Blog",
        "url": "https://www.snowflake.com/blog/feed/",
        "category": "Data Engineering",
    },
    {
        "name": "GitHub Blog",
        "url": "https://github.blog/feed/",
        "category": "Technology",
    },
    {
        "name": "Hugging Face Blog",
        "url": "https://huggingface.co/blog/feed.xml",
        "category": "AI",
    },
    {
        "name": "Hacker News",
        "url": "https://hnrss.org/frontpage",
        "category": "Technology",
    },
]

# Technical areas that can improve engineering career opportunities.
SKILL_AREAS = {
    "AWS & Cloud": [
        "aws", "amazon web services", "cloud computing",
        "ec2", "lambda", "s3", "glue", "iam",
        "cloudwatch", "eventbridge", "step functions",
    ],
    "Data Engineering": [
        "data engineering", "data pipeline", "etl",
        "elt", "data warehouse", "data lake",
        "apache spark", "airflow", "kafka",
    ],
    "Snowflake & Databricks": [
        "snowflake", "databricks", "delta lake",
        "unity catalog", "snowpark",
    ],
    "AI & Machine Learning": [
        "artificial intelligence", "generative ai",
        "agentic ai", "ai agents", "machine learning",
        "large language model", "llm", "rag",
        "vector database", "hugging face",
    ],
    "Software Engineering": [
        "python", "api", "microservices", "github",
        "devops", "ci/cd", "kubernetes", "docker",
        "automation",
    ],
}

CAREER_SIGNALS = [
    "certification", "certified", "career",
    "hiring", "job market", "salary",
    "interview", "in-demand skills",
    "best practices", "hands-on",
    "tutorial", "learning path", "training",
    "developer skills",
]

IMPORTANCE_SIGNALS = [
    "generally available", "general availability",
    "announces", "introduces", "launches",
    "new feature", "now supports", "released",
    "open source",
]

LOW_IMPACT_SIGNALS = [
    "now available in", "available in",
    "regional availability",
]

MAX_ARTICLES = int(os.getenv("MAX_ARTICLES", "10"))
MIN_SCORE = 2

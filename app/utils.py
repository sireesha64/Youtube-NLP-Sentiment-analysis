import re
from urllib.parse import urlparse, parse_qs


def extract_video_id(url: str):
    """
    Extract video ID from different YouTube URL formats
    """

    parsed_url = urlparse(url)

    # Format: https://www.youtube.com/watch?v=VIDEO_ID
    if parsed_url.hostname in ["www.youtube.com", "youtube.com"]:
        query = parse_qs(parsed_url.query)
        return query.get("v", [None])[0]

    # Format: https://youtu.be/VIDEO_ID
    if parsed_url.hostname == "youtu.be":
        return parsed_url.path[1:]

    return None


def clean_comment(text: str):
    """
    Clean comment text:
    - Remove URLs
    - Remove special characters
    - Remove extra spaces
    """

    text = re.sub(r"http\S+", "", text)  # Remove URLs
    text = re.sub(r"[^A-Za-z0-9\s]", "", text)  # Remove special characters
    text = re.sub(r"\s+", " ", text)  # Remove extra spaces

    return text.strip()


def safe_percentage(part, total):
    """
    Avoid division by zero
    """
    if total == 0:
        return 0
    return round((part / total) * 100, 2)

import requests
import os
from dotenv import load_dotenv
from app.utils import extract_video_id

load_dotenv()

API_KEY = os.getenv("YOUTUBE_API_KEY")


def fetch_comments(video_url, limit=500):
    video_id = extract_video_id(video_url)

    if not video_id:
        return []

    url = "https://www.googleapis.com/youtube/v3/commentThreads"
    comments = []
    next_page_token = None

    while len(comments) < limit:
        params = {
            "part": "snippet",
            "videoId": video_id,
            "key": API_KEY,
            "maxResults": min(100, limit - len(comments)),
            "textFormat": "plainText",
            "pageToken": next_page_token
        }

        try:
            response = requests.get(url, params=params)
            data = response.json()

            if "items" not in data:
                break

            for item in data.get("items", []):
                comment = item["snippet"]["topLevelComment"]["snippet"]["textDisplay"]
                comments.append(comment)

            next_page_token = data.get("nextPageToken")
            if not next_page_token:
                break
        except Exception as e:
            print(f"Error fetching comments: {e}")
            break

    return comments[:limit]


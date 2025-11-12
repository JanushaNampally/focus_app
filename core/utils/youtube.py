# core/utils/youtube.py
import os
import requests

YOUTUBE_API_KEY = os.getenv('YOUTUBE_API_KEY')

SEARCH_URL = "https://www.googleapis.com/youtube/v3/search"

def search_educational_videos(query, max_results=8):
    # query: e.g., "calculus lectures for beginners", or from user course
    params = {
        'part': 'snippet',
        'q': query + " tutorial lecture course",
        'type': 'video',
        'maxResults': max_results,
        'key': YOUTUBE_API_KEY,
        'videoEmbeddable': 'true',
        'videoCategoryId': ''  # optional
    }
    r = requests.get(SEARCH_URL, params=params, timeout=8)
    r.raise_for_status()
    data = r.json()
    videos = []
    for item in data.get('items', []):
        snip = item['snippet']
        videos.append({
            'video_id': item['id']['videoId'],
            'title': snip['title'],
            'description': snip['description'][:200],
            'thumbnail': snip['thumbnails']['high']['url'],
            'channel_title': snip['channelTitle'],
        })
    return videos

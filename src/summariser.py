# src/transcript.py
# PURPOSE: Given a YouTube URL, return the full transcript as a single clean string.

from youtube_transcript_api import YouTubeTranscriptApi, NoTranscriptFound
import re

def extract_video_id(url: str) -> str:
    """
    Pulls the video ID out of any YouTube URL format.
    e.g. https://youtu.be/dQw4w9WgXcQ  →  dQw4w9WgXcQ
         https://www.youtube.com/watch?v=dQw4w9WgXcQ  →  dQw4w9WgXcQ
    """
    patterns = [
        r"youtu\.be/([^?&]+)",
        r"youtube\.com/watch\?v=([^&]+)",
        r"youtube\.com/embed/([^?]+)",
    ]
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    raise ValueError("Could not extract video ID from URL.")


def get_transcript(url: str) -> str:
    """
    Main function. Takes a URL, returns full transcript as string.
    Raises descriptive errors if transcript is unavailable.
    """
    video_id = extract_video_id(url)

    try:
        transcript_list = YouTubeTranscriptApi.get_transcript(video_id)
        # Each item looks like: {'text': 'hello world', 'start': 0.0, 'duration': 1.5}
        full_text = " ".join([item['text'] for item in transcript_list])
        return full_text

    except NoTranscriptFound:
        raise ValueError("This video has no available transcript. Try a video with captions enabled.")
    except Exception as e:
        raise ValueError(f"Failed to fetch transcript: {str(e)}")
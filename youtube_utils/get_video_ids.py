from ytscrape import YouTube
from typing import Optional
from tqdm import tqdm
from sqlite3 import Connection
import os
import sys

# Add the parent directory to the sys.path
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.abspath(os.path.join(current_dir, os.pardir))
sys.path.append(parent_dir)

from database.database_utils import insert_initial_row, create_connection, video_exists

def _normalize_channel_target(channel_name: str) -> str:
    """Normalize a bare handle into a format accepted by ytscrape."""
    target = channel_name.strip()
    if (
        not target.startswith("@")
        and not target.startswith(("http://", "https://"))
        and not (target.startswith("UC") and len(target) == 24)
    ):
        target = f"@{target}"
    return target


def get_videos(channel_name: str, connection: Connection, limit: Optional[int] = None) -> None:
    """
    Fetch channel video IDs and titles using ytscrape and store them in SQLite.
    """
    channel_target = _normalize_channel_target(channel_name)
    with YouTube() as yt:
        videos = yt.channel_videos(channel_target, max_results=limit)
        for video in tqdm(videos, total=limit, desc=f"Fetching videos for channel '{channel_name}'"):
            video_id = video.video_id  # https://www.youtube.com/watch?v=<video_id>
            if video_exists(connection, video_id):
                continue
            video_title = video.title
            # Insert the video_id into the database
            insert_initial_row(connection, channel_name, video_id, video_title)

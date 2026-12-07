import os
import re
from pathlib import Path
from dotenv import load_dotenv
from artists import artist_stats
from genres import genre_stats
from albums import album_stats


load_dotenv()

OUT_DIR = Path(__file__).resolve().parent.parent / "out"


def playlists_by_year():
    pattern = re.compile(r"^PLAYLIST_ID_(\d{4})$")
    playlists = {}

    for name, value in os.environ.items():
        match = pattern.match(name)
        if match and value:
            playlists[int(match.group(1))] = value

    return dict(sorted(playlists.items()))


def generate_stats(sp, years):
    playlists = playlists_by_year()
    selected_years = years or list(playlists)
    missing = [year for year in selected_years if year not in playlists]
    if missing or not selected_years:
        raise SystemExit(f"Mangler PLAYLIST_ID_<år> i .env for: {missing or 'ingen år funnet'}")

    for year in selected_years:
        print(f"=== {year} ===")
        songs = sp.playlist(playlists[year])
        out_dir = OUT_DIR / str(year)

        artist_stats(songs, out_dir)
        genre_stats(sp, songs, out_dir)
        album_stats(songs, out_dir)

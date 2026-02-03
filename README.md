# YouTube-Playlist-Transcript-Downloader
Downloads YouTube playlist transcripts and converts them into clean, timestamp-free text files

# Features
Downloads subtitles from an entire YouTube playlist
Supports both manual and auto-generated captions
Removes:
Timestamps
Cue numbers
HTML tags
Outputs:
One clean .txt file per video
One combined transcript file for the full playlist
Works on Windows, macOS, and Linux

# Requirements
Python 3.8+
yt-dlp
ffmpeg (installed and available on PATH)

# Installation
1. Install Python dependencies
``` bash
pip install yt-dlp

```
2. Install ffmpeg
Windows
Download from: https://ffmpeg.org/download.html
Make sure ffmpeg.exe is added to your PATH.
macOS
``` bash
brew install ffmpeg
```
Linux
```bash
sudo apt install ffmpeg
```

# Usage
1. Clone the repository
git clone https://github.com/frankcasas/YouTube-Playlist-Transcript-Downloader.git
cd YouTube-Playlist-Transcript-Downloader

2. Run the script
python playlist_transcript_downloader.py "https://www.youtube.com/playlist?list=PLAYLIST_ID"


# Output
For each video in the playlist:
``` text
01 - Video Title.txt
02 - Video Title.txt
etc.
```
And one combined file:
ALL_TRANSCRIPTS_COMBINED.txt

This file contains all cleaned transcripts merged together, with headers separating each video.

# Configuration
Inside playlist_transcripts_clean.py:  
MERGE_ALL = True  

Set to:  
True → create ALL_TRANSCRIPTS_COMBINED.txt  
False → only generate per-video .txt files  

# Notes & Limitations
Some videos may not allow subtitle downloads  
Auto-generated captions may contain inaccuracies  
Private, members-only, or region-restricted videos will not work  
YouTube may rate-limit very large playlists  

# Example Use Cases
Building datasets for NLP / LLM training  
Creating searchable lecture notes  
Archiving educational content  
Research and content analysis  

# License
MIT License — feel free to use, modify, and distribute.  

# Credits
yt-dlp  
ffmpeg  

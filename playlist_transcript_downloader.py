#!/usr/bin/env python3

import subprocess
import glob
import re
import os
import sys

PLAYLIST_URL = sys.argv[1] if len(sys.argv) > 1 else None
MERGE_ALL = True   # set False if you want separate files only

if not PLAYLIST_URL:
    print("Usage: python playlist_transcript_downloader.py PLAYLIST_URL")
    sys.exit(1)

print("Downloading subtitles with yt-dlp...")

ydl_cmd = [
    "yt-dlp",
    "--skip-download",
    "--write-auto-sub",
    "--write-sub",
    "--sub-lang", "en",
    "--sub-format", "srt",
    "-o", "%(playlist_index)s - %(title)s.%(ext)s",
    PLAYLIST_URL
]

subprocess.run(ydl_cmd, check=False)

def clean_srt_to_text(srt_path):
    with open(srt_path, "r", encoding="utf-8", errors="ignore") as f:
        lines = f.readlines()

    cleaned = []
    for line in lines:
        line = line.strip()

        # skip empty
        if not line:
            continue

        # skip index
        if line.isdigit():
            continue

        # skip timestamps
        if re.match(r"\d\d:\d\d:\d\d", line):
            continue

        # remove html tags
        line = re.sub(r"<[^>]+>", "", line)

        cleaned.append(line)

    # join into paragraph
    text = " ".join(cleaned)

    # basic whitespace cleanup
    text = re.sub(r"\s+", " ", text)

    return text.strip()

print("Cleaning SRT files...")

all_text = []

for srt_file in glob.glob("*.srt"):
    print(f"Processing {srt_file}")
    clean_text = clean_srt_to_text(srt_file)

    txt_file = srt_file.replace(".srt", ".txt")
    with open(txt_file, "w", encoding="utf-8") as f:
        f.write(clean_text)

    if MERGE_ALL:
        header = f"\n\n===== {os.path.basename(txt_file)} =====\n\n"
        all_text.append(header + clean_text)

if MERGE_ALL and all_text:
    with open("ALL_TRANSCRIPTS_COMBINED.txt", "w", encoding="utf-8") as f:
        f.write("".join(all_text))

print("Done!")
print("Created clean .txt files and ALL_TRANSCRIPTS_COMBINED.txt")

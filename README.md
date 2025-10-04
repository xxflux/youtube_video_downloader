# YouTube Video Downloader

A simple Python script to download YouTube videos using yt-dlp.

## Features

- Download videos in best available quality
- Save video metadata as JSON
- Download subtitles (both manual and auto-generated)
- Customizable output directory
- Command-line interface

## Installation

1. Create and activate a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate
```

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Easy way (using the runner script):
```bash
# Download the default video
./run_downloader.sh

# Download a specific video
./run_downloader.sh "https://www.youtube.com/watch?v=VIDEO_ID"

# Download to a specific directory
./run_downloader.sh "https://www.youtube.com/watch?v=VIDEO_ID" "/path/to/download/folder"
```

### Manual way (activate virtual environment first):
```bash
source venv/bin/activate

# Download the default video (https://www.youtube.com/watch?v=LACE-309Tiw):
python youtube_downloader.py

# Download a specific video:
python youtube_downloader.py "https://www.youtube.com/watch?v=VIDEO_ID"

# Download to a specific directory:
python youtube_downloader.py "https://www.youtube.com/watch?v=VIDEO_ID" "/path/to/download/folder"
```

## Output

The script will create a `downloads` folder (or your specified folder) and save:
- The video file
- Video metadata (JSON file)
- Subtitles (if available)

## Requirements

- Python 3.6+
- yt-dlp library

## Notes

- The script will automatically create the output directory if it doesn't exist
- Video files are named using the video title
- If yt-dlp is not installed, the script will display installation instructions
- Some videos may be geo-blocked and unavailable in certain countries
- The script includes error handling for common download issues

## Troubleshooting

### Geo-blocked Videos
If you encounter a "video not available in your country" error, the video is geo-restricted. You can:
1. Try a different video that's available in your region
2. Use a VPN service (if legally permitted in your jurisdiction)
3. Use the `--proxy` option with yt-dlp if you have access to a proxy server

### Virtual Environment Issues
If you're having trouble with the virtual environment:
```bash
# Remove the existing virtual environment
rm -rf venv

# Create a new one
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

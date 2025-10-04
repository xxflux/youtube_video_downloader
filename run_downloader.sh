#!/bin/bash

# YouTube Video Downloader Runner Script
# This script activates the virtual environment and runs the downloader

echo "🎬 YouTube Video Downloader"
echo "Activating virtual environment..."

# Navigate to script directory
cd "$(dirname "$0")"

# Activate virtual environment
source venv/bin/activate

# Run the downloader with all provided arguments
python youtube_downloader.py "$@"


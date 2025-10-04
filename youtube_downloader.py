#!/usr/bin/env python3
"""
YouTube Video Downloader Script
Downloads videos from YouTube using yt-dlp library.
"""

import os
import sys
from pathlib import Path

try:
    import yt_dlp
except ImportError:
    print("Error: yt-dlp is not installed. Please install it using:")
    print("pip install yt-dlp")
    sys.exit(1)


def download_video(url, output_path="./downloads", quality="best"):
    """
    Download a YouTube video.
    
    Args:
        url (str): YouTube video URL
        output_path (str): Directory to save the downloaded video
        quality (str): Video quality preference ('best', 'worst', or specific format)
    """
    
    # Create output directory if it doesn't exist
    Path(output_path).mkdir(parents=True, exist_ok=True)
    
    # Configure yt-dlp options
    ydl_opts = {
        'format': quality,  # Download best quality available
        'outtmpl': os.path.join(output_path, '%(title)s.%(ext)s'),  # Output filename template
        'writeinfojson': True,  # Save video info as JSON
        'writesubtitles': True,  # Download subtitles if available
        'writeautomaticsub': True,  # Download auto-generated subtitles
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"Downloading video from: {url}")
            
            # Get video info first
            info = ydl.extract_info(url, download=False)
            title = info.get('title', 'Unknown')
            duration = info.get('duration', 0)
            uploader = info.get('uploader', 'Unknown')
            
            print(f"Title: {title}")
            print(f"Uploader: {uploader}")
            print(f"Duration: {duration // 60}:{duration % 60:02d}")
            print(f"Downloading to: {output_path}")
            print("-" * 50)
            
            # Download the video
            ydl.download([url])
            print(f"\n✅ Successfully downloaded: {title}")
            
    except yt_dlp.DownloadError as e:
        print(f"❌ Download error: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False
    
    return True


def main():
    """Main function to run the downloader."""
    
    # Default video URL (the one you specified)
    default_url = "https://www.youtube.com/watch?v=LACE-309Tiw"
    
    print("🎬 YouTube Video Downloader")
    print("=" * 40)
    
    # Get URL from command line argument or use default
    if len(sys.argv) > 1:
        video_url = sys.argv[1]
    else:
        video_url = default_url
        print(f"Using default URL: {video_url}")
    
    # Get output directory from command line argument or use default
    output_dir = sys.argv[2] if len(sys.argv) > 2 else "./downloads"
    
    # Download the video
    success = download_video(video_url, output_dir)
    
    if success:
        print(f"\n🎉 Video downloaded successfully to: {os.path.abspath(output_dir)}")
    else:
        print("\n💥 Download failed!")
        sys.exit(1)


if __name__ == "__main__":
    main()


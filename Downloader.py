import sys
import subprocess

def has_ytdlp():
    try:
        subprocess.run(['yt-dlp', '--version'], capture_output=True, check=True)
        return True
    except:
        return False

def download(url, format_code):
    """Download with selected format"""
    try:
        print(f"Downloading...")
        subprocess.run(['yt-dlp', '-f', format_code, url], check=True)
        print("\n Done!")
    except Exception as e:
        print(f" Error: {e}")

def main():
    if not has_ytdlp():
        print("Install yt-dlp: pip install yt-dlp")
        return
    
    print(" YOUTUBE DOWNLOADER")
    print("=" * 30)
    
    url = input("URL: ").strip()
    if not url:
        return
    
    print("\n1. MUSIC (Audio only)")
    print("   a) 48k M4A")
    print("   b) 48k MP3")
    print("   c) 128k M4A") 
    print("   d) 128k MP3")
    
    print("\n2. VIDEO")
    print("   144p, 240p, 360p, 480p, 720p, 1080p, 1440p, 2160p")
    
    choice = input("\nChoice (e.g., '1a' for 48k M4A, '2-1080' for 1080p): ").strip()
    
    # Format mapping
    formats = {
        '1a': '140',   # 48k M4A
        '1b': '139',   # 48k MP3  
        '1c': '140',   # 128k M4A (same as 1a but higher quality)
        '1d': '251',   # 128k MP3 (opus)
        '2-144': '160',
        '2-240': '133', 
        '2-360': '134',
        '2-480': '135',
        '2-720': '136',
        '2-1080': '137',
        '2-1440': '400',
        '2-2160': '401'
    }
    
    if choice in formats:
        download(url, formats[choice])
    else:
        print("Invalid choice")

if __name__ == "__main__":
    main()

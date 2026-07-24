#!/usr/bin/env python3
"""
Script untuk download video dari Pexels
"""

import os
import sys
import urllib.request
import ssl
from bs4 import BeautifulSoup

# Bypass SSL verification untuk beberapa kasus
ssl._create_default_https_context = ssl._create_unverified_context

def get_user_agent():
    return 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'

def download_video_from_pexels(search_url, output_filename, max_videos=5):
    """
    Download video dari halaman search Pexels
    
    Args:
        search_url: URL halaman search Pexels
        output_filename: Nama file output
        max_videos: Jumlah maksimal video yang dicoba
    """
    print(f"🔍 Mencari video dari: {search_url}")
    
    headers = {'User-Agent': get_user_agent()}
    
    try:
        # Buat request
        req = urllib.request.Request(search_url, headers=headers)
        
        # Buka URL
        context = ssl.create_default_context()
        context.check_hostname = False
        context.verify_mode = ssl.CERT_NONE
        
        response = urllib.request.urlopen(req, context=context, timeout=30)
        html = response.read().decode('utf-8')
        
        # Parse HTML
        soup = BeautifulSoup(html, 'html.parser')
        
        # Cari semua link video di Pexels
        # Pexels biasanya menggunakan pattern tertentu untuk video links
        video_links = []
        
        # Cari semua tag <a> yang mengandung 'videos' atau '.mp4'
        for link in soup.find_all('a', href=True):
            href = link['href']
            if 'pexels.com/videos/' in href or href.endswith('.mp4'):
                video_links.append(href)
        
        # Juga cari data-video-url atau attribute serupa
        for tag in soup.find_all(True):
            for attr in ['data-video-url', 'data-src', 'src']:
                if attr in tag.attrs:
                    url = tag[attr]
                    if url and ('.mp4' in url or 'videos' in url):
                        video_links.append(url)
        
        if not video_links:
            print("❌ Tidak dapat menemukan link video secara otomatis.")
            print("\n💡 Solusi manual:")
            print(f"1. Buka {search_url}")
            print("2. Pilih video yang sesuai (tanpa wajah jelas)")
            print("3. Klik tombol download")
            print("4. Simpan sebagai", output_filename)
            return False
        
        # Coba download video pertama yang valid
        downloaded = False
        for i, link in enumerate(video_links[:max_videos]):
            if not link.startswith('http'):
                # Construct full URL jika relative
                if link.startswith('/'):
                    link = 'https://www.pexels.com' + link
                else:
                    continue
            
            print(f"\n📥 Mencoba download video {i+1}...")
            
            try:
                # Jika link adalah halaman video, perlu extract link MP4 actual
                if 'pexels.com/videos/' in link and not link.endswith('.mp4'):
                    print(f"   Mengakses halaman video: {link}")
                    video_req = urllib.request.Request(link, headers=headers)
                    video_response = urllib.request.urlopen(video_req, context=context, timeout=30)
                    video_html = video_response.read().decode('utf-8')
                    video_soup = BeautifulSoup(video_html, 'html.parser')
                    
                    # Cari link MP4 actual di halaman video
                    mp4_link = None
                    for tag in video_soup.find_all(['video', 'source']):
                        if 'src' in tag.attrs and '.mp4' in tag['src']:
                            mp4_link = tag['src']
                            break
                    
                    if not mp4_link:
                        # Cari di script atau data attributes
                        for tag in video_soup.find_all(True):
                            for attr in ['data-video-url', 'data-src', 'src']:
                                if attr in tag.attrs and '.mp4' in str(tag[attr]):
                                    mp4_link = tag[attr]
                                    break
                            if mp4_link:
                                break
                    
                    if mp4_link:
                        link = mp4_link
                        print(f"   ✓ Ditemukan link MP4: {link[:80]}...")
                    else:
                        print("   ⚠️ Tidak dapat menemukan link MP4 langsung")
                        continue
                
                # Download file MP4
                if link.endswith('.mp4') or 'video' in link.lower():
                    print(f"   Downloading...")
                    
                    dl_headers = headers.copy()
                    dl_headers['Referer'] = 'https://www.pexels.com/'
                    
                    dl_req = urllib.request.Request(link, headers=dl_headers)
                    dl_response = urllib.request.urlopen(dl_req, context=context, timeout=60)
                    
                    # Dapatkan ukuran file
                    total_size = dl_response.headers.get('Content-Length')
                    if total_size:
                        total_size = int(total_size)
                        print(f"   Ukuran: {total_size / 1024 / 1024:.2f} MB")
                    
                    # Download
                    with open(output_filename, 'wb') as f:
                        downloaded_size = 0
                        block_size = 8192
                        
                        while True:
                            buffer = dl_response.read(block_size)
                            if not buffer:
                                break
                            f.write(buffer)
                            downloaded_size += len(buffer)
                            
                            if total_size:
                                progress = (downloaded_size / total_size) * 100
                                print(f"   Progress: {progress:.1f}%", end='\r')
                    
                    print(f"\n   ✓ Berhasil download: {output_filename}")
                    downloaded = True
                    break
                    
            except Exception as e:
                print(f"   ⚠️ Error: {str(e)[:100]}")
                continue
        
        if not downloaded:
            print("\n❌ Gagal download otomatis.")
            print("\n💡 Download manual:")
            print(f"1. Kunjungi: {search_url}")
            print("2. Pilih video yang sesuai dengan kriteria:")
            print("   - Scene 1: Quran pages turning close up (tangan saja, tidak ada wajah)")
            print("   - Scene 2: Mosque crowd silhouette (siluet jarak jauh, tidak ada wajah jelas)")
            print("   - Scene 3: Sunlight window peaceful reading (objek/pemandangan saja)")
            print("   - Scene 4: Sunrise friday morning hope (pemandangan sunrise)")
            print("3. Download dan simpan dengan nama:")
            print(f"   {output_filename}")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        print("\n💡 Silakan download manual dari Pexels")
        return False


def main():
    print("=" * 60)
    print("📹 PEXELS VIDEO DOWNLOADER")
    print("Untuk Islamic Reminder Video")
    print("=" * 60)
    
    # Daftar video yang perlu didownload
    videos = [
        {
            'url': 'https://www.pexels.com/search/videos/quran%20pages%20turning%20close%20up/',
            'filename': 'clip1.mp4',
            'description': 'Quran pages turning close up (0:00-0:05.5)'
        },
        {
            'url': 'https://www.pexels.com/search/videos/mosque%20friday%20crowd%20silhouette/',
            'filename': 'clip2.mp4',
            'description': 'Mosque Friday crowd silhouette (0:05.5-0:10.5)'
        },
        {
            'url': 'https://www.pexels.com/search/videos/sunlight%20window%20peaceful%20reading/',
            'filename': 'clip3.mp4',
            'description': 'Sunlight window peaceful reading (0:10.5-0:17.5)'
        },
        {
            'url': 'https://www.pexels.com/search/videos/sunrise%20friday%20morning%20hope/',
            'filename': 'clip4.mp4',
            'description': 'Sunrise Friday morning hope (0:17.5-0:22)'
        }
    ]
    
    print("\n📋 Daftar video yang perlu didownload:\n")
    for i, video in enumerate(videos, 1):
        print(f"{i}. {video['description']}")
        print(f"   URL: {video['url']}")
        print(f"   Output: {video['filename']}")
        print()
    
    print("-" * 60)
    print("⚠️  PENTING: Pastikan video yang dipilih TIDAK menampilkan")
    print("    wajah manusia yang jelas/dekat (aturan Islamic-safe)")
    print("-" * 60)
    print()
    
    # Cek apakah sudah ada file yang terdownload
    existing_files = []
    missing_files = []
    
    for video in videos:
        if os.path.exists(video['filename']):
            existing_files.append(video['filename'])
            print(f"✓ {video['filename']} sudah ada")
        else:
            missing_files.append(video)
    
    if existing_files:
        print()
    
    if not missing_files:
        print("\n✅ Semua video sudah tersedia!")
        print("\nJalankan script create_islamic_video.py untuk membuat video final:")
        print("  python create_islamic_video.py")
        return
    
    print(f"\n📥 Akan mendownload {len(missing_files)} video yang belum ada...\n")
    
    # Install dependencies jika perlu
    try:
        from bs4 import BeautifulSoup
    except ImportError:
        print("⚠️  Installing beautifulsoup4...")
        os.system('pip install beautifulsoup4 --quiet')
        from bs4 import BeautifulSoup
    
    # Download setiap video yang belum ada
    for video in missing_files:
        print(f"\n{'='*60}")
        print(f"Processing: {video['description']}")
        print(f"{'='*60}")
        
        success = download_video_from_pexels(
            video['url'],
            video['filename']
        )
        
        if not success:
            print(f"\n⚠️  Download otomatis gagal untuk {video['filename']}")
            print("Silakan download manual dari URL tersebut.")
            choice = input("\nLanjut ke video berikutnya? (y/n): ").strip().lower()
            if choice != 'y':
                print("\nProses dihentikan.")
                return
    
    print("\n" + "=" * 60)
    print("✅ Proses download selesai!")
    print("=" * 60)
    
    # Verifikasi file
    all_present = True
    for video in videos:
        if os.path.exists(video['filename']):
            size = os.path.getsize(video['filename'])
            print(f"✓ {video['filename']} ({size/1024/1024:.2f} MB)")
        else:
            print(f"✗ {video['filename']} - BELUM ADA")
            all_present = False
    
    if all_present:
        print("\n🎉 Semua video siap!")
        print("\nLangkah selanjutnya:")
        print("  python create_islamic_video.py")
    else:
        print("\n⚠️  Beberapa file masih belum ada.")
        print("Download manual file yang hilang, lalu jalankan:")
        print("  python create_islamic_video.py")


if __name__ == "__main__":
    main()

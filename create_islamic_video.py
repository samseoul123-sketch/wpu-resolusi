#!/usr/bin/env python3
"""
Script untuk membuat video Islamic reminder vertical 9:16
Durasi ~22 detik, style dark/moody
Untuk akun @ruang_pengingat
"""

import os
from moviepy.editor import (
    VideoFileClip, 
    CompositeVideoClip, 
    TextClip, 
    ColorClip,
    CompositeAudioClip
)
from moviepy.video.fx.all import resize, crop
from moviepy.video.tools.subtitles import SubtitlesClip
import numpy as np

# Konfigurasi
OUTPUT_SIZE = (1080, 1920)  # Vertical 9:16
FPS = 30
DURASI_TOTAL = 22

# Warna
COLOR_CREAM = "#EBE1CD"
COLOR_GOLD = "#FFC678"
COLOR_BG = "#0a0a0a"  # Dark background

# Font settings
FONT_SIZE = 52  # Ukuran font konsisten untuk semua kartu
MARGIN_BOTTOM = 0.12  # 12% dari tepi bawah

def get_safe_zone_y():
    """Hitung posisi Y untuk safe zone 12% dari bawah"""
    return int(OUTPUT_SIZE[1] * (1 - MARGIN_BOTTOM))

def ken_burns_effect(clip, target_size, zoom_start=1.0, zoom_end=1.15, duration=None):
    """
    Efek Ken Burns: zoom in pelan + pan halus
    """
    if duration is None:
        duration = clip.duration
    
    def effect(get_frame, t):
        frame = get_frame(t)
        h, w = frame.shape[:2]
        
        # Hitung zoom factor berdasarkan waktu
        progress = t / duration if duration > 0 else 0
        zoom = zoom_start + (zoom_end - zoom_start) * progress
        
        # Ukuran baru setelah zoom
        new_w = int(w / zoom)
        new_h = int(h / zoom)
        
        # Pan: gerak perlahan dari kiri ke kanan dan atas ke bawah
        pan_x = int((w - new_w) * 0.3 * progress)
        pan_y = int((h - new_h) * 0.2 * progress)
        
        # Crop area
        x1 = max(0, min(pan_x, w - new_w))
        y1 = max(0, min(pan_y, h - new_h))
        x2 = min(x1 + new_w, w)
        y2 = min(y1 + new_h, h)
        
        # Adjust jika crop keluar batas
        if x2 - x1 < new_w:
            x1 = max(0, x2 - new_w)
        if y2 - y1 < new_h:
            y1 = max(0, y2 - new_h)
        
        cropped = frame[y1:y2, x1:x2]
        
        # Resize ke target size
        from PIL import Image
        img = Image.fromarray(cropped)
        img_resized = img.resize((target_size[0], target_size[1]), Image.LANCZOS)
        return np.array(img_resized)
    
    return clip.fl(effect)

def apply_dark_moody(clip):
    """
    Apply filter dark/moody: turunkan brightness, tambah kontras, tone dingin
    """
    def filter_effect(get_frame, t):
        frame = get_frame(t).astype(float)
        # Turunkan brightness
        frame = frame * 0.75
        # Tambah kontras sedikit
        frame = ((frame - 128) * 1.15) + 128
        # Tone agak dingin (biru)
        frame[:, :, 2] = frame[:, :, 2] * 1.05  # Blue channel
        frame[:, :, 0] = frame[:, :, 0] * 0.95  # Red channel sedikit turun
        frame = np.clip(frame, 0, 255).astype(np.uint8)
        return frame
    
    return clip.fl(filter_effect)

def create_text_clip(text, start_time, duration, color, is_italic=False, is_bold=False):
    """
    Membuat text clip dengan fade in/out
    """
    # Font: gunakan DejaVu-Sans-Bold atau font serif jika tersedia
    font_name = "DejaVu-Sans-Bold"
    if is_italic:
        font_name = "DejaVu-Sans-Oblique"  # Fallback untuk italic
    
    # Buat text clip
    txt_clip = TextClip(
        text,
        fontsize=FONT_SIZE,
        color=color,
        font=font_name,
        method='caption',
        size=(int(OUTPUT_SIZE[0] * 0.85), None),  # Lebar 85% dari frame
        align='center',
        stroke_color='black',
        stroke_width=2
    )
    
    # Set posisi: tengah horizontal, 12% dari bawah
    y_pos = get_safe_zone_y() - (txt_clip.h // 2)
    txt_clip = txt_clip.set_position(('center', y_pos))
    
    # Set timing
    txt_clip = txt_clip.set_start(start_time).set_duration(duration)
    
    # Fade in/out 0.4 detik
    txt_clip = txt_clip.fadein(0.4).fadeout(0.4)
    
    return txt_clip

def create_watermark():
    """
    Watermark @ruang_pengingat - selalu di atas, transparan
    """
    watermark = TextClip(
        "@ruang_pengingat",
        fontsize=28,
        color=COLOR_CREAM,
        font="DejaVu-Sans-Bold",
        opacity=0.6
    )
    
    y_pos = get_safe_zone_y() - 35  # Sedikit di atas margin teks utama
    watermark = watermark.set_position(('center', y_pos)).set_duration(DURASI_TOTAL)
    
    return watermark

def main():
    print("🎬 Memulai pembuatan video Islamic Reminder...")
    
    # Cek file input
    clips_files = ['clip1.mp4', 'clip2.mp4', 'clip3.mp4', 'clip4.mp4']
    for f in clips_files:
        if not os.path.exists(f):
            print(f"❌ File {f} tidak ditemukan!")
            print("Silakan download video dari Pexels dan simpan dengan nama:")
            print("  clip1.mp4 - quran pages turning close up")
            print("  clip2.mp4 - mosque friday crowd silhouette")
            print("  clip3.mp4 - sunlight window peaceful reading")
            print("  clip4.mp4 - sunrise friday morning hope")
            return False
    
    # Durasi setiap scene
    scenes = [
        {'file': 'clip1.mp4', 'start': 0, 'duration': 5.5},
        {'file': 'clip2.mp4', 'start': 5.5, 'duration': 5.0},
        {'file': 'clip3.mp4', 'start': 10.5, 'duration': 7.0},
        {'file': 'clip4.mp4', 'start': 17.5, 'duration': 4.5},
    ]
    
    processed_clips = []
    
    print("📹 Memproses footage...")
    for i, scene in enumerate(scenes):
        print(f"  Processing scene {i+1}: {scene['file']}")
        
        clip = VideoFileClip(scene['file'])
        
        # Resize dan crop ke vertical 9:16
        # Crop bagian tengah untuk dapat rasio 9:16
        w, h = clip.size
        target_ratio = 9/16
        current_ratio = w/h
        
        if current_ratio > target_ratio:
            # Video lebih lebar, crop samping
            new_w = int(h * target_ratio)
            x_center = w // 2
            x1 = x_center - new_w // 2
            clip = clip.crop(x1=x1, width=new_w, height=h)
        else:
            # Video lebih tinggi, crop atas/bawah
            new_h = int(w / target_ratio)
            y_center = h // 2
            y1 = y_center - new_h // 2
            clip = clip.crop(y1=y1, height=new_h, width=w)
        
        # Resize ke 1080x1920
        clip = clip.resize(OUTPUT_SIZE)
        
        # Potong sesuai durasi
        clip = clip.subclip(0, scene['duration'])
        
        # Apply efek Ken Burns
        clip = ken_burns_effect(clip, OUTPUT_SIZE, zoom_start=1.0, zoom_end=1.1, duration=scene['duration'])
        
        # Apply filter dark/moody
        clip = apply_dark_moody(clip)
        
        # Set start time
        clip = clip.set_start(scene['start'])
        
        processed_clips.append(clip)
    
    print("📝 Membuat text overlays...")
    
    # Definisi teks
    texts = [
        {
            'text': "Banyak yang sibuk siapin baju terbaik buat Jumatan. Tapi amalan yang paling berpahala hari ini, sering kelewat gitu aja.",
            'start': 0,
            'duration': 4.3,
            'color': COLOR_CREAM,
            'italic': False
        },
        {
            'text': "Membaca Surah Al-Kahfi di hari Jumat.",
            'start': 4.3,
            'duration': 4.3,
            'color': COLOR_CREAM,
            'italic': False
        },
        {
            'text': "Barangsiapa membaca Surah Al-Kahfi pada hari Jumat, akan disinari cahaya di antara dua Jumat." — HR. Al-Hakim",
            'start': 8.6,
            'duration': 4.9,
            'color': COLOR_GOLD,
            'italic': True
        },
        {
            'text': "Gak perlu langsung khatam. Baca semampunya—yang penting jadi kebiasaan tiap Jumat.",
            'start': 13.5,
            'duration': 4.5,
            'color': COLOR_CREAM,
            'italic': False
        },
        {
            'text': "Yuk luangkan waktu hari ini, walau cuma beberapa ayat.",
            'start': 18,
            'duration': 4,
            'color': COLOR_CREAM,
            'italic': False
        }
    ]
    
    text_clips = []
    for txt_info in texts:
        txt_clip = create_text_clip(
            text=txt_info['text'],
            start_time=txt_info['start'],
            duration=txt_info['duration'],
            color=txt_info['color'],
            is_italic=txt_info['italic']
        )
        text_clips.append(txt_clip)
    
    # Watermark
    watermark = create_watermark()
    
    print("🎞️ Compositing video...")
    
    # Gabungkan semua video clips
    base_video = CompositeVideoClip(processed_clips, size=OUTPUT_SIZE)
    
    # Tambahkan text clips dan watermark
    all_clips = [base_video] + text_clips + [watermark]
    final_video = CompositeVideoClip(all_clips, size=OUTPUT_SIZE)
    
    # Set durasi total
    final_video = final_video.set_duration(DURASI_TOTAL)
    
    # Export tanpa audio
    output_file = "islamic_reminder_jumat.mp4"
    print(f"💾 Rendering video ke {output_file}...")
    print("   Format: MP4 1080x1920, 30fps, no audio")
    
    final_video.write_videofile(
        output_file,
        fps=FPS,
        codec='libx264',
        audio=False,
        preset='medium',
        bitrate='5000k',
        threads=4
    )
    
    print(f"\n✅ Video berhasil dibuat: {output_file}")
    print("   - Durasi: ~22 detik")
    print("   - Resolusi: 1080x1920 (9:16 vertical)")
    print("   - Style: Dark/Moody")
    print("   - Siap upload ke TikTok/FB Reels/IG Reels")
    print("\n📝 Catatan: Musik dapat ditambahkan manual terpisah.")
    
    # Cleanup
    for clip in processed_clips:
        clip.close()
    for clip in text_clips:
        clip.close()
    final_video.close()
    
    return True

if __name__ == "__main__":
    main()

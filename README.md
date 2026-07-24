# Islamic Reminder Video Creator

Script untuk membuat video Islamic reminder vertical 9:16 untuk akun @ruang_pengingat.

## 📋 Spesifikasi Video
- **Format**: MP4 1080x1920 (9:16 vertical)
- **Durasi**: ~22 detik
- **FPS**: 30
- **Style**: Dark/Moody
- **Audio**: Silent (musik ditambahkan manual terpisah)
- **Platform**: TikTok / FB Reels / IG Reels

## 🎬 Footage Required

Download 4 video dari Pexels:

| Scene | Deskripsi | Durasi | File Output |
|-------|-----------|--------|-------------|
| 1 | Quran pages turning close up | 0:00-0:05.5 | `clip1.mp4` |
| 2 | Mosque Friday crowd silhouette | 0:05.5-0:10.5 | `clip2.mp4` |
| 3 | Sunlight window peaceful reading | 0:10.5-0:17.5 | `clip3.mp4` |
| 4 | Sunrise Friday morning hope | 0:17.5-0:22 | `clip4.mp4` |

### Link Pexels:
1. https://www.pexels.com/search/videos/quran%20pages%20turning%20close%20up/
2. https://www.pexels.com/search/videos/mosque%20friday%20crowd%20silhouette/
3. https://www.pexels.com/search/videos/sunlight%20window%20peaceful%20reading/
4. https://www.pexels.com/search/videos/sunrise%20friday%20morning%20hope/

### ⚠️ PENTING - Aturan Islamic-Safe:
- **HANYA** tampilkan tangan/objek/pemandangan/siluet jarak jauh
- **TIDAK ADA** wajah manusia yang jelas/dekat di video
- Untuk scene "mosque friday crowd", pilih video dengan siluet dari kejauhan saja

## 🚀 Cara Menggunakan

### Opsi 1: Download Otomatis + Create Video

```bash
# Step 1: Download semua footage dari Pexels
python download_pexels_videos.py

# Step 2: Buat video final
python create_islamic_video.py
```

### Opsi 2: Download Manual + Create Video

1. Kunjungi link Pexels di atas satu per satu
2. Pilih video yang sesuai kriteria (tanpa wajah jelas)
3. Download dan simpan dengan nama:
   - `clip1.mp4`
   - `clip2.mp4`
   - `clip3.mp4`
   - `clip4.mp4`
4. Jalankan script pembuat video:
   ```bash
   python create_islamic_video.py
   ```

## 📝 Text Overlay

Video akan memiliki 5 kartu teks dengan spesifikasi:
- Font: Serif elegant (ukuran konsisten)
- Posisi: Tengah-bawah frame (margin ±12% dari tepi bawah)
- Transisi: Fade in/out 0.4 detik
- Warna: Cream (#EBE1CD) dan Gold (#FFC678)

### Konten Teks:

1. **[0:00-0:04.3]** - Cream:
   > "Banyak yang sibuk siapin baju terbaik buat Jumatan. Tapi amalan yang paling berpahala hari ini, sering kelewat gitu aja."

2. **[0:04.3-0:08.6]** - Cream:
   > "Membaca Surah Al-Kahfi di hari Jumat."

3. **[0:08.6-0:13.5]** - Gold (italic):
   > "Barangsiapa membaca Surah Al-Kahfi pada hari Jumat, akan disinari cahaya di antara dua Jumat." — HR. Al-Hakim

4. **[0:13.5-0:18]** - Cream:
   > "Gak perlu langsung khatam. Baca semampunya—yang penting jadi kebiasaan tiap Jumat."

5. **[0:18-0:22]** - Cream:
   > "Yuk luangkan waktu hari ini, walau cuma beberapa ayat."

### Watermark:
- Text: `@ruang_pengingat`
- Warna: Cream transparan
- Posisi: Tengah-bawah (di atas text overlay)

## 🎨 Efek Video

- **Ken Burns Effect**: Zoom/pan pelan di setiap scene
- **Dark/Moody Filter**: Brightness turun, kontras naik, tone dingin
- **Vertical Crop**: Semua footage di-crop ke rasio 9:16

## 📦 Dependencies

```bash
pip install moviepy beautifulsoup4 pillow
```

## 📁 Struktur File

```
/workspace/
├── download_pexels_videos.py    # Script download otomatis
├── create_islamic_video.py      # Script pembuatan video
├── clip1.mp4                    # (setelah download)
├── clip2.mp4                    # (setelah download)
├── clip3.mp4                    # (setelah download)
├── clip4.mp4                    # (setelah download)
└── islamic_reminder_jumat.mp4   # (hasil akhir)
```

## 🔧 Troubleshooting

### Download otomatis gagal?
- Download manual dari Pexels
- Pastikan koneksi internet stabil
- Beberapa video mungkin memerlukan login Pexels

### Error saat render video?
- Pastikan semua 4 clip sudah tersedia
- Cek ukuran file video (tidak boleh 0 bytes)
- Install ulang dependencies: `pip install --upgrade moviepy`

### Font tidak muncul?
- Script akan menggunakan font default sistem
- Untuk hasil terbaik, install font serif seperti "Playfair Display" atau "Merriweather"

## 📤 Hasil Akhir

File output: `islamic_reminder_jumat.mp4`
- Siap upload ke TikTok, Facebook Reels, atau Instagram Reels
- Musik dapat ditambahkan manual terpisah menggunakan editor video

---

**Dibuat untuk**: @ruang_pengingat  
**Tema**: Islamic Reminder - Keutamaan Surah Al-Kahfi di Hari Jumat

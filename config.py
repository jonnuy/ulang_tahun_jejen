"""Semua isi website diatur di sini. Edit file ini, lalu jalankan: python build.py"""

NAME = "JejenAnis"

TITLE_TEXT = f"Selamat Ulang Tahun {NAME}"
TITLE = f"{TITLE_TEXT} 🎂"
SUBTITLE = "✦ semoga hari ini penuh kebahagiaan ✦"

MESSAGE = (
    f"HAPPY BIRTHDAY {NAME} — umur bertambah, dosa dikurangi, ibadah jangan dibagi, "
    "karena hidup hanya satu kali. Don't forget to make a wish, today is your day, "
    "very very special day. Yesterday is history, tomorrow is mystery, "
    "but today is a gift — that's why it's called present."
)
EMOJI_ROW = "🎂🎂🎂🎂🎉🎉🎉🎉🥂🥂🥂🥂💙💙💙💙✨✨✨✨"

# ── 3 widget di bagian bawah halaman ──────────────────────────────
WIDGETS_TITLE = "Ada kejutan untukmu"
WIDGETS_HINT = "Ketuk salah satu kotak di bawah 💙"

# Widget 1: video
W1_ICON = "🎬"
W1_LABEL = "Momen Indah"
W1_DESC = "Putar videonya"
VIDEO_CAPTION = "Momen Indah Jean dalam 1 tahun terakhir"
VIDEO_BG = "#00B4D8"          # warna kotak video

# Widget 2: surat di atas kertas. Satu item = satu paragraf (baris baru).
W2_ICON = "💌"
W2_LABEL = "Surat Kecil"
W2_DESC = "Baca pesannya"
LETTER = [
    "Di usia yang sudah menyentuh usia 21 tahun",
    "bla bla bla bla bla bla bla ba",
    "bla bla bla bla bla bla bla ba",
]

# Widget 3: game pecahkan balon
W3_ICON = "🎈"
W3_LABEL = "Pecahkan Balon"
W3_DESC = "Main game kecil"
GAME_SECONDS = 25             # lama permainan (detik)
GAME_INTRO = "Ketuk balon sebanyak-banyaknya sebelum waktu habis. Balon 🎁 bernilai 3 poin!"

# File di folder assets/ (ganti file-nya, atau ubah nama di sini)
PHOTO_FILE = "jejen.jpg"          # foto utama (polaroid)
TOP_PHOTO_FILE = "top_photo.png"  # foto banner, sekarang di bagian paling BAWAH
TOP_PHOTO_ALT = "Foto banner"
VIDEO_FILE = "momen.mp4"          # video widget 1
PAPER_FILE = "kertas.jpg"         # gambar kertas widget 2
MUSIC_FILE = "The 1975_About_You.mp3"  # musik latar (mp3)
MUSIC_LABEL = "🎵 The 1975_About You"

# Animasi bunga pembuka (bunga digambar dengan kode, bukan emoji)
INTRO_SECONDS = 8      # lama bunga memenuhi layar sebelum halaman muncul
INTRO_ENABLED = True   # False = langsung tampilkan halaman tanpa animasi
BACKGROUND_FLOWERS = 14  # jumlah bunga kecil yang jatuh pelan di latar (0 = mati)

# Palet warna (dari paling terang ke paling gelap)
C1 = "#F0F3FA"
C2 = "#D5DEEF"
C3 = "#B1C9EF"
C4 = "#8AAEE0"
C5 = "#638ECB"
C6 = "#395886"
DEEP = C6          # warna paling gelap, dipakai untuk bayangan & panel
TEXT = "#FFFFFF"   # semua tulisan putih
PAPER_TEXT = C6    # pengecualian: tulisan di atas kertas krem (putih tidak terbaca)

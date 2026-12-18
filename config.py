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

NAV_1 = "🎂 Ucapan"
GAME_SUBTITLE = "Cocokkan semua pasangan kartu! Selamat bermain 💙"
CONFETTI = "🎉🥂✨💙🎊"
WIN_TEXT = (
    f"Kamu berhasil mencocokkan semua kartu!<br/>Selamat Ulang Tahun {NAME} 🥳"
    "<br/>Semoga semua doa dan harapanmu terkabul! 💙"
)

# File di folder assets/ (ganti file-nya, atau ubah nama di sini)
PHOTO_FILE = "jejen_cantik.webp"          # foto utama (polaroid)
TOP_PHOTO_FILE = "top_photo.png"  # foto banner di bagian paling atas
TOP_PHOTO_ALT = "Foto banner"
MUSIC_FILE = "The 1975 - About You.mp3"  # musik latar (mp3)
MUSIC_LABEL = "🎵 The 1975 — About You"

# Animasi bunga pembuka (bunga digambar dengan kode, bukan emoji)
INTRO_SECONDS = 8      # lama bunga memenuhi layar sebelum halaman muncul
INTRO_ENABLED = True   # False = langsung tampilkan halaman tanpa animasi
BACKGROUND_FLOWERS = 14  # jumlah bunga kecil yang jatuh pelan di latar (0 = mati)

# Palet warna (dari paling gelap ke paling terang)
DEEP = "#0077B6"  # judul, teks, tombol
C6 = "#0096C7"    # garis bingkai
C5 = "#00B4D8"
C4 = "#48CAE4"    # aksen lembut
C3 = "#90E0EF"
C2 = "#ADE8F4"
C1 = "#CAF0F8"    # background
TEXT = DEEP

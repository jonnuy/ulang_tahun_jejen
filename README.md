# Website Ulang Tahun

Website statis dibuat dengan Python (tanpa library tambahan, cukup Python 3.8+).

## Struktur

```
birthday_site/
├── build.py                    # script pembuat website
├── config.py                   # nama, pesan, warna, file foto/musik
├── templates/index.html        # template halaman
├── assets/                     # photo.png dan music.mp3
├── docs/                       # hasil build (jangan diedit manual)
└── .github/workflows/pages.yml # deploy otomatis ke GitHub Pages
```

## Pemakaian lokal

```bash
python build.py            # menghasilkan docs/index.html
python build.py --serve    # build + preview di http://localhost:8000
```

Ubah nama, pesan, atau warna di `config.py`. Untuk mengganti foto atau musik,
timpa file di `assets/` (atau ubah `PHOTO_FILE` / `MUSIC_FILE` di `config.py`).

## Upload ke GitHub dan aktifkan website

1. Buat repository baru di GitHub (misalnya `birthday-victor`), kosong, tanpa README.
2. Di folder project:

   ```bash
   git init
   git add .
   git commit -m "Website ulang tahun"
   git branch -M main
   git remote add origin https://github.com/USERNAME/birthday-victor.git
   git push -u origin main
   ```

3. Di GitHub: **Settings → Pages → Build and deployment → Source: GitHub Actions**.
4. Tunggu tab **Actions** selesai (hijau). Website tersedia di
   `https://USERNAME.github.io/birthday-victor/`.

Setiap `git push` ke `main` akan membangun ulang dan men-deploy otomatis.

Alternatif tanpa Actions: Settings → Pages → Source "Deploy from a branch",
pilih `main` dan folder `/docs` (folder `docs/` hasil build harus ikut di-commit).

## Catatan

- Musik tidak bisa autoplay (aturan browser); ia mulai saat pengunjung pertama kali
  mengetuk layar, dan tombol di pojok kanan bawah untuk pause/play.
- `music.mp3` berukuran ±7,7 MB. Pastikan kamu berhak memakai lagu tersebut
  sebelum mempublikasikannya; kalau ragu, ganti dengan file musik milikmu sendiri.

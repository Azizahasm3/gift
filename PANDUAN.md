# 🎀 Panduan Website Ulang Tahun Akak

Halo! Ini panduan supaya website ucapan ulang tahunnya bisa **online** dan
bisa diakses cuma dengan **scan QR code / barcode**. Tenang, gampang kok,
ga perlu jago coding 😊

---

## 📦 Apa isi foldernya?

```
birthday-site/
├── index.html          ← website utamanya (jangan diubah namanya)
├── audio/
│   └── birthday-music.mp3   ← musik piano "Happy Birthday"
└── generate_qr.py      ← script buat generate QR code
```

Cara kerjanya: pas dibuka, ada **amplop yang bisa ditap** → terbuka →
muncul stiker ulang tahun + ucapan (Inggris + Melayu mix) + tombol
musik + tombol "cubit perut gendut akak" yang lucu 😆

---

## 🌐 LANGKAH 1: Upload website ke hosting GRATIS

Supaya bisa di-scan dari HP mana aja, website-nya harus online dulu.
Paling gampang pakai **Netlify** (gratis, tanpa perlu kartu kredit):

1. Buka **https://app.netlify.com/drop** dari laptop/komputer
2. **Drag & drop** seluruh folder `birthday-site` (yang isinya index.html
   dan folder audio) ke halaman itu
3. Tunggu beberapa detik → Netlify otomatis kasih kamu link, contoh:
   `https://confetti-akak-123abc.netlify.app`
4. Itu link website-nya! Coba klik dulu untuk mastiin semuanya jalan
   (amplopnya bisa dibuka, musiknya keluar, dst)

> 💡 Alternatif lain kalau mau: **Vercel** (vercel.com), **GitHub Pages**,
> atau **Surge.sh** — caranya mirip, drag & drop atau upload folder.

---

## 📱 LANGKAH 2: Generate QR Code dari link tersebut

1. Buka file `generate_qr.py`
2. Cari baris ini di paling atas:
   ```python
   WEBSITE_URL = "https://ganti-dengan-link-website-kamu.netlify.app"
   ```
3. Ganti dengan link asli dari Netlify tadi, contoh:
   ```python
   WEBSITE_URL = "https://confetti-akak-123abc.netlify.app"
   ```
4. Jalankan di terminal:
   ```bash
   pip install qrcode[pil]
   python generate_qr.py
   ```
5. File **`qr-code.png`** akan muncul di folder yang sama — itu QR code
   final yang siap dicetak, dikirim via WhatsApp, atau ditempel di kado!

---

## 🎁 Cara pakai QR code-nya

- **Print & tempel** di kado fisik, kartu ucapan, atau kotak hadiah
- **Kirim langsung** sebagai gambar lewat WhatsApp/Instagram — orang
  tinggal screenshot lalu scan dari galeri, atau kalau dicetak tinggal
  arahkan kamera HP ke kertasnya
- Begitu di-scan, browser HP otomatis kebuka dan website ulang tahunnya
  langsung tampil ✨

---

## ✏️ Mau ubah-ubah isinya?

Semua teks ucapan, warna, dan nama ada di file `index.html`. Beberapa
bagian yang gampang diedit (cari pakai Ctrl+F / Cmd+F):

- **Nama** → cari teks `Akak Tersayang`
- **Isi ucapan** → cari class `<div class="card">`, ada paragraf
  ucapan dalam Inggris dan Melayu
- **Warna tema** → di bagian atas `<style>`, ada variabel `--pink`,
  `--lavender`, `--cream`, `--ink` yang bisa diganti kode warna lain

Setelah edit, upload ulang foldernya ke Netlify (drag & drop lagi ke
link yang sama biasanya otomatis update, atau bisa buat link baru).

---

Selamat ulang tahun buat akaknya ya! 🎂🩷

"""
Generator QR Code untuk Website Ulang Tahun
=============================================
Cara pakai:
1. Upload dulu folder 'birthday-site' (index.html + folder audio) ke hosting
   gratis (lihat PANDUAN_HOSTING.md untuk caranya).
2. Setelah dapat URL website (misal: https://nama-kamu.netlify.app),
   isi URL itu ke variabel WEBSITE_URL di bawah ini.
3. Jalankan script ini: python generate_qr.py
4. File qr-code.png akan muncul — itu yang discan / dicetak / dikirim.
"""

import qrcode
from qrcode.constants import ERROR_CORRECT_H

# >>> GANTI URL INI DENGAN LINK WEBSITE KAMU SETELAH DI-HOSTING <<<
WEBSITE_URL = "https://ganti-dengan-link-website-kamu.netlify.app"

OUTPUT_FILE = "qr-code.png"

def generate_qr(url: str, output_path: str):
    qr = qrcode.QRCode(
        version=None,                  # auto ukuran
        error_correction=ERROR_CORRECT_H,  # tahan rusak/buram sampai 30%
        box_size=12,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)

    # Warna disesuaikan dengan tema website: hitam di atas cream lembut
    img = qr.make_image(fill_color="#2B2B2B", back_color="#FFF8E9")
    img.save(output_path)
    print(f"✅ QR code berhasil dibuat: {output_path}")
    print(f"   Mengarah ke: {url}")

if __name__ == "__main__":
    if "ganti-dengan-link" in WEBSITE_URL:
        print("⚠️  Kamu belum ganti WEBSITE_URL di dalam script ini.")
        print("   Buka generate_qr.py, ganti baris WEBSITE_URL dengan link")
        print("   website kamu yang sudah di-hosting, lalu jalankan lagi.")
    generate_qr(WEBSITE_URL, OUTPUT_FILE)

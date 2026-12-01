"""
Chatbot sederhana berbasis aturan (rule-based) dengan Python.
Cara jalan: python chatbot.py
Ketik 'keluar' untuk mengakhiri percakapan.
"""

import random
from datetime import datetime

# Kumpulan pola kata kunci dan jawabannya
RESPONS = {
    ("halo", "hai", "hi", "selamat pagi", "selamat siang", "selamat malam"): [
        "Halo! Ada yang bisa saya bantu?",
        "Hai! Senang bertemu denganmu.",
    ],
    ("apa kabar", "gimana kabar", "kabarmu"): [
        "Kabar saya baik, terima kasih sudah bertanya. Kamu sendiri bagaimana?",
        "Baik! Semoga kamu juga sedang baik-baik saja.",
    ],
    ("nama kamu", "siapa kamu", "namamu"): [
        "Saya chatbot sederhana yang dibuat dengan Python.",
    ],
    ("terima kasih", "makasih", "thanks"): [
        "Sama-sama!",
        "Dengan senang hati.",
    ],
    ("bantuan", "help", "bisa apa"): [
        "Saya bisa menyapa, menjawab beberapa pertanyaan sederhana, "
        "dan memberi tahu jam atau tanggal. Coba ketik 'jam berapa' atau 'tanggal berapa'.",
    ],
}


def cari_jawaban(pesan: str) -> str:
    pesan = pesan.lower().strip()

    # Fitur khusus: waktu dan tanggal
    if "jam berapa" in pesan or "pukul berapa" in pesan:
        return "Sekarang pukul " + datetime.now().strftime("%H:%M") + "."
    if "tanggal berapa" in pesan or "hari apa" in pesan:
        return "Hari ini tanggal " + datetime.now().strftime("%d-%m-%Y") + "."

    # Cocokkan dengan kata kunci
    for kata_kunci, daftar_jawaban in RESPONS.items():
        for kata in kata_kunci:
            if kata in pesan:
                return random.choice(daftar_jawaban)

    return "Maaf, saya belum mengerti maksudmu. Coba ketik 'bantuan' untuk melihat apa yang bisa saya lakukan."


def main():
    print("Chatbot: Halo! Ketik 'keluar' untuk berhenti.")
    while True:
        pesan = input("Kamu    : ")
        if pesan.lower().strip() in ("keluar", "exit", "quit"):
            print("Chatbot: Sampai jumpa!")
            break
        print("Chatbot:", cari_jawaban(pesan))


if __name__ == "__main__":
    main()

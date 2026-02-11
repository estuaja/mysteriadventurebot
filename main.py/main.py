import time
import random

def cetak_dramatis(teks):
    print(teks)
    time.sleep(0.5)

sword_art = r"""
       />
 (===={::::::::::::::::::>
       \\
"""

skull_art = r"""
       .-.
      (o o)
       |=|
      __|__
    //.=|=.\\
   // .=|=. \\
   \\ .=|=. //
    \\(_=_)//
     (:| |:)
      || ||
      () ()
      || ||
      || ||
     ==' '==
"""

def permainan_satu(nama):
    nyawa = 100
    cetak_dramatis(f"--- PETUALANGAN: Bantul, DIY — Pemain: {nama} ---")
    cetak_dramatis("Kamu harus memilih jalur. Pilih salah satu:")
    cetak_dramatis("1) Lembah Coding")
    cetak_dramatis("2) Gunung Bug")

    while True:
        pilihan = input("Pilih jalur ('Lembah Coding' atau 'Gunung Bug'): ")
        pil = pilihan.strip().lower()
        if pil in ['1', 'lembah coding', 'lembah', 'coding']:
            cetak_dramatis("Kamu memasuki Lembah Coding. Suasana penuh inspirasi dan kopi hangat.")
            keberuntungan = random.random()
            if keberuntungan < 0.8:
                cetak_dramatis("Keberuntungan memihakmu! Komunitas membantumu menemukan peta lama.")
                cetak_dramatis(sword_art)
                cetak_dramatis("Peti harta muncul di hadapanmu. Kamu menang!")
                break
            else:
                nyawa -= 20
                cetak_dramatis("Tiba-tiba jebakan logika! Kamu tersesat dan kehilangan sebagian tenaga.")
                cetak_dramatis(skull_art)
                cetak_dramatis(f"Kamu kehilangan 20 nyawa. Nyawamu sekarang: {nyawa}")
        elif pil in ['2', 'gunung bug', 'gunung', 'bug']:
            cetak_dramatis("Kamu mendaki Gunung Bug. Angin membawa suara rintihan error.")
            keberuntungan = random.random()
            if keberuntungan < 0.4:
                cetak_dramatis("Dengan ketekunan, kamu menambal bug dan menemukan sebuah peti kecil berisi koin.")
                cetak_dramatis(sword_art)
                cetak_dramatis("Walau bukan harta besar, ini tanda capaian. Kamu berhasil!")
                break
            else:
                nyawa -= 20
                cetak_dramatis("Bug berjatuhan; kamu terpeleset ke jurang kecil dan terluka.")
                cetak_dramatis(skull_art)
                cetak_dramatis(f"Kamu kehilangan 20 nyawa. Nyawamu sekarang: {nyawa}")
        else:
            cetak_dramatis("Pilihan tidak dikenali — coba lagi.")

        if nyawa <= 0:
            cetak_dramatis("Nyawamu habis. Petualangan berakhir tragis.")
            break

    while True:
        lagi = input("Main lagi? (y/n): ").strip().lower()
        if lagi in ['y', 'yes']:
            return True
        if lagi in ['n', 'no']:
            return False
        cetak_dramatis("Masukkan 'y' atau 'n' saja.")

def game_utama():
    cetak_dramatis("--- MEMULAI PETUALANGAN DIGITAL ---")
    nama = input("Siapa namamu? ")
    while True:
        ulang = permainan_satu(nama)
        if not ulang:
            cetak_dramatis("Terima kasih sudah bermain. Sampai jumpa!")
            break

if __name__ == "__main__":
    game_utama()
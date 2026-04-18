meme_dict = {
    "CRINGE": "Sesuatu yang sangat aneh atau memalukan",
    "LOL": "Tanggapan umum terhadap sesuatu yang lucu",
    "ROFL": "tanggapan terhadap lelucon",
    "SHEESH": "sedikit ketidaksetujuan",
    "CREEPY": "menakutkan, tidak menyenangkan",
    "AGGRO": "untuk menjadi agresif/marah",
}

def main():
    while True:
        word = input("Ketik kata yang tidak Kamu mengerti (ketik EXIT untuk keluar): ").strip().upper()
        if word == "EXIT":
            print("Sampai jumpa!")
            break

        if word in meme_dict:
            print("{}: {}".format(word, meme_dict[word]))
        else:
            print("'{}' tidak ditemukan dalam kamus.".format(word))
            add = input("Ingin menambahkan definisi untuk kata ini? (y/n): ").strip().lower()
            if add == "y":
                definition = input("Masukkan definisi: ").strip()
                if definition:
                    meme_dict[word] = definition
                    print("Terima kasih — '{}' telah ditambahkan.".format(word))
                else:
                    print("Definisi kosong — tidak ditambahkan.")
            else:
                print("Oke, kata tidak ditambahkan.")

if __name__ == "__main__":
    main()

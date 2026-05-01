import time

meme_dict = {
    "CRINGE": "Sesuatu yang sangat aneh atau memalukan",
    "LOL": "Tanggapan umum terhadap sesuatu yang lucu",
    "ROFL": "Tanggapan terhadap lelucon",
    "AGGRO": "Menjadi agresif/marah",
    "SHEESH": "Sedikit ketidaksetujuan"
}

while True:
    word = input('Ketikan sebuah kata yang kamu tidak mengerti (HURUF KAPITAL): ')
    if word in meme_dict.keys():
        print(meme_dict[word])
    elif word == "Kamus":
        for i in range(len(meme_dict)):
            print(list(meme_dict)[i])
    else:
        print('Maaf, tapi ini bukan di dalam list (OnO)')
    time.sleep(3)

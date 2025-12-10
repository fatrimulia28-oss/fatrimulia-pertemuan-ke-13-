listkota = [
    'Jakarta', 'Surabaya', 'Depok', 'Bekasi', 'Solo',
    'Jogjakarta', 'Semarang', 'Makasar'
]

kotayangDicari = input('Ketik nama kota yang kamu cari:')

for i, kota in  enumerate (listkota):
    # kita ubah katanya ke lowrcase agar
    # menjadi case insensitive
    if kota.lower() == kotayangDicari.lower():
          print('kota yang anda cari berada pada indeks', i)
    break
else:
    print('Maaf, kota yang anda cari tidak ada')
print("      CAFESOK       ")
print("-------------------------")

nama = input("Nama Pelanggan : ")
tanggal = input("Tanggal Pembelian : ")
print("-------------------------")
print("======MENU======")
print("1. Ice Tea              Rp.5000")
print("2. Caramel Macchiato    Rp.20000")
print("3. Green Tea            Rp.15000")
print("4. Americano            Rp.25000")
print("======MENU======")

h = []
a = 1

menu_pesanan = int(input("Masukkan Menu Pesanan (Nomor Menu) : "))
if menu_pesanan == 1:
  harga = 5000
elif menu_pesanan == 2:
  harga = 20000
elif menu_pesanan == 3:
  harga = 15000
elif menu_pesanan == 4:
  harga = 15000
else:
  while True:
    print("====Menu Tidak Tersedia Silahkan Pilih Menu Lainnya ====")
    menu_pesanan = int(input("Masukkan Menu Pesanan (Nomor Menu) : "))
    if (
        menu_pesanan == 1
        or menu_pesanan == 2
        or menu_pesanan == 3
        or menu_pesanan == 4
    ):
      if menu_pesanan == 1:
        harga = 6000
      elif menu_pesanan == 2:
        harga = 30000
      elif menu_pesanan == 3:
        harga = 25000
      elif menu_pesanan == 4:
        harga = 15000
      break

jumlah_pembelian = int(input("Masukkan Jumlah Pembelian : "))
for i in range(jumlah_pembelian):
  h.append(harga)

while True:
  jawab = input(
      "Apakah ada yang ingin ditambah/dikurangi? tambah/kurang/tidak : "
  )
  if jawab == "tambah":
    tambah = int(input("Masukkan Menu Pesanan (Nomor Menu): "))
    if tambah == 1:
      harga = 6000
    elif tambah == 2:
      harga = 30000
    elif tambah == 3:
      harga = 25000
    elif tambah == 4:
      harga = 15000
    jumlah_tambahan = int(input("Masukkan Jumlah Pembelian : "))
    for i in range(jumlah_tambahan):
      h.append(harga)
    c = jumlah_tambahan + jumlah_pembelian
    print("Total Pesanan: ", c)
    bayar = sum(h)
    print("Total Pembayaran : Rp.{}".format(bayar))
    break
  elif jawab == "kurang":
    kurang = int(input("berapa jumlah yang dikurangkan ? : "))
    for i in range(kurang):
      if kurang <= 1:
        a -= kurang
        del h[a]
        bayar = sum(h)
        break
      else:
        kurang -= a
        del h[kurang]
        if kurang < 0:
          break
    c = jumlah_pembelian - kurang
    print("Total Pemesanan: ", c)
    bayar = sum(h)
    print("Total Pembayaran : Rp.{}".format(bayar))
    break
  else:
    bayar = sum(h)
    c = jumlah_pembelian
    print("Total Pemesanan : ", c)
    print("Total Pembayaran : Rp.{}".format(bayar))
    break
menu = {
    "Nasi Goreng": 15000,
    "Mie Goreng": 12000,
    "Es Teh": 5000,
    "Jus Jeruk": 8000
}

pesanan = []

def tampilkan_menu():
    print("\n=== MENU MAKANAN ===")
    nomor = 1
    for nama, harga in menu.items():
        print(f"{nomor}. {nama} - Rp{harga}")
        nomor += 1

def tambah_pesanan():
    tampilkan_menu()

    pilihan = int(input("Pilih nomor menu: "))

    daftar_menu = list(menu.keys())

    if 1 <= pilihan <= len(daftar_menu):
        nama_menu = daftar_menu[pilihan - 1]
        jumlah = int(input("Jumlah pesanan: "))

        subtotal = menu[nama_menu] * jumlah

        pesanan.append({
            "nama": nama_menu,
            "jumlah": jumlah,
            "subtotal": subtotal
        })

        print("Pesanan berhasil ditambahkan!")
    else:
        print("Pilihan tidak valid!")

def lihat_pesanan():
    if len(pesanan) == 0:
        print("Belum ada pesanan.")
        return

    print("\n=== DAFTAR PESANAN ===")

    total = 0

    for item in pesanan:
        print(
            f"{item['nama']} x{item['jumlah']} = Rp{item['subtotal']}"
        )
        total += item["subtotal"]

    print(f"Total sementara: Rp{total}")

def cetak_struk():
    if len(pesanan) == 0:
        print("Belum ada pesanan.")
        return

    print("\n===== STRUK PEMBELIAN =====")

    total = 0

    for item in pesanan:
        print(
            f"{item['nama']} x{item['jumlah']} = Rp{item['subtotal']}"
        )
        total += item["subtotal"]

    diskon = 0

    if total >= 50000:
        diskon = total * 0.1

    bayar = total - diskon

    print("-------------------------")
    print(f"Total   : Rp{total}")
    print(f"Diskon  : Rp{diskon}")
    print(f"Bayar   : Rp{bayar}")

while True:
    print("\n=== APLIKASI KASIR ===")
    print("1. Lihat Menu")
    print("2. Tambah Pesanan")
    print("3. Lihat Pesanan")
    print("4. Cetak Struk")
    print("5. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        tampilkan_menu()

    elif pilihan == "2":
        tambah_pesanan()

    elif pilihan == "3":
        lihat_pesanan()

    elif pilihan == "4":
        cetak_struk()

    elif pilihan == "5":
        print("Terima kasih.")
        break

    else:
        print("Menu tidak tersedia!")
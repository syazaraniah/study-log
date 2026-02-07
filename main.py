import datetime

catatan = []
# target harian disimpan sebagai integer menit (atau None jika belum diatur)
target_harian = None


def tambah_catatan():
    """Meminta input mapel, topik, dan durasi (menit) lalu menyimpan ke list `catatan`.

    Struktur tiap catatan adalah dict sederhana:
    {'mapel': <str>, 'topik': <str>, 'durasi_menit': <int>, 'tanggal': 'YYYY-MM-DD'}
    """
    print("\nTambah catatan belajar")
    mapel = input("Mapel: ").strip()
    topik = input("Topik: ").strip()

    # Validasi durasi agar berupa angka bulat non-negatif
    while True:
        durasi_input = input("Durasi belajar (menit): ").strip()
        if durasi_input.isdigit():
            durasi = int(durasi_input)
            break
        else:
            print("Mohon masukkan angka bulat untuk durasi, contoh: 45")

    tanggal = datetime.date.today().isoformat()

    # Simpan catatan sebagai dictionary agar mudah dibaca pemula
    catatan_baru = {
        'mapel': mapel,
        'topik': topik,
        'durasi_menit': durasi,
        'tanggal': tanggal
    }
    catatan.append(catatan_baru)
    print(f"Catatan untuk {mapel} - {topik} ({durasi} menit) berhasil disimpan pada {tanggal}!")


def lihat_catatan():
    """Menampilkan semua catatan belajar dengan format sederhana.
    Jika belum ada catatan, tampilkan pesan yang sesuai.
    """
    print("\nDaftar catatan belajar")
    if not catatan:
        print("Belum ada catatan. Silakan tambahkan terlebih dahulu.")
        return

    for idx, c in enumerate(catatan, start=1):
        mapel = c.get('mapel', '')
        topik = c.get('topik', '')
        durasi = c.get('durasi_menit', 0)
        tanggal = c.get('tanggal', '')
        print(f"{idx}. {tanggal} - {mapel} - {topik} ({durasi} menit)")

    print(f"\nTotal catatan: {len(catatan)}")


def total_waktu():
    """Menghitung total durasi belajar dari semua catatan dan menampilkannya.

    Menampilkan dalam menit dan juga konversi ke jam + menit untuk lebih informatif.
    """
    print("\nTotal waktu belajar")
    if not catatan:
        print("Belum ada catatan. Silakan tambahkan terlebih dahulu.")
        return

    total_menit = sum(c.get('durasi_menit', 0) for c in catatan)
    jam = total_menit // 60
    menit = total_menit % 60

    if total_menit == 0:
        print("Total: 0 menit")
    elif total_menit < 60:
        print(f"Total: {total_menit} menit")
    else:
        print(f"Total: {total_menit} menit ({jam} jam {menit} menit)")


def set_target_harian():
    """Meminta pengguna memasang target harian (dalam menit)."""
    global target_harian
    print("\nAtur target belajar harian")
    while True:
        t = input("Target per hari (menit): ").strip()
        if t.isdigit():
            target_harian = int(t)
            print(f"Target harian diset {target_harian} menit.")
            return
        else:
            print("Mohon masukkan angka bulat untuk target, contoh: 60")


def lihat_target_harian():
    """Menampilkan target harian dan progress hari ini."""
    print("\nTarget harian")
    if target_harian is None:
        print("Belum ada target harian. Silakan atur target terlebih dahulu.")
        return

    hari_ini = datetime.date.today().isoformat()
    total_hari_ini = sum(c.get('durasi_menit', 0) for c in catatan if c.get('tanggal') == hari_ini)

    print(f"Target: {target_harian} menit")
    print(f"Hari ini: {total_hari_ini} menit")
    if total_hari_ini >= target_harian:
        print("Selamat! Target hari ini tercapai ✅")
    else:
        sisa = target_harian - total_hari_ini
        print(f"Sisa: {sisa} menit untuk mencapai target hari ini")


def rekap_mingguan():
    """Menampilkan rekap durasi selama 7 hari terakhir (termasuk hari ini)."""
    print("\nRekap 7 hari terakhir")
    if not catatan:
        print("Belum ada catatan. Silakan tambahkan terlebih dahulu.")
        return

    hari_ini = datetime.date.today()
    daftar_hari = [(hari_ini - datetime.timedelta(days=i)).isoformat() for i in range(6, -1, -1)]

    total_minggu = 0
    for tanggal in daftar_hari:
        total = sum(c.get('durasi_menit', 0) for c in catatan if c.get('tanggal') == tanggal)
        total_minggu += total
        print(f"{tanggal}: {total} menit")

    jam = total_minggu // 60
    menit = total_minggu % 60
    print(f"\nTotal minggu: {total_minggu} menit ({jam} jam {menit} menit)")


def menu():
    print("\n=== Study Log App ===")
    print("1. Tambah catatan belajar")
    print("2. Lihat catatan belajar")
    print("3. Total waktu belajar")
    print("4. Set target harian")
    print("5. Lihat target & progress hari ini")
    print("6. Rekap 7 hari")
    print("7. Keluar")


while True:
    menu()
    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        tambah_catatan()
    elif pilihan == "2":
        lihat_catatan()
    elif pilihan == "3":
        total_waktu()
    elif pilihan == "4":
        set_target_harian()
    elif pilihan == "5":
        lihat_target_harian()
    elif pilihan == "6":
        rekap_mingguan()
    elif pilihan == "7":
        print("Terima kasih, terus semangat belajar!")
        break
    else:
        print("Pilihan tidak valid")
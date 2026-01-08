# Program Manajemen Keuangan Pribadi

# ============= IMPORT LIBRARY =============
import json  # Library untuk membaca dan menulis file JSON
import os    # Library untuk operasi sistem operasi (seperti cek file, clear screen)
from datetime import datetime  # Library untuk mendapatkan tanggal dan waktu


# ============= KONFIGURASI AWAL =============
# Nama file untuk menyimpan semua data transaksi
FILE_DATA = "data_keuangan.json"

# List kategori untuk pemasukan - bisa ditambah sesuai kebutuhan
KATEGORI_PEMASUKAN = ["Gaji", "Bonus", "Investasi", "Bisnis", "Lainnya"]

# List kategori untuk pengeluaran - bisa ditambah sesuai kebutuhan
KATEGORI_PENGELUARAN = ["Makanan", "Transport", "Belanja", "Tagihan", "Hiburan", "Lainnya"]


# ============= FUNGSI LOAD & SAVE =============
def load_data():
    """
    Fungsi untuk memuat data dari file JSON
    
    Return:
        tuple: (list pemasukan, list pengeluaran)
    
    Cara kerja:
    1. Cek apakah file data_keuangan.json ada
    2. Jika ada, baca file dan parse JSON
    3. Ambil data pemasukan dan pengeluaran
    4. Jika file tidak ada atau error, return list kosong
    """
    if os.path.exists(FILE_DATA):  # Cek apakah file ada
        try:
            with open(FILE_DATA, 'r') as file:  # Buka file dalam mode read
                data = json.load(file)  # Parse JSON menjadi dictionary Python
                # Ambil data pemasukan dan pengeluaran, jika tidak ada return []
                return data.get('pemasukan', []), data.get('pengeluaran', [])
        except:
            # Jika terjadi error (file corrupt, dll), return list kosong
            return [], []
    # Jika file tidak ada, return list kosong
    return [], []


def save_data(pemasukan, pengeluaran):
    """
    Fungsi untuk menyimpan data ke file JSON
    
    Parameters:
        pemasukan (list): List berisi semua transaksi pemasukan
        pengeluaran (list): List berisi semua transaksi pengeluaran
    
    Cara kerja:
    1. Buat dictionary dengan key 'pemasukan' dan 'pengeluaran'
    2. Tulis dictionary ke file JSON dengan format yang rapi (indent=2)
    """
    data = {
        'pemasukan': pemasukan,
        'pengeluaran': pengeluaran
    }
    with open(FILE_DATA, 'w') as file:  # Buka file dalam mode write
        json.dump(data, file, indent=2)  # Tulis data ke file dengan indentasi 2 spasi


# ============= FUNGSI TAMPILAN =============
def clear_screen():
    """
    Fungsi untuk membersihkan layar terminal/command prompt
    
    Cara kerja:
    - Jika OS Windows (nt), gunakan perintah 'cls'
    - Jika OS Linux/Mac, gunakan perintah 'clear'
    """
    os.system('cls' if os.name == 'nt' else 'clear')


def tampilkan_header():
    """
    Fungsi untuk menampilkan header/judul aplikasi
    Membuat tampilan lebih menarik dengan border
    """
    print("\n" + "="*50)  # Print garis pembatas 50 karakter
    print("     SISTEM MANAJEMEN KEUANGAN PRIBADI")
    print("="*50)


def hitung_saldo(pemasukan, pengeluaran):
    """
    Fungsi untuk menghitung total pemasukan, pengeluaran, dan saldo
    
    Parameters:
        pemasukan (list): List transaksi pemasukan
        pengeluaran (list): List transaksi pengeluaran
    
    Return:
        tuple: (total_pemasukan, total_pengeluaran, saldo)
    
    Cara kerja:
    1. Loop semua item di pemasukan, jumlahkan field 'jumlah'
    2. Loop semua item di pengeluaran, jumlahkan field 'jumlah'
    3. Hitung saldo = total_pemasukan - total_pengeluaran
    """
    # sum() menjumlahkan semua nilai dalam list
    # Menggunakan list comprehension untuk ambil field 'jumlah' dari setiap item
    total_pemasukan = sum(item['jumlah'] for item in pemasukan)
    total_pengeluaran = sum(item['jumlah'] for item in pengeluaran)
    
    return total_pemasukan, total_pengeluaran, total_pemasukan - total_pengeluaran


# ============= FUNGSI MENU =============
def tambah_pemasukan(pemasukan, pengeluaran):
    """
    Fungsi untuk menambahkan transaksi pemasukan baru
    
    Parameters:
        pemasukan (list): List yang akan diisi dengan data baru
        pengeluaran (list): Dibutuhkan untuk save_data()
    
    Cara kerja:
    1. Tampilkan pilihan kategori
    2. User pilih kategori (1-5)
    3. User input jumlah uang
    4. User input keterangan
    5. Simpan semua data ke list pemasukan
    6. Save ke file JSON
    """
    print("\n>>> TAMBAH PEMASUKAN")
    print("-" * 50)
    
    # Tampilkan semua kategori dengan nomor
    print("\nKategori:")
    for i, kat in enumerate(KATEGORI_PEMASUKAN, 1):  # enumerate() untuk dapat index dan value
        print(f"{i}. {kat}")  # f-string untuk format string
    
    try:
        # Input pilihan kategori
        pilih_kat = int(input("\nPilih kategori (1-5): "))
        
        # Validasi: cek apakah pilihan valid (1-5)
        if pilih_kat < 1 or pilih_kat > len(KATEGORI_PEMASUKAN):
            print("✗ Kategori tidak valid!")
            return  # Keluar dari fungsi
        
        # Ambil nama kategori berdasarkan index (dikurangi 1 karena index mulai dari 0)
        kategori = KATEGORI_PEMASUKAN[pilih_kat - 1]
        
        # Input jumlah uang
        jumlah = float(input("Masukkan jumlah: Rp "))
        
        # Validasi: jumlah harus lebih dari 0
        if jumlah <= 0:
            print("✗ Jumlah harus lebih dari 0!")
            return
        
        # Input keterangan/deskripsi transaksi
        keterangan = input("Keterangan: ")
        
        # Buat dictionary untuk menyimpan satu transaksi
        # Tambahkan ke list pemasukan
        pemasukan.append({
            'tanggal': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),  # Format: 2025-01-08 14:30:45
            'kategori': kategori,
            'jumlah': jumlah,
            'keterangan': keterangan
        })
        
        # Simpan semua data ke file
        save_data(pemasukan, pengeluaran)
        
        # Tampilkan pesan sukses dengan format ribuan (1000 -> 1,000)
        print(f"\n✓ Pemasukan Rp {jumlah:,.0f} ({kategori}) berhasil ditambahkan!")
    
    except ValueError:
        # Jika user input bukan angka, akan terjadi ValueError
        print("✗ Input tidak valid!")


def tambah_pengeluaran(pemasukan, pengeluaran):
    """
    Fungsi untuk menambahkan transaksi pengeluaran baru
    
    Cara kerja sama persis dengan tambah_pemasukan(),
    hanya berbeda di kategori dan list yang digunakan
    """
    print("\n>>> TAMBAH PENGELUARAN")
    print("-" * 50)
    
    # Tampilkan kategori pengeluaran
    print("\nKategori:")
    for i, kat in enumerate(KATEGORI_PENGELUARAN, 1):
        print(f"{i}. {kat}")
    
    try:
        pilih_kat = int(input("\nPilih kategori (1-6): "))
        
        if pilih_kat < 1 or pilih_kat > len(KATEGORI_PENGELUARAN):
            print("✗ Kategori tidak valid!")
            return
        
        kategori = KATEGORI_PENGELUARAN[pilih_kat - 1]
        
        jumlah = float(input("Masukkan jumlah: Rp "))
        if jumlah <= 0:
            print("✗ Jumlah harus lebih dari 0!")
            return
        
        keterangan = input("Keterangan: ")
        
        # Tambahkan ke list pengeluaran (bukan pemasukan)
        pengeluaran.append({
            'tanggal': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'kategori': kategori,
            'jumlah': jumlah,
            'keterangan': keterangan
        })
        
        save_data(pemasukan, pengeluaran)
        print(f"\n✓ Pengeluaran Rp {jumlah:,.0f} ({kategori}) berhasil ditambahkan!")
    
    except ValueError:
        print("✗ Input tidak valid!")


def lihat_saldo(pemasukan, pengeluaran):
    """
    Fungsi untuk menampilkan laporan keuangan lengkap
    
    Menampilkan:
    1. Total pemasukan
    2. Total pengeluaran
    3. Saldo (pemasukan - pengeluaran)
    4. Jumlah transaksi
    5. Breakdown pengeluaran per kategori
    """
    print("\n>>> LAPORAN KEUANGAN")
    print("-" * 50)
    
    # Hitung total menggunakan fungsi yang sudah dibuat
    total_pemasukan, total_pengeluaran, saldo = hitung_saldo(pemasukan, pengeluaran)
    
    # Tampilkan ringkasan dengan format ribuan
    print(f"\nTotal Pemasukan  : Rp {total_pemasukan:,.0f}")
    print(f"Total Pengeluaran: Rp {total_pengeluaran:,.0f}")
    print(f"Saldo Anda       : Rp {saldo:,.0f}")
    print(f"\nJumlah Transaksi : {len(pemasukan) + len(pengeluaran)}")
    
    # Breakdown pengeluaran per kategori (jika ada pengeluaran)
    if pengeluaran:
        print("\n📊 PENGELUARAN PER KATEGORI:")
        
        # Buat dictionary untuk menyimpan total per kategori
        kat_dict = {}
        
        # Loop semua pengeluaran
        for item in pengeluaran:
            kat = item['kategori']
            # Jika kategori sudah ada, tambahkan jumlahnya
            # Jika belum ada, inisialisasi dengan 0 lalu tambahkan
            kat_dict[kat] = kat_dict.get(kat, 0) + item['jumlah']
        
        # Urutkan berdasarkan total (dari terbesar ke terkecil)
        # sorted() dengan key=lambda untuk sorting berdasarkan value (x[1])
        # reverse=True untuk urutan menurun
        for kat, total in sorted(kat_dict.items(), key=lambda x: x[1], reverse=True):
            # :12 untuk align text, :>12 untuk align kanan
            print(f"   {kat:12} : Rp {total:>12,.0f}")


def lihat_riwayat(pemasukan, pengeluaran):
    """
    Fungsi untuk menampilkan riwayat semua transaksi
    
    Cara kerja:
    1. Gabungkan pemasukan dan pengeluaran jadi satu list
    2. Urutkan berdasarkan tanggal (terbaru di atas)
    3. Tampilkan maksimal 15 transaksi terakhir
    """
    print("\n>>> RIWAYAT TRANSAKSI")
    print("-" * 50)
    
    # Cek apakah ada transaksi
    if not pemasukan and not pengeluaran:
        print("\nBelum ada transaksi.")
        return
    
    # List untuk menampung semua transaksi
    semua_transaksi = []
    
    # Tambahkan semua pemasukan ke list
    for item in pemasukan:
        semua_transaksi.append({
            'tanggal': item['tanggal'],
            'tipe': 'PEMASUKAN',  # Tambahkan tipe untuk membedakan
            'kategori': item['kategori'],
            'jumlah': item['jumlah'],
            'keterangan': item['keterangan']
        })
    
    # Tambahkan semua pengeluaran ke list
    for item in pengeluaran:
        semua_transaksi.append({
            'tanggal': item['tanggal'],
            'tipe': 'PENGELUARAN',
            'kategori': item['kategori'],
            'jumlah': item['jumlah'],
            'keterangan': item['keterangan']
        })
    
    # Urutkan berdasarkan tanggal (terbaru dulu)
    # key=lambda: menentukan field yang digunakan untuk sorting
    # reverse=True: urutan menurun (Z-A, 9-0)
    semua_transaksi.sort(key=lambda x: x['tanggal'], reverse=True)
    
    # Tampilkan maksimal 15 transaksi terakhir
    print("\n15 Transaksi Terakhir:")
    
    # [:15] untuk slice list, ambil 15 item pertama
    # enumerate(..., 1) untuk dapat nomor urut mulai dari 1
    for i, trans in enumerate(semua_transaksi[:15], 1):
        # Pilih icon berdasarkan tipe transaksi
        icon = "📈" if trans['tipe'] == 'PEMASUKAN' else "📉"
        
        # Tampilkan detail transaksi
        print(f"\n{i}. {icon} {trans['tipe']}")
        print(f"   Tanggal  : {trans['tanggal']}")
        print(f"   Kategori : {trans['kategori']}")
        print(f"   Jumlah   : Rp {trans['jumlah']:,.0f}")
        print(f"   Ket      : {trans['keterangan']}")


def cari_transaksi(pemasukan, pengeluaran):
    """
    Fungsi untuk mencari transaksi berdasarkan keyword
    
    Cara kerja:
    1. User input kata kunci
    2. Cari di keterangan dan kategori (case insensitive)
    3. Tampilkan semua transaksi yang cocok
    """
    print("\n>>> CARI TRANSAKSI")
    print("-" * 50)
    
    # Input keyword dan convert ke lowercase untuk pencarian case insensitive
    keyword = input("\nMasukkan kata kunci: ").lower()
    
    # List untuk menyimpan hasil pencarian
    hasil = []
    
    # Cari di pemasukan
    for item in pemasukan:
        # Cek apakah keyword ada di keterangan atau kategori
        # .lower() agar pencarian tidak case sensitive
        if (keyword in item['keterangan'].lower() or 
            keyword in item['kategori'].lower()):
            hasil.append({
                'tanggal': item['tanggal'],
                'tipe': 'PEMASUKAN',
                'kategori': item['kategori'],
                'jumlah': item['jumlah'],
                'keterangan': item['keterangan']
            })
    
    # Cari di pengeluaran (cara sama seperti pemasukan)
    for item in pengeluaran:
        if (keyword in item['keterangan'].lower() or 
            keyword in item['kategori'].lower()):
            hasil.append({
                'tanggal': item['tanggal'],
                'tipe': 'PENGELUARAN',
                'kategori': item['kategori'],
                'jumlah': item['jumlah'],
                'keterangan': item['keterangan']
            })
    
    # Tampilkan hasil pencarian
    if hasil:
        print(f"\n✓ Ditemukan {len(hasil)} transaksi:")
        for i, trans in enumerate(hasil, 1):
            icon = "📈" if trans['tipe'] == 'PEMASUKAN' else "📉"
            print(f"\n{i}. {icon} {trans['tipe']}")
            print(f"   {trans['tanggal']} | {trans['kategori']}")
            print(f"   Rp {trans['jumlah']:,.0f} - {trans['keterangan']}")
    else:
        print("\n✗ Tidak ada transaksi yang sesuai.")


# ============= PROGRAM UTAMA =============
def main():
    """
    Fungsi utama yang menjalankan program
    
    Alur program:
    1. Load data dari file
    2. Tampilkan menu utama (loop)
    3. Proses pilihan user
    4. Ulangi sampai user pilih keluar (0)
    """
    # Load data saat program pertama kali dijalankan
    pemasukan, pengeluaran = load_data()
    
    # Informasi jika berhasil load data
    if pemasukan or pengeluaran:
        print("✓ Data berhasil dimuat dari file!")
    
    # Loop utama program
    while True:
        # Tampilkan header
        tampilkan_header()
        
        # Tampilkan saldo saat ini
        _, _, saldo = hitung_saldo(pemasukan, pengeluaran)
        print(f"  💰 Saldo Saat Ini: Rp {saldo:,.0f}")
        print("="*50)
        
        # Tampilkan menu pilihan
        print("\nMENU:")
        print("1. Tambah Pemasukan")
        print("2. Tambah Pengeluaran")
        print("3. Lihat Laporan Keuangan")
        print("4. Lihat Riwayat Transaksi")
        print("5. Cari Transaksi")
        print("6. Hapus Semua Data")
        print("0. Keluar")
        
        # Input pilihan user
        pilihan = input("\nPilih menu (0-6): ")
        
        # Proses pilihan menggunakan if-elif-else
        if pilihan == "1":
            tambah_pemasukan(pemasukan, pengeluaran)
        
        elif pilihan == "2":
            tambah_pengeluaran(pemasukan, pengeluaran)
        
        elif pilihan == "3":
            lihat_saldo(pemasukan, pengeluaran)
        
        elif pilihan == "4":
            lihat_riwayat(pemasukan, pengeluaran)
        
        elif pilihan == "5":
            cari_transaksi(pemasukan, pengeluaran)
        
        elif pilihan == "6":
            # Hapus semua data dengan konfirmasi
            print("\n⚠️  HAPUS SEMUA DATA")
            konfirmasi = input("Yakin ingin menghapus semua data? (ketik: HAPUS): ")
            
            # Cek konfirmasi harus tepat "HAPUS"
            if konfirmasi == "HAPUS":
                # Reset list menjadi kosong
                pemasukan = []
                pengeluaran = []
                # Save data kosong ke file
                save_data(pemasukan, pengeluaran)
                print("✓ Semua data berhasil dihapus!")
            else:
                print("✗ Penghapusan dibatalkan.")
        
        elif pilihan == "0":
            # Keluar dari program
            print("\n" + "="*50)
            print("  Terima kasih telah menggunakan aplikasi ini!")
            print("  Data Anda sudah tersimpan otomatis.")
            print("="*50 + "\n")
            break  # Keluar dari loop while
        
        else:
            # Jika pilihan tidak valid
            print("\n✗ Menu tidak valid!")
        
        # Tunggu user tekan Enter sebelum kembali ke menu
        input("\n[Tekan Enter untuk kembali ke menu...]")
        # clear_screen()  # Bisa diaktifkan untuk membersihkan layar


# Entry point program
# Program akan mulai dari sini saat file dijalankan
if __name__ == "__main__":
    main()
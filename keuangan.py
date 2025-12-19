# STEP 5: VERSI LENGKAP - Dengan Kategori & Tanggal
# File: keuangan.py

import json
import os
from datetime import datetime

# Nama file untuk menyimpan data
FILE_DATA = "data_keuangan.json"

# Kategori-kategori
KATEGORI_PEMASUKAN = ["Gaji", "Bonus", "Investasi", "Bisnis", "Lainnya"]
KATEGORI_PENGELUARAN = ["Makanan", "Transport", "Belanja", "Tagihan", "Hiburan", "Lainnya"]

# ============= FUNGSI LOAD & SAVE =============
def load_data():
    if os.path.exists(FILE_DATA):
        try:
            with open(FILE_DATA, 'r') as file:
                data = json.load(file)
                return data.get('pemasukan', []), data.get('pengeluaran', [])
        except:
            return [], []
    return [], []

def save_data(pemasukan, pengeluaran):
    data = {
        'pemasukan': pemasukan,
        'pengeluaran': pengeluaran
    }
    with open(FILE_DATA, 'w') as file:
        json.dump(data, file, indent=2)

# ============= FUNGSI TAMPILAN =============
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def tampilkan_header():
    print("\n" + "="*50)
    print("     SISTEM MANAJEMEN KEUANGAN PRIBADI")
    print("="*50)

def hitung_saldo(pemasukan, pengeluaran):
    total_pemasukan = sum(item['jumlah'] for item in pemasukan)
    total_pengeluaran = sum(item['jumlah'] for item in pengeluaran)
    return total_pemasukan, total_pengeluaran, total_pemasukan - total_pengeluaran

# ============= FUNGSI MENU =============
def tambah_pemasukan(pemasukan, pengeluaran):
    print("\n>>> TAMBAH PEMASUKAN")
    print("-" * 50)
    
    # Pilih kategori
    print("\nKategori:")
    for i, kat in enumerate(KATEGORI_PEMASUKAN, 1):
        print(f"{i}. {kat}")
    
    try:
        pilih_kat = int(input("\nPilih kategori (1-5): "))
        if pilih_kat < 1 or pilih_kat > len(KATEGORI_PEMASUKAN):
            print("✗ Kategori tidak valid!")
            return
        
        kategori = KATEGORI_PEMASUKAN[pilih_kat - 1]
        
        # Input jumlah
        jumlah = float(input("Masukkan jumlah: Rp "))
        if jumlah <= 0:
            print("✗ Jumlah harus lebih dari 0!")
            return
        
        # Input keterangan
        keterangan = input("Keterangan: ")
        
        # Simpan data
        pemasukan.append({
            'tanggal': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'kategori': kategori,
            'jumlah': jumlah,
            'keterangan': keterangan
        })
        
        save_data(pemasukan, pengeluaran)
        print(f"\n✓ Pemasukan Rp {jumlah:,.0f} ({kategori}) berhasil ditambahkan!")
    
    except ValueError:
        print("✗ Input tidak valid!")

def tambah_pengeluaran(pemasukan, pengeluaran):
    print("\n>>> TAMBAH PENGELUARAN")
    print("-" * 50)
    
    # Pilih kategori
    print("\nKategori:")
    for i, kat in enumerate(KATEGORI_PENGELUARAN, 1):
        print(f"{i}. {kat}")
    
    try:
        pilih_kat = int(input("\nPilih kategori (1-6): "))
        if pilih_kat < 1 or pilih_kat > len(KATEGORI_PENGELUARAN):
            print("✗ Kategori tidak valid!")
            return
        
        kategori = KATEGORI_PENGELUARAN[pilih_kat - 1]
        
        # Input jumlah
        jumlah = float(input("Masukkan jumlah: Rp "))
        if jumlah <= 0:
            print("✗ Jumlah harus lebih dari 0!")
            return
        
        # Input keterangan
        keterangan = input("Keterangan: ")
        
        # Simpan data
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
    print("\n>>> LAPORAN KEUANGAN")
    print("-" * 50)
    
    total_pemasukan, total_pengeluaran, saldo = hitung_saldo(pemasukan, pengeluaran)
    
    print(f"\nTotal Pemasukan  : Rp {total_pemasukan:,.0f}")
    print(f"Total Pengeluaran: Rp {total_pengeluaran:,.0f}")
    print(f"Saldo Anda       : Rp {saldo:,.0f}")
    print(f"\nJumlah Transaksi : {len(pemasukan) + len(pengeluaran)}")
    
    # Breakdown per kategori
    if pengeluaran:
        print("\n📊 PENGELUARAN PER KATEGORI:")
        kat_dict = {}
        for item in pengeluaran:
            kat = item['kategori']
            kat_dict[kat] = kat_dict.get(kat, 0) + item['jumlah']
        
        for kat, total in sorted(kat_dict.items(), key=lambda x: x[1], reverse=True):
            print(f"   {kat:12} : Rp {total:>12,.0f}")

def lihat_riwayat(pemasukan, pengeluaran):
    print("\n>>> RIWAYAT TRANSAKSI")
    print("-" * 50)
    
    if not pemasukan and not pengeluaran:
        print("\nBelum ada transaksi.")
        return
    
    # Gabungkan semua transaksi
    semua_transaksi = []
    
    for item in pemasukan:
        semua_transaksi.append({
            'tanggal': item['tanggal'],
            'tipe': 'PEMASUKAN',
            'kategori': item['kategori'],
            'jumlah': item['jumlah'],
            'keterangan': item['keterangan']
        })
    
    for item in pengeluaran:
        semua_transaksi.append({
            'tanggal': item['tanggal'],
            'tipe': 'PENGELUARAN',
            'kategori': item['kategori'],
            'jumlah': item['jumlah'],
            'keterangan': item['keterangan']
        })
    
    # Urutkan berdasarkan tanggal (terbaru dulu)
    semua_transaksi.sort(key=lambda x: x['tanggal'], reverse=True)
    
    # Tampilkan (maksimal 15 terakhir)
    print("\n15 Transaksi Terakhir:")
    for i, trans in enumerate(semua_transaksi[:15], 1):
        icon = "📈" if trans['tipe'] == 'PEMASUKAN' else "📉"
        print(f"\n{i}. {icon} {trans['tipe']}")
        print(f"   Tanggal  : {trans['tanggal']}")
        print(f"   Kategori : {trans['kategori']}")
        print(f"   Jumlah   : Rp {trans['jumlah']:,.0f}")
        print(f"   Ket      : {trans['keterangan']}")

def cari_transaksi(pemasukan, pengeluaran):
    print("\n>>> CARI TRANSAKSI")
    print("-" * 50)
    
    keyword = input("\nMasukkan kata kunci: ").lower()
    
    hasil = []
    
    for item in pemasukan:
        if (keyword in item['keterangan'].lower() or 
            keyword in item['kategori'].lower()):
            hasil.append({
                'tanggal': item['tanggal'],
                'tipe': 'PEMASUKAN',
                'kategori': item['kategori'],
                'jumlah': item['jumlah'],
                'keterangan': item['keterangan']
            })
    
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
    # Load data
    pemasukan, pengeluaran = load_data()
    
    if pemasukan or pengeluaran:
        print("✓ Data berhasil dimuat dari file!")
    
    while True:
        tampilkan_header()
        
        # Tampilkan saldo
        _, _, saldo = hitung_saldo(pemasukan, pengeluaran)
        print(f"  💰 Saldo Saat Ini: Rp {saldo:,.0f}")
        print("="*50)
        
        print("\nMENU:")
        print("1. Tambah Pemasukan")
        print("2. Tambah Pengeluaran")
        print("3. Lihat Laporan Keuangan")
        print("4. Lihat Riwayat Transaksi")
        print("5. Cari Transaksi")
        print("6. Hapus Semua Data")
        print("0. Keluar")
        
        pilihan = input("\nPilih menu (0-6): ")
        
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
            print("\n⚠️  HAPUS SEMUA DATA")
            konfirmasi = input("Yakin ingin menghapus semua data? (ketik: HAPUS): ")
            if konfirmasi == "HAPUS":
                pemasukan = []
                pengeluaran = []
                save_data(pemasukan, pengeluaran)
                print("✓ Semua data berhasil dihapus!")
            else:
                print("✗ Penghapusan dibatalkan.")
        
        elif pilihan == "0":
            print("\n" + "="*50)
            print("  Terima kasih telah menggunakan aplikasi ini!")
            print("  Data Anda sudah tersimpan otomatis.")
            print("="*50 + "\n")
            break
        
        else:
            print("\n✗ Menu tidak valid!")
        
        input("\n[Tekan Enter untuk kembali ke menu...]")
        # clear_screen()  # Uncomment jika ingin clear screen

if __name__ == "__main__":
    main() 
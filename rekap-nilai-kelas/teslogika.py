from logika import (
    tambah_mahasiswa,
    urutkan_peringkat,
    hitung_statistik,
    cari_mahasiswa,
    MahasiswaPraktikum,
    validasi_input
)

# Menyiapkan tempat penyimpanan mahasiswa
data_mahasiswa = []

# Menentukan bobot penilaian
bobot = {
    "Tugas": 30,
    "UTS": 30,
    "UAS": 40
}

# Menambahkan mahasiswa pertama
tambah_mahasiswa(
    data_mahasiswa,
    "Syifa",
    {"Tugas": 90, "UTS": 85, "UAS": 95},
    bobot
)

# Menambahkan mahasiswa kedua
tambah_mahasiswa(
    data_mahasiswa,
    "Andi",
    {"Tugas": 70, "UTS": 80, "UAS": 75},
    bobot
)

# Mengurutkan peringkat
hasil = urutkan_peringkat(data_mahasiswa)

print("=== REKAP NILAI MAHASISWA ===")

for mahasiswa in hasil:
    print(
        mahasiswa.peringkat,
        mahasiswa.nama,
        mahasiswa.nilai_akhir,
        mahasiswa.grade,
        mahasiswa.status
    )

# Menampilkan statistik
print("\n=== STATISTIK KELAS ===")
print(hitung_statistik(data_mahasiswa))

# Menguji pencarian
print("\n=== HASIL PENCARIAN ===")

hasil_cari = cari_mahasiswa(data_mahasiswa, "Syifa")

for mahasiswa in hasil_cari:
    print(mahasiswa.nama, mahasiswa.grade)

# Menguji class MahasiswaPraktikum
print("\n=== TES MAHASISWA PRAKTIKUM ===")

praktikan = MahasiswaPraktikum(
    "Budi",
    {"Tugas": 80, "UTS": 85, "UAS": 90},
    bobot
)

praktikan.proses_nilai()

print("Nama:", praktikan.nama)
print("Nilai Akhir:", praktikan.nilai_akhir)
print("Grade:", praktikan.grade)
print("Status:", praktikan.status)


print("\n=== TES MERGE SORT ===")

# Menguji data dengan urutan tidak beraturan
data_uji_urut = [
    data_mahasiswa[1],
    praktikan,
    data_mahasiswa[0]
]

hasil_urut = urutkan_peringkat(data_uji_urut)

for mahasiswa in hasil_urut:
    print(
        mahasiswa.peringkat,
        mahasiswa.nama,
        mahasiswa.nilai_akhir
    )

# Memastikan hasil sudah urut dari terbesar
nilai_terurut = [
    mahasiswa.nilai_akhir
    for mahasiswa in hasil_urut
]

assert nilai_terurut == sorted(nilai_terurut, reverse=True)

print("Pengujian Merge Sort berhasil!")


print("\n=== TES VALIDASI INPUT ===")

bobot_uji = {
    "Tugas": 30,
    "UTS": 30,
    "UAS": 40
}

# Daftar data yang akan diuji
kasus_uji = [
    ("Nama kosong", "", {"Tugas": 80, "UTS": 85, "UAS": 90}, bobot_uji),
    ("Nilai lebih dari 100", "Budi", {"Tugas": 110, "UTS": 85, "UAS": 90}, bobot_uji),
    ("Nilai negatif", "Budi", {"Tugas": -5, "UTS": 85, "UAS": 90}, bobot_uji),
    ("Bobot tidak 100%", "Budi", {"Tugas": 80, "UTS": 85, "UAS": 90},
     {"Tugas": 20, "UTS": 30, "UAS": 40}),
    ("Data valid", "Budi", {"Tugas": 80, "UTS": 85, "UAS": 90}, bobot_uji)
]

for nama_kasus, nama, nilai, bobot in kasus_uji:

    valid, pesan = validasi_input(nama, nilai, bobot)

    print(nama_kasus, ":", pesan)

    if nama_kasus == "Data valid":
        assert valid == True
    else:
        assert valid == False

print("Semua pengujian validasi berhasil!")
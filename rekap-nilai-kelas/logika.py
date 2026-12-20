
# ==========================================
# APLIKASI REKAP NILAI KELAS
# Modul: logika.py
# ==========================================


# 1. FUNGSI VALIDASI INPUT
def validasi_input(nama, nilai, bobot):

    if not isinstance(nama, str) or not nama.strip():
        return False, "Nama mahasiswa harus diisi."

    if not isinstance(nilai, dict) or not isinstance(bobot, dict):
        return False, "Nilai dan bobot harus berbentuk dictionary."

    if not nilai or set(nilai.keys()) != set(bobot.keys()):
        return False, "Komponen nilai dan bobot harus sama."

    for komponen, angka in nilai.items():
        if not isinstance(angka, (int, float)) or isinstance(angka, bool):
            return False, f"Nilai {komponen} harus berupa angka."

        if not 0 <= angka <= 100:
            return False, f"Nilai {komponen} harus berada pada rentang 0-100."

    for komponen, angka in bobot.items():
        if not isinstance(angka, (int, float)) or isinstance(angka, bool):
            return False, f"Bobot {komponen} harus berupa angka."

        if angka < 0:
            return False, f"Bobot {komponen} tidak boleh negatif."

    if abs(sum(bobot.values()) - 100) > 1e-9:
        return False, "Total bobot harus tepat 100%."

    return True, "Data valid."


# 2. FUNGSI KONVERSI GRADE
def konversi_grade(nilai_akhir):

    if not isinstance(nilai_akhir, (int, float)) or isinstance(nilai_akhir, bool):
        raise TypeError("Nilai akhir harus berupa angka.")

    if not 0 <= nilai_akhir <= 100:
        raise ValueError("Nilai akhir harus berada pada rentang 0-100.")

    if nilai_akhir >= 85:
        return "A"
    elif nilai_akhir >= 75:
        return "B"
    elif nilai_akhir >= 65:
        return "C"
    elif nilai_akhir >= 50:
        return "D"
    else:
        return "E"


# 3. FUNGSI PENENTUAN STATUS
def tentukan_status(nilai_akhir):

    if not isinstance(nilai_akhir, (int, float)) or isinstance(nilai_akhir, bool):
        raise TypeError("Nilai akhir harus berupa angka.")

    if not 0 <= nilai_akhir <= 100:
        raise ValueError("Nilai akhir harus berada pada rentang 0-100.")

    if nilai_akhir >= 65:
        return "Lulus"

    return "Remedial"


# 4. CLASS MAHASISWA
class Mahasiswa:

    def __init__(self, nama, nilai, bobot):
        self.nama = nama
        self.nilai = nilai
        self.bobot = bobot
        self.nilai_akhir = 0
        self.grade = ""
        self.status = ""
        self.peringkat = 0

    # Menghitung nilai akhir berbobot
    def hitung_nilai_akhir(self):

        total = 0

        for komponen in self.nilai:
            total += self.nilai[komponen] * self.bobot[komponen]

        self.nilai_akhir = round(total / 100, 2)

        return self.nilai_akhir

    # Menentukan grade
    def tentukan_grade(self):

        self.grade = konversi_grade(self.nilai_akhir)

        return self.grade

    # Menentukan status kelulusan
    def tentukan_status(self):

        self.status = tentukan_status(self.nilai_akhir)

        return self.status

    # Memproses seluruh nilai mahasiswa
    def proses_nilai(self):

        self.hitung_nilai_akhir()
        self.tentukan_grade()
        self.tentukan_status()


#5. FUNGSI MENAMBAHKAN MAHASISWA
def tambah_mahasiswa(data_mahasiswa, nama, nilai, bobot):

    valid, pesan = validasi_input(nama, nilai, bobot)

    if not valid:
        return False, pesan

    # Memeriksa apakah nama mahasiswa sudah terdaftar
    for mahasiswa in data_mahasiswa:
        if mahasiswa.nama.strip().lower() == nama.strip().lower():
            return False, "Nama mahasiswa sudah terdaftar."

    # Membuat objek mahasiswa
    mahasiswa = Mahasiswa(nama.strip(), nilai.copy(), bobot.copy())

    # Mengolah nilai mahasiswa
    mahasiswa.proses_nilai()

    # Menyimpan objek ke dalam list
    data_mahasiswa.append(mahasiswa)

    return True, "Data mahasiswa berhasil ditambahkan."



# 6. FUNGSI MERGE SORT REKURSIF

def merge_sort(data_mahasiswa):

    # Kondisi dasar rekursi:
    # Jika data hanya 0 atau 1, tidak perlu diurutkan.
    if len(data_mahasiswa) <= 1:
        return data_mahasiswa.copy()

    # Membagi data menjadi dua bagian
    tengah = len(data_mahasiswa) // 2

    bagian_kiri = merge_sort(data_mahasiswa[:tengah])
    bagian_kanan = merge_sort(data_mahasiswa[tengah:])

    # Menggabungkan dua bagian yang sudah terurut
    hasil = []

    i = 0
    j = 0

    while i < len(bagian_kiri) and j < len(bagian_kanan):

        if bagian_kiri[i].nilai_akhir >= bagian_kanan[j].nilai_akhir:
            hasil.append(bagian_kiri[i])
            i += 1
        else:
            hasil.append(bagian_kanan[j])
            j += 1

    # Memasukkan sisa data bagian kiri
    hasil.extend(bagian_kiri[i:])

    # Memasukkan sisa data bagian kanan
    hasil.extend(bagian_kanan[j:])

    return hasil


# Fungsi mengurutkan peringkat mahasiswa
def urutkan_peringkat(data_mahasiswa):

    hasil_urut = merge_sort(data_mahasiswa)

    # Memberikan nomor peringkat
    for nomor, mahasiswa in enumerate(hasil_urut, start=1):
        mahasiswa.peringkat = nomor

    return hasil_urut


# 7. FUNGSI STATISTIK KELAS
def hitung_statistik(data_mahasiswa):

    if not data_mahasiswa:
        return {}

    total_nilai = 0
    nilai_tertinggi = data_mahasiswa[0].nilai_akhir
    nilai_terendah = data_mahasiswa[0].nilai_akhir
    jumlah_lulus = 0

    jumlah_grade = {
        "A": 0,
        "B": 0,
        "C": 0,
        "D": 0,
        "E": 0
    }

    for mahasiswa in data_mahasiswa:

        total_nilai += mahasiswa.nilai_akhir

        if mahasiswa.nilai_akhir > nilai_tertinggi:
            nilai_tertinggi = mahasiswa.nilai_akhir

        if mahasiswa.nilai_akhir < nilai_terendah:
            nilai_terendah = mahasiswa.nilai_akhir

        if mahasiswa.status == "Lulus":
            jumlah_lulus += 1

        jumlah_grade[mahasiswa.grade] += 1

    total_mahasiswa = len(data_mahasiswa)

    rata_rata = round(total_nilai / total_mahasiswa, 2)

    persentase_lulus = round(
        jumlah_lulus / total_mahasiswa * 100, 2
    )

    return {
        "total_mahasiswa": total_mahasiswa,
        "rata_rata": rata_rata,
        "nilai_tertinggi": nilai_tertinggi,
        "nilai_terendah": nilai_terendah,
        "jumlah_lulus": jumlah_lulus,
        "persentase_lulus": persentase_lulus,
        "jumlah_grade": jumlah_grade
    }


# 8. FUNGSI PENCARIAN MAHASISWA
def cari_mahasiswa(data_mahasiswa, kata_kunci):

    hasil = []
    kata_kunci = kata_kunci.lower().strip()

    for mahasiswa in data_mahasiswa:

        if (
            kata_kunci in mahasiswa.nama.lower()
            or kata_kunci == mahasiswa.grade.lower()
        ):
            hasil.append(mahasiswa)

    return hasil


# 9. CLASS MAHASISWA PRAKTIKUM
class MahasiswaPraktikum(Mahasiswa):
    """
    Class turunan dari Mahasiswa.
    Mewarisi atribut dan method dari class Mahasiswa.
    """
    pass


import streamlit as st

from logika import (
    tambah_mahasiswa,
    hitung_statistik,
    urutkan_peringkat,
    cari_mahasiswa
)

st.set_page_config(
    page_title="Aplikasi Rekap Nilai Kelas",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Aplikasi Rekap Nilai Kelas")
st.write("Aplikasi untuk mengelola dan merekap nilai mahasiswa.")

bobot = {
    "Tugas": 30,
    "UTS": 30,
    "UAS": 40
}

if "data_mahasiswa" not in st.session_state:
    st.session_state.data_mahasiswa = []

if "mahasiswa_terakhir" not in st.session_state:
    st.session_state.mahasiswa_terakhir = None



st.header("1. Input Data Mahasiswa")

with st.form("form_mahasiswa"):

    nama = st.text_input("Nama Mahasiswa")

    col1, col2, col3 = st.columns(3)

    with col1:
        tugas = st.number_input(
            "Nilai Tugas",
            min_value=0,
            max_value=100,
            value=0
        )

    with col2:
        uts = st.number_input(
            "Nilai UTS",
            min_value=0,
            max_value=100,
            value=0
        )

    with col3:
        uas = st.number_input(
            "Nilai UAS",
            min_value=0,
            max_value=100,
            value=0
        )

    tombol_simpan = st.form_submit_button(
        "Simpan Data Mahasiswa"
    )

    if tombol_simpan:

        nilai = {
            "Tugas": tugas,
            "UTS": uts,
            "UAS": uas
        }

        berhasil, pesan = tambah_mahasiswa(
            st.session_state.data_mahasiswa,
            nama,
            nilai,
            bobot
        )

        if berhasil:
            st.success(pesan)

            st.session_state.mahasiswa_terakhir = (
                st.session_state.data_mahasiswa[-1]
            )

        else:
            st.error(pesan)



st.header("2. Hasil Nilai Mahasiswa")

mahasiswa = st.session_state.mahasiswa_terakhir

if mahasiswa is not None:

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Nilai Akhir",
        mahasiswa.nilai_akhir
    )

    col2.metric(
        "Grade",
        mahasiswa.grade
    )

    col3.metric(
        "Status",
        mahasiswa.status
    )

else:
    st.info("Belum ada mahasiswa yang ditambahkan.")



def tampilkan_rekap(data_mahasiswa):

    if not data_mahasiswa:
        st.info("Belum ada data mahasiswa.")
        return

    hasil = urutkan_peringkat(data_mahasiswa)

    tabel = []

    for mahasiswa in hasil:

        tabel.append({
            "Peringkat": mahasiswa.peringkat,
            "Nama": mahasiswa.nama,
            "Tugas": mahasiswa.nilai["Tugas"],
            "UTS": mahasiswa.nilai["UTS"],
            "UAS": mahasiswa.nilai["UAS"],
            "Nilai Akhir": mahasiswa.nilai_akhir,
            "Grade": mahasiswa.grade,
            "Status": mahasiswa.status
        })

    st.dataframe(
        tabel,
        use_container_width=True,
        hide_index=True
    )



st.header("3. Rekap Seluruh Mahasiswa")

tampilkan_rekap(st.session_state.data_mahasiswa)



st.header("4. Statistik Kelas")

statistik = hitung_statistik(
    st.session_state.data_mahasiswa
)

if statistik:

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Mahasiswa",
        statistik["total_mahasiswa"]
    )

    col2.metric(
        "Rata-rata Nilai",
        statistik["rata_rata"]
    )

    col3.metric(
        "Nilai Tertinggi",
        statistik["nilai_tertinggi"]
    )

    col4, col5, col6 = st.columns(3)

    col4.metric(
        "Nilai Terendah",
        statistik["nilai_terendah"]
    )

    col5.metric(
        "Jumlah Lulus",
        statistik["jumlah_lulus"]
    )

    col6.metric(
        "Persentase Lulus",
        f'{statistik["persentase_lulus"]}%'
    )

    st.subheader("Jumlah Grade Mahasiswa")

    st.bar_chart(statistik["jumlah_grade"])

else:
    st.info("Statistik akan muncul setelah ada data mahasiswa.")



st.header("5. Peringkat Mahasiswa")

if st.session_state.data_mahasiswa:

    peringkat = urutkan_peringkat(
        st.session_state.data_mahasiswa
    )

    for mahasiswa in peringkat:

        st.write(
            f"**Peringkat {mahasiswa.peringkat}:** "
            f"{mahasiswa.nama} - "
            f"Nilai {mahasiswa.nilai_akhir}"
        )

else:
    st.info("Belum ada peringkat mahasiswa.")



st.header("6. Cari Mahasiswa")

kata_kunci = st.text_input(
    "Masukkan nama atau grade mahasiswa"
)

if kata_kunci:

    hasil_cari = cari_mahasiswa(
        st.session_state.data_mahasiswa,
        kata_kunci
    )

    if hasil_cari:

        st.success(
            f"Ditemukan {len(hasil_cari)} mahasiswa."
        )

        for mahasiswa in hasil_cari:

            st.write(
                f"Nama: {mahasiswa.nama} | "
                f"Nilai: {mahasiswa.nilai_akhir} | "
                f"Grade: {mahasiswa.grade} | "
                f"Status: {mahasiswa.status}"
            )

    else:
        st.warning("Mahasiswa tidak ditemukan.")

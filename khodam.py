import streamlit as st
import random as rd

# ========================================
# SETUP HALAMAN
# ========================================
st.set_page_config(page_title="🔮 Cek Khodam Terpercaya", page_icon="🧞‍♂️")
st.title("🔮 Cek Khodam Kamu")
st.markdown("Masukkan namamu, lalu klik tombol untuk melihat khodammu!")

# ========================================
# DATA KHODAM
# ========================================
daftar_khodam = [
    "Penunggu Gazpan",
    "Piscok Warmer",
    "Sop Buah Wiscar Dalam",
    "Sabun colek sunda",
    "Penguasa Saintek Luar",
    "Penjaga Gerlam",
    "Kopi Pesawat Api",
    "Indomie Goreng Nyemek",
    "Marta Sang Legenda",
    "Demit Mio Anggora",
]

deskripsi_khodam = {
    "Penunggu Gazpan": "Sering muncul sebelum 30 menit kelas dimulai.",
    "Piscok Warmer": "Khodam berbentuk Pisang Coklat, kecil namun dingin.",
    "Sop Buah Wiscar Dalam": "Selalu terlihat segar slurp.",
    "Sabun colek sunda": "Sering berbicara 'aing maung'",
    "Penguasa Saintek Luar": "Seram dan kehidupannya gelap namun mematikan.",
    "Penjaga Gerlam": "Berbentuk tunggu kiris dan penyabar.",
    "Kopi Pesawat Api": "Selalu semangat pagi, kalo udah sore lemas",
    "Khodam Kopi Tubruk": "Selalu semangat pagi, tapi lemes setelah jam 3 sore.",
    "Indomie Goreng Nyemek": "Selalu lemah, letih, lesu, lunglay seperti tekstur mie.",
    "Marta Sang Legenda": "Memiliki 12 bentuk, habitat di tempat sampah namun sadis dan kuat.",
    "Demit Mio Anggora": "Si gondrong  yang lincah di bunderan rektorat.",
}

# ========================================
# INPUT & PROSES
# ========================================
nama = st.text_input("Nama Kamu:", placeholder="Contoh: Roby Hijau")

if st.button("🔮 Cek Khodam Saya!"):
    if not nama.strip():
        st.warning("⚠️ Masukkan nama dulu ya!")
    else:
        # Acak khodam berdasarkan nama (biar konsisten per nama)
        rd.seed(hash(nama))  # seed berdasarkan hash nama → hasil sama untuk nama yang sama
        khodam_dipilih = rd.choice(daftar_khodam)
        deskripsi = deskripsi_khodam[khodam_dipilih]

        st.success(f"✨ Khodam milik **{nama}** adalah:")
        st.info(f"**{khodam_dipilih}**")
        st.write(f"_Deskripsi: {deskripsi}_")

        # Opsional: Simpan ke file
        data_simpan = f"Nama: {nama}\nKhodam: {khodam_dipilih}\nDeskripsi: {deskripsi}\n{'='*40}\n"
        
        st.download_button(
            label="💾 Unduh Hasil Cek Khodam (.txt)",
            data=data_simpan,
            file_name=f"khodam_{nama.replace(' ', '_')}.txt",
            mime="text/plain"
        )

# ========================================
# FOOTER
# ========================================
st.markdown("---")
st.caption("Dibuat oleh: Saskia Juliana Hidayat | NIM: 240310250010 | Mata Kuliah: Pemrograman Komputer")
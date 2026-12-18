import streamlit as st

st.set_page_config(page_title="Description Generator Arsip", page_icon="📝", layout="wide")
st.title("📝 Description Generator Arsip")
st.caption("Buat beberapa deskripsi arsip dengan format SPM/SP2D atau Surat Setoran Pajak (SSP).")

SPM_DEFAULTS = {
    "nomor_spm": "", "tanggal_spm": "", "nomor_sp2d": "", "tanggal_sp2d": "",
    "mak": "", "jenis_pembayaran": "belanja barang", "nomor_sk": "",
    "tanggal_sk": "", "nomor_spp": "", "nominal": "",
    "atas_nama": "Pegawai Badan Pusat Statistik Kota Madiun", "nama_bpp": ""
}
SSP_DEFAULTS = {
    "ssp_atas_nama": "", "ssp_pembayaran": "", "ssp_atas": "", "ssp_nominal": ""
}

if "form_ids" not in st.session_state:
    st.session_state.form_ids = [1]
if "next_form_id" not in st.session_state:
    st.session_state.next_form_id = 2
if "descriptions" not in st.session_state:
    st.session_state.descriptions = {}


def make_spm_description(v):
    return (
        f"Surat Perintah Membayar (SPM) Nomor : {v['nomor_spm']} "
        f"Tanggal {v['tanggal_spm']} dengan Surat Perintah Pencairan Dana (SP2D) "
        f"Nomor : {v['nomor_sp2d']} Tanggal {v['tanggal_sp2d']} dengan MAK {v['mak']}, "
        f"untuk Pembayaran {v['jenis_pembayaran']} berdasarkan surat keputusan nomor "
        f"{v['nomor_sk']} tanggal {v['tanggal_sk']}, dll sesuai Surat Permintaan "
        f"Pembayaran (SPP) nomor {v['nomor_spp']} dengan rincian sbb : "
        f"Sebesar {v['nominal']} Atas Nama : {v['atas_nama']}, "
        f"Bendahara Pengeluaran Pembantu (BPP) : {v['nama_bpp']}."
    )


def make_ssp_description(v):
    return (
        f"Surat Setoran Pajak atas nama {v['ssp_atas_nama']} "
        f"untuk pembayaran {v['ssp_pembayaran']} atas {v['ssp_atas']} "
        f"sebesar {v['ssp_nominal']}."
    )


def field_key(form_id, field):
    return f"form_{form_id}_{field}"


def ensure_defaults(form_id, defaults):
    for field, default in defaults.items():
        st.session_state.setdefault(field_key(form_id, field), default)


def read_values(form_id, defaults):
    return {
        field: str(st.session_state.get(field_key(form_id, field), default)).strip()
        for field, default in defaults.items()
    }


def render_form(form_id):
    st.markdown(f"### Deskripsi #{form_id}")
    selected_format = st.selectbox(
        "Pilih format deskripsi",
        ["SPM / SP2D", "Surat Setoran Pajak (SSP)"],
        key=field_key(form_id, "format"),
    )

    if selected_format == "SPM / SP2D":
        ensure_defaults(form_id, SPM_DEFAULTS)
        with st.form(f"spm_form_{form_id}"):
            left, right = st.columns(2)
            with left:
                st.text_input("Nomor SPM", key=field_key(form_id, "nomor_spm"), placeholder="00043/019550/2017")
                st.text_input("Tanggal SPM", key=field_key(form_id, "tanggal_spm"), placeholder="02/05/2017")
                st.text_input("Nomor SP2D", key=field_key(form_id, "nomor_sp2d"), placeholder="170331301006746")
                st.text_input("Tanggal SP2D", key=field_key(form_id, "tanggal_sp2d"), placeholder="02/05/2017")
                st.text_input("MAK", key=field_key(form_id, "mak"), placeholder="2886.994.521115")
                st.text_input("Jenis pembayaran", key=field_key(form_id, "jenis_pembayaran"))
            with right:
                st.text_input("Nomor surat keputusan", key=field_key(form_id, "nomor_sk"), placeholder="016/PA/3577/01/2017")
                st.text_input("Tanggal surat keputusan", key=field_key(form_id, "tanggal_sk"), placeholder="20 Januari 2017")
                st.text_input("Nomor SPP", key=field_key(form_id, "nomor_spp"), placeholder="00043")
                st.text_input("Nominal pembayaran", key=field_key(form_id, "nominal"), placeholder="Rp. 5.160.000,-")
                st.text_input("Atas nama", key=field_key(form_id, "atas_nama"))
                st.text_input("Nama BPP", key=field_key(form_id, "nama_bpp"), placeholder="Gunawan Candra")
            submitted = st.form_submit_button(
                f"✨ Generate Deskripsi #{form_id}", type="primary", use_container_width=True
            )

        if submitted:
            values = read_values(form_id, SPM_DEFAULTS)
            missing = [name for name, value in values.items() if not value]
            if missing:
                st.error(f"Deskripsi #{form_id}: masih ada input yang kosong.")
            else:
                st.session_state.descriptions[form_id] = make_spm_description(values)
                st.success(f"Deskripsi #{form_id} berhasil dibuat.")

    else:
        ensure_defaults(form_id, SSP_DEFAULTS)
        with st.form(f"ssp_form_{form_id}"):
            st.text_input("Atas nama", key=field_key(form_id, "ssp_atas_nama"), placeholder="Nama wajib pajak")
            st.text_input("Untuk pembayaran", key=field_key(form_id, "ssp_pembayaran"), placeholder="Jenis pajak / masa pajak")
            st.text_input("Atas", key=field_key(form_id, "ssp_atas"), placeholder="Objek atau keterangan pembayaran")
            st.text_input("Sebesar", key=field_key(form_id, "ssp_nominal"), placeholder="Rp. 1.000.000,-")
            submitted = st.form_submit_button(
                f"✨ Generate Deskripsi #{form_id}", type="primary", use_container_width=True
            )

        if submitted:
            values = read_values(form_id, SSP_DEFAULTS)
            missing = [name for name, value in values.items() if not value]
            if missing:
                st.error(f"Deskripsi #{form_id}: masih ada input yang kosong.")
            else:
                st.session_state.descriptions[form_id] = make_ssp_description(values)
                st.success(f"Deskripsi #{form_id} berhasil dibuat.")


st.markdown("Tambahkan form baru untuk membuat deskripsi arsip berikutnya. Setiap form bisa memilih format yang berbeda.")
if st.button("➕ Tambah Deskripsi / Form Baru", type="primary"):
    new_id = st.session_state.next_form_id
    st.session_state.form_ids.append(new_id)
    st.session_state.next_form_id += 1
    st.rerun()

for form_id in list(st.session_state.form_ids):
    with st.container(border=True):
        render_form(form_id)
        if len(st.session_state.form_ids) > 1:
            if st.button(f"🗑️ Hapus form #{form_id}", key=f"remove_form_{form_id}"):
                st.session_state.form_ids.remove(form_id)
                st.session_state.descriptions.pop(form_id, None)
                st.rerun()

st.divider()
st.subheader("Hasil deskripsi")
if not st.session_state.descriptions:
    st.info("Belum ada hasil. Isi salah satu form, lalu klik Generate.")
else:
    ordered_results = [
        (fid, st.session_state.descriptions[fid])
        for fid in st.session_state.form_ids
        if fid in st.session_state.descriptions
    ]
    for fid, description in ordered_results:
        with st.expander(f"Hasil Deskripsi #{fid}", expanded=True):
            st.code(description, language=None)

    all_text = "\n\n".join(description for _, description in ordered_results)
    st.markdown("### Semua deskripsi")
    st.caption("Klik ikon copy di pojok kotak untuk menyalin semua deskripsi sekaligus.")
    st.code(all_text, language=None)
    st.download_button(
        "⬇️ Download semua deskripsi (.txt)",
        data=all_text.encode("utf-8-sig"),
        file_name="deskripsi_arsip.txt",
        mime="text/plain",
        use_container_width=True,
    )
    if st.button("Hapus semua hasil generate"):
        st.session_state.descriptions = {}
        st.rerun()

st.caption("Format tersedia: SPM/SP2D dan Surat Setoran Pajak (SSP). Setiap form dapat menggunakan format berbeda.")

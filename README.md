# Description Generator Arsip

Aplikasi Streamlit untuk membuat deskripsi arsip SPM/SP2D secara manual.

## Menjalankan di Windows (PowerShell)

Masuk ke folder project, lalu:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Jika PowerShell memblokir aktivasi virtual environment:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

Buka alamat yang muncul di terminal, biasanya `http://localhost:8501`.

## Fitur
- Input nomor dan tanggal SPM/SP2D.
- Input MAK, nomor/tanggal SK, nomor SPP, nominal, atas nama, dan BPP.
- Generate deskripsi sesuai template.
- Menyimpan beberapa deskripsi dalam satu sesi.
- Copy satu deskripsi atau semua deskripsi melalui tombol copy pada kotak teks.
- Download semua hasil sebagai `.txt`.

Output hanya berupa teks deskripsi, agar bisa ditempel ke kolom JENIS ARSIP di Excel.

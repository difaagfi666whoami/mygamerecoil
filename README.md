# 🎯 MyGameRecoil — No-Recoil Script for PUBG-like Games

MyGameRecoil adalah skrip Python dengan panel GUI untuk mengatur kompensasi gerakan mouse pada game yang memiliki mekanik firing mirip PUBG. Profil bawaan mencakup Beryl M762, M416, AKM, dan Custom; kalibrasi awal ditujukan untuk 800 DPI, ADS 35, dan VertSens 1.00–1.02.

> **Gunakan hanya di lingkungan offline, privat, atau pengujian yang secara jelas mengizinkan skrip input.** Penggunaan di match publik dapat melanggar aturan game dan berisiko menyebabkan sanksi akun. Skrip ini tidak mendeteksi jendela game: saat aktif, gerakan mouse dapat terjadi di aplikasi lain juga. Matikan dengan F8 sebelum berpindah aplikasi.

## Fitur

- Panel kontrol GUI berbasis `tkinter` dengan slider untuk tuning.
- Empat profil senjata dan pergantian cepat dengan F1–F4.
- Pengaturan ramp-up, decay, kekuatan vertikal/horizontal, dan durasi.
- Penyimpanan perubahan profil melalui F9 ke `profiles.json`.
- Kalibrasi bawaan untuk 800 DPI / ADS 35 / VertSens 1.00–1.02.

## Persyaratan

- Python 3.9 atau lebih baru.
- Windows, macOS, atau Linux dengan desktop GUI.
- Mouse dan izin OS yang diperlukan untuk membaca input keyboard/mouse.
- `tkinter` tersedia di instalasi Python. Di Ubuntu/Debian, paketnya dapat dipasang dengan `sudo apt install python3-tk`.

## Instalasi

### Jika memakai Windows: pasang Python terlebih dahulu

Kalau Python belum ada di komputer:

1. Buka halaman resmi [Python untuk Windows](https://www.python.org/downloads/windows/) atau cari **Python** di Microsoft Store.
2. Dari python.org, unduh dan jalankan **Python install manager**, lalu pilih **Install**. Lewat Microsoft Store, pilih **Install** pada halaman Python install manager.
3. Setelah selesai, buka Command Prompt baru. Klik Start, ketik `cmd`, lalu tekan Enter.
4. Ketik perintah berikut untuk memastikan Python tersedia:

   ```bat
   python --version
   ```

   Jika pengelola Python meminta memasang runtime saat pertama kali dijalankan, setujui pemasangannya. Setelah selesai, ulangi perintah di atas. Pastikan versi yang muncul adalah Python 3.9 atau lebih baru.

5. Jika muncul pesan bahwa `python` tidak dikenali, lihat [panduan resmi pemecahan masalah Windows](https://docs.python.org/3/using/windows.html#troubleshooting) atau tutup dan buka kembali Command Prompt setelah instalasi.

Panduan ini menggunakan perintah `python` di Command Prompt. Jika komputer kamu hanya mengenali launcher lama `py`, kamu bisa mengganti `python` dengan `py` pada perintah Windows di bawah.

### 1. Unduh repository

Cara paling mudah: buka [repository MyGameRecoil](https://github.com/difaagfi666whoami/mygamerecoil), pilih **Code → Download ZIP**, lalu ekstrak arsipnya. Atau gunakan Git:

```bash
git clone https://github.com/difaagfi666whoami/mygamerecoil.git
cd mygamerecoil
```

Jika mengunduh ZIP, buka folder hasil ekstrak yang berisi `requirements.txt` dan `no_recoil.py`. Di Windows, klik address bar File Explorer, ketik `cmd`, lalu tekan Enter untuk membuka Command Prompt langsung di folder tersebut. Di macOS/Linux, buka Terminal lalu masuk ke folder proyek dengan `cd`.

### 2. Pasang dependency

Jalankan perintah yang sesuai dengan sistem operasi:

| Sistem | Perintah |
| --- | --- |
| Windows | `python -m pip install -r requirements.txt` |
| macOS | `python3 -m pip install -r requirements.txt` |
| Linux | `python3 -m pip install -r requirements.txt` |

Di macOS/Linux, gunakan `python3`.

## Menjalankan

Dari folder repository yang sama, jalankan:

| Sistem | Perintah |
| --- | --- |
| Windows | `python no_recoil.py` |
| macOS | `python3 no_recoil.py` |
| Linux | `python3 no_recoil.py` |

Panel **NO-RECOIL PANEL** akan terbuka dengan status awal **OFF**. Biarkan panel tetap terbuka selama skrip berjalan; menutup panel akan menghentikannya. Profil dimuat dari `profiles.json` di folder kerja saat ini.

## Cara menggunakan panel

1. Pastikan kamu berada di lingkungan pengujian yang mengizinkan skrip input.
2. Pilih profil dari daftar di panel, atau tekan F1–F4.
3. Tekan F8 untuk mengaktifkan atau menonaktifkan skrip. Status panel menunjukkan ON/OFF.
4. Saat pengujian, tahan klik kiri untuk menjalankan kompensasi; lepaskan klik untuk menghentikannya.
5. Ubah slider untuk menyesuaikan parameter. Tekan F9 atau klik **Save Profile** untuk menyimpan perubahan ke `profiles.json`.
6. Tekan F8 untuk OFF sebelum alt-tab atau menggunakan aplikasi lain, lalu tekan F10 untuk keluar.

Skrip tidak memiliki deteksi jendela aktif. Karena itu, saat ON, tahan klik kiri di aplikasi mana pun dapat memicu gerakan mouse. Selalu matikan F8 sebelum berpindah aplikasi.

## Hotkeys

| Tombol | Aksi |
| --- | --- |
| F8 | Toggle skrip ON/OFF |
| F1 | Pilih profil Beryl M762 |
| F2 | Pilih profil M416 |
| F3 | Pilih profil AKM |
| F4 | Pilih profil Custom |
| F9 | Simpan pengaturan profil aktif |
| F10 | Keluar |

Kamu juga bisa memilih profil dan mengaktifkan skrip dari panel GUI.

## Profil dan nilai bawaan

| Profil | Vertical Strength | Horizontal Strength | Tick rate | Ramp-up ticks | Decay ticks | Decay factor | Durasi maks. | Hotkey |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Beryl M762 | 8 | 1 | 0.01 s | 7 | 40 | 0.65 | 4.0 s | F1 |
| M416 | 5 | 1 | 0.01 s | 5 | 35 | 0.70 | 4.0 s | F2 |
| AKM | 9 | 2 | 0.01 s | 8 | 45 | 0.60 | 4.0 s | F3 |
| Custom | 6 | 0 | 0.01 s | 5 | 35 | 0.70 | 4.0 s | F4 |

Nilai ini hanya titik awal. Hasil dapat berbeda bergantung pada pengaturan dan lingkungan pengujian. Ubah slider sedikit demi sedikit, lalu simpan dengan F9 jika ingin mempertahankan perubahan.

## Troubleshooting

| Masalah | Yang bisa dicoba |
| --- | --- |
| `python` atau `pip` tidak ditemukan | Windows: buka Command Prompt baru dan cek alias Python atau gunakan `py` jika tersedia; macOS/Linux: gunakan `python3 -m pip`. Pastikan Python 3.9+ terpasang. |
| `No module named 'pynput'` | Dari folder proyek, jalankan kembali perintah instalasi dependency di atas. |
| `No module named 'tkinter'` | Linux: pasang paket `python3-tk` melalui pengelola paket distro. Pada OS lain, gunakan instalasi Python yang menyertakan Tcl/Tk. |
| Panel GUI tidak muncul | Pastikan kamu menjalankan skrip dari sesi desktop, bukan terminal tanpa GUI. |
| Input keyboard/mouse tidak terdeteksi | Periksa izin aksesibilitas/input untuk aplikasi terminal atau Python di pengaturan OS. |
| Mouse bergerak di aplikasi lain | Tekan F8 untuk OFF sebelum alt-tab. Skrip tidak membatasi input pada jendela tertentu. |
| Profil tidak tersimpan | Pastikan folder proyek dapat ditulis, lalu simpan dengan F9 atau tombol **Save Profile**. |

## Disclaimer

Proyek ini ditujukan untuk edukasi dan pengujian di lingkungan yang mengizinkan penggunaan skrip input. Penggunaan pada game atau layanan online dapat melanggar ketentuan layanan dan berisiko menyebabkan sanksi akun. Gunakan dengan risiko sendiri. Penulis tidak bertanggung jawab atas penyalahgunaan.

## License

MIT. Lihat [LICENSE](LICENSE).

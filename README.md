# 🎯 MyGameRecoil — No-Recoil Script for PUBG-like Games

Script no-recoil untuk game dengan mekanik firing mirip PUBG, khususnya Beryl M762 dan M416. Panel kontrol menyediakan pengaturan profil dan nilai secara langsung.

## Fitur

- Panel kontrol GUI berbasis `tkinter` dengan slider.
- Profil multi-senjata: Beryl M762, M416, AKM, dan Custom.
- Pergantian profil melalui hotkey F1–F4.
- Simulasi ramp-up dan decay selama firing.
- Kalibrasi default untuk 800 DPI / ADS 35 / VertSens 1.00–1.02.

## Instalasi

Pastikan Python 3.9+ tersedia, lalu jalankan:

```bash
pip install -r requirements.txt
```

`tkinter` biasanya disertakan bersama Python. Pada beberapa distribusi Linux, instal paket `python3-tk` jika diperlukan.

## Menjalankan

```bash
python no_recoil.py
```

## Hotkeys

| Tombol | Aksi |
| --- | --- |
| F8 | Toggle script ON/OFF |
| F1 | Pilih profil Beryl M762 |
| F2 | Pilih profil M416 |
| F3 | Pilih profil AKM |
| F4 | Pilih profil Custom |
| F9 | Simpan pengaturan ke profil aktif |
| F10 | Keluar |

## Kalibrasi Default

| Profil | Vertical | Horizontal | Tick rate | Ramp-up ticks | Decay ticks | Decay factor | Durasi maks. | Hotkey |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Beryl M762 | 8 | 1 | 0.01 s | 7 | 40 | 0.65 | 4.0 s | F1 |
| M416 | 5 | 1 | 0.01 s | 5 | 35 | 0.70 | 4.0 s | F2 |
| AKM | 9 | 2 | 0.01 s | 8 | 45 | 0.60 | 4.0 s | F3 |
| Custom | 6 | 0 | 0.01 s | 5 | 35 | 0.70 | 4.0 s | F4 |

## Tuning Cepat

| Gejala | Fix |
| --- | --- |
| Tarikan vertikal terlalu kuat | Turunkan `Vertical Strength` sedikit demi sedikit. |
| Tarikan vertikal kurang terasa | Naikkan `Vertical Strength` secara bertahap. |
| Gerakan horizontal tidak sesuai | Sesuaikan `Horizontal Strength` atau edit `horizontal_pattern` pada profil. |
| Respons terasa terlalu cepat atau patah-patah | Sesuaikan `Tick Rate` dan lakukan pengujian bertahap. |
| Pengaturan kembali setelah program dibuka ulang | Tekan F9 atau tombol **Save Profile** untuk menyimpan profil. |

## Disclaimer

Untuk edukasi dan pengujian di lingkungan yang mengizinkan penggunaan script. Penggunaan dapat melanggar aturan game atau layanan terkait; gunakan dengan risiko sendiri. Penulis tidak bertanggung jawab atas penyalahgunaan.

## License

MIT. Lihat file [LICENSE](LICENSE).

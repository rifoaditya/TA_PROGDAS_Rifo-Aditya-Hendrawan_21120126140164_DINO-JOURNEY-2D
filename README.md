# Dino Journey 2D — Wild West Frontier

Versi redesign dengan karakter dino koboi, visual gurun senja, kota koboi, mesa, kaktus, pagar, saloon dan HUD bergaya konsol retro.

## Menjalankan di Windows / VS Code

```powershell
python -m venv .venv
.venv\\Scripts\\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

Jika PowerShell memblokir aktivasi, jalankan sekali:
```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned -Force
```

Alternatif tanpa aktivasi: ` .venv\\Scripts\\python.exe -m pip install -r requirements.txt ` lalu ` .venv\\Scripts\\python.exe main.py `.

## Kontrol
- ENTER: mulai / ulangi
- SPACE / W / UP: lompat
- DOWN / S: slide
- P: pause / lanjut
- ESC: menu

## Fitur
Endless runner, tiga jenis rintangan, koin, skor jarak, tiga nyawa, tingkat kecepatan bertahap, efek debu, parallax, dan penyimpanan high score di `save.json`.

Aset karakter disimpan di `assets/`. `visual_reference.png` adalah gambar referensi arah seni, bukan latar gameplay.


## Struktur modular
- `main.py`: titik masuk program.
- `game.py`: loop dan aturan gameplay.
- `settings.py`: konfigurasi Pygame, layar, font, dan helper gambar.
- `player/dino.py`: sprite, animasi, dan gambar Dino.
- `world/background.py`: latar Wild West, cuaca, dan siklus siang-malam.
- `entities/obstacles.py`: gambar rintangan.
- `entities/coins.py`: gambar koin.
- `ui/`: menu, HUD, pause, dan game over.
- `audio/sound_manager.py`: musik dan efek suara.
- `core/save_system.py`: penyimpanan high score.

Letakkan gambar Dino (`dino_0.png` sampai `dino_5.png`) di folder `assets/`.
Letakkan audio WAV di `assets/audio/` jika tersedia. Audio bersifat opsional.
Jalankan dari folder proyek dengan `python main.py`.

## Jika muncul error di PowerShell
Jangan mengetik atau menempelkan baris traceback seperti `NameError: name 'state' is not defined` ke PowerShell. Itu adalah pesan laporan error, bukan perintah. Untuk menjalankan game, pastikan terminal berada di folder yang berisi `main.py`, lalu ketik `python main.py`. Jika terjadi error, kirimkan seluruh pesan traceback setelah menjalankan perintah tersebut.

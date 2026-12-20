# LIA: A Little World Made for You

Game petualangan 2D cozy-romantis untuk Android (Godot 4.3, GDScript, landscape, offline, Bahasa Indonesia).
Gaya: 2D hand-drawn cartoon. Pasangan Lia adalah karakter laki-laki yang mewakili pembuat game ("You").
Ending lucu dan menggemaskan.

## Status build ini (jujur)

| Sudah ada dan lulus uji | Masih placeholder / belum ada |
|---|---|
| Sistem inti: gerak, lompat variabel, koleksi, dialog, misi, puzzle, checkpoint, save/load, pengaturan | Seluruh ilustrasi: dibuat skrip (tools/make_placeholder_art.py), bukan gambar tangan |
| 30 level dapat dimuat (2 dibuat manual, 28 kerangka hasil generator) | Musik: belum ada file; efek suara memakai bunyi sintetis |
| Menu utama, peta, koleksi/kostum/pendamping, jeda, ending lucu | Animasi sprite sheet (sekarang animasi lewat kode), Photo Mode, Daily Gift, Achievement |
| Validasi data dan keterjangkauan (tools/check_levels.py), uji asap headless | Belum diuji di HP Android sungguhan; build APK belum pernah dijalankan |

## Menjalankan

1. Pasang Godot 4.3 (atau 4.x terbaru), buka folder ini sebagai proyek, tekan F5.
2. Di desktop: panah/A-D = gerak, Spasbar = lompat, E atau Enter = Aksi, Esc = jeda. Tombol layar sentuh juga bisa diklik mouse.
3. Uji otomatis:
   ```
   python3 tools/check_levels.py
   godot --headless --path . --import
   godot --headless --path . res://tools/smoke_test.tscn
   ```

## Dokumen

- `docs/IMPLEMENTATION.md`: arsitektur, format data, cara menambah level.
- `docs/ASSET_GUIDE.md`: nama file dan ukuran aset yang harus diganti.
- `docs/ANDROID_BUILD.md`: ekspor APK lokal dan lewat GitHub Actions.
- `docs/ROADMAP.md`: milestone dan daftar kerja berikutnya.

## Personalisasi

Edit `data/config.json` (nama panggilan, dedikasi, nama karakter pasangan) dan teks di `data/dialogue/*.json`.
Teks surat dan ending adalah naskah awal; ganti dengan kenangan nyata hanya jika memang mau.
Data tersimpan lokal (`user://`), game tidak meminta izin Android apa pun.

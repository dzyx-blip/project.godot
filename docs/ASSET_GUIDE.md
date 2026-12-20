# Panduan Aset

Aset sekarang placeholder buatan skrip. Timpa file dengan gambar tangan asli bernama sama.
Game memuat lewat `Art` dan memakai placeholder otomatis bila file hilang.

## Ilustrasi (PNG transparan)

| File di `assets/art/` | Kanvas | Catatan |
|---|---|---|
| `characters/lia_neutral, lia_happy, lia_surprised, lia_curious.png` | 192x256 | kaki di tepi bawah tengah; tampil 50% |
| `characters/you.png` | 192x256 | karakter pasangan; ganti dengan desain final pemilik proyek |
| `characters/villager.png` | 192x256 | NPC umum |
| `characters/mochi, miu, bubu.png` | 192x192 | pendamping dan NPC kelinci |
| `characters/fairy.png, bird.png` | 128x128 | |
| `characters/sign.png` | 128x160 | papan |
| `objects/flower, star, letter, memory, heart.png` | 96x96 | ikon HUD memakai flower dan star |
| `objects/switch_pink, lavender, yellow, mint, sky.png` | 96x96 | bunga puzzle |
| `objects/checkpoint.png` | 96x128 | lentera |
| `objects/exit_arch.png` | 192x256 | pintu keluar |
| `ui/icon.png` | 256x256 | ikon aplikasi |

Latar parallax dan platform digambar kode (`background.gd`, `platform_visual.gd`) memakai palet GDD.
Untuk gambar tangan: buat PNG per lapisan lalu ganti isi `BgLayer._draw` dengan `draw_texture`.
Referensi dari screenshot yang dikirim (`LIA_Assets.zip`) hanya potongan pratinjau, bukan aset siap pakai.

## Animasi

Sekarang animasi lewat kode (napas, langkah, squash/stretch, ekspresi dengan pergantian tekstur).
Untuk sprite sheet: ganti `Sprite2D` di `player.gd` dengan `AnimatedSprite2D` dan animasi `idle, walk, run, jump, land, interact,
happy, surprised, sad`.

## Audio

- Musik (`assets/audio/music/<id>.ogg`, loop): `menu, blossom, whimsy, seaside, cloudy, starlight, dream, ending`.
- SFX (`assets/audio/sfx/<id>.ogg`): `jump, land, collect, star, letter, talk, checkpoint, button, wrong, right, gate`.
- Pakai musik original atau berlisensi yang jelas.

## Font

Taruh `assets/fonts/main.ttf` (mis. font dengan lisensi terbuka bergaya tulisan tangan) dan UI memakainya otomatis.

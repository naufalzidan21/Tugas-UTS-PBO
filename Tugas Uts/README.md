# Galactic Vanguard 🚀

Sebuah game *Top-Down Space Shooter* bergaya arcade 2D yang dibuat menggunakan Python dan pustaka Pygame. Proyek ini dikembangkan sebagai pemenuhan Tugas Ujian Tengah Semester (UTS).

Dalam game ini, Anda mengendalikan sebuah pesawat tempur untuk bertahan hidup dari serangan alien yang berjatuhan, mengumpulkan skor sebanyak-banyaknya, dan menghindari tabrakan!

## ✨ Fitur Utama

* **Sistem Pergerakan Bebas:** Kendalikan pesawat ke 4 arah menggunakan tombol WASD.
* **Sistem Skor & Nyawa:** Dapatkan 20 poin untuk setiap musuh yang hancur. Anda memiliki 3 nyawa.
* **Invincibility Frames (I-Frames):** Setelah terkena musuh, pesawat akan berkedip transparan dan kebal dari serangan selama sepersekian detik.
* **Efek Visual & Suara:** Dilengkapi dengan animasi ledakan musuh, latar belakang bintang yang dinamis (*scrolling stars*), musik BGM, dan efek suara (tembakan & game over).
* **Game State Management:** Mendukung antarmuka Menu Utama, Layar Jeda (Pause), dan Layar Game Over.
* **Smart Asset Loader:** Terdapat sistem *fallback*. Jika file gambar atau audio asli tidak ditemukan di komputer Anda, game **tidak akan error/crash**, melainkan otomatis menggunakan bentuk geometris bawaan (kotak/lingkaran) agar game tetap bisa dimainkan.

## 🎮 Kontrol Permainan

| Aksi | Tombol |
| :--- | :--- |
| **Bergerak Atas** | `W` |
| **Bergerak Bawah** | `S` |
| **Bergerak Kiri** | `A` |
| **Bergerak Kanan** | `D` |
| **Menembak** | `SPACE` atau `Klik Kiri Mouse` |
| **Jeda / Pause** | `P` atau `ESC` |
| **Mulai / Lanjut** | `ENTER` (di menu) |

## 🛠️ Persyaratan Sistem (Prerequisites)

Pastikan Anda sudah menginstal Python 3.x di perangkat Anda. Anda juga membutuhkan pustaka Pygame. 
Untuk menginstal Pygame, jalankan perintah berikut di terminal / command prompt:

```bash
pip install pygame
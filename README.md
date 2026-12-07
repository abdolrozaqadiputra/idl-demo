# IDL Learning Center — Website Demo (MMNR Group)

Website demo LMS e-learning untuk tiga peran: Peserta, Atasan, dan Admin HC.

- **Materi asli** dari folder `5. Export`: 15 video, thumbnail, 75 soal pre/post-test, learning objective, Form A–D, dan template pesan.
- **Data contoh**: nama orang, progres, TNA, dan angka laporan. Semuanya diberi label di website.

Website ini statis: tidak perlu server atau database. Progres demo tersimpan di browser masing-masing pengunjung. Tombol **Reset data demo** mengembalikannya ke awal.

## Isi folder

| File / folder | Isi |
|---|---|
| `index.html` | Seluruh tampilan dan logika website |
| `data.js` | Materi 15 topik, dibangkitkan dari `5. Export` |
| `media/` | Video 720p (±12–14 MB per topik), thumbnail, logo |
| `.nojekyll` | Supaya GitHub Pages menyajikan file apa adanya |
| `tools/build_data.py` | Memperbarui `data.js` dan `media/` saat materi berubah |

Total ukuran sekitar 200 MB. Tidak ada file di atas 25 MB, jadi bisa diunggah lewat browser.

## ⚠️ Baca dulu: siapa yang bisa melihat

Situs GitHub Pages **bisa dibuka siapa saja yang punya link**, termasuk video dan kunci jawaban soal (ada di `data.js`). Ini berlaku juga jika repository-nya private. Pengecualian hanya untuk GitHub Enterprise Cloud.

Halaman sudah diberi tanda `noindex` supaya tidak muncul di Google, tetapi itu bukan pengaman. Pastikan materi ini boleh dibuka publik sebelum dipublikasikan.

## Cara publish ke GitHub Pages (tanpa install apa pun)

1. Masuk ke <https://github.com>. Klik **New repository**.
   - Beri nama, misalnya `idl-demo`.
   - Pilih **Public**. Akun GitHub gratis hanya bisa memakai Pages untuk repository publik.
   - Klik **Create repository**.
2. Di halaman repository yang masih kosong, klik **uploading an existing file**.
3. Buka folder ini di File Explorer. Pilih semua isinya: `index.html`, `data.js`, `.nojekyll`, `README.md`, folder `media`, dan folder `tools`. Seret semuanya ke halaman GitHub.
   - `.nojekyll` adalah file tersembunyi. Jika tidak terlihat, aktifkan **View → Show → Hidden items** di File Explorer.
   - Batasnya 100 file per unggahan. Folder ini berisi sekitar 35 file, jadi cukup sekali.
4. Tunggu sampai semua file selesai terunggah. Lalu klik **Commit changes**.
5. Buka **Settings → Pages**, lalu atur:
   - **Source**: *Deploy from a branch*
   - **Branch**: `main`, folder `/ (root)`

   Klik **Save**.
6. Tunggu 1–3 menit, lalu muat ulang halaman Settings → Pages. Alamat situs akan tampil, misalnya `https://namaakun.github.io/idl-demo/`.

## Memperbarui materi

Jika ada video versi baru, soal yang berubah, atau pesan yang direvisi:

1. Install Python dan ffmpeg sekali saja.
2. Jalankan perintah ini dari folder ini:

   ```
   python tools/build_data.py "C:\Users\Yoga\Videos\AI E learning Video\5. Export"
   ```

3. Unggah ulang `data.js` dan file `media/` yang berubah lewat **Add file → Upload files** di GitHub.

## Akun demo

Di halaman masuk, pilih salah satu akun. Tidak perlu password.

- **Rina Kusuma** (Peserta)
- **Siti Aminah** (Atasan)
- **Tim HC Development** (Admin)

Tanggal di dalam demo dibuat seolah hari ini **Senin, 1 Februari 2027**: minggu ke-3 pilot COM-01.

### Alur yang paling enak dipakai saat presentasi

1. Rina buka **Tugas**, lengkapi instruksi 2 dan 3, centang cek mandiri, lalu **Kirim ke atasan**.
2. Ganti ke **Atasan**, isi Form B untuk Rina.
3. Masih sebagai Atasan, catat 3 observasi Dimas, lalu beri rating Form C. Penanda coaching muncul jika selisih dengan Form D ≥ 2.
4. Ganti ke **Admin**, buka **Pengguna & akses**. Semua aksi tadi tercatat di audit trail.

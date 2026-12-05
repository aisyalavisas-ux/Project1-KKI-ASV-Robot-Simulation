# Panduan Upload Proyek ke GitHub

Panduan ini menggunakan folder hasil ekstrak `KKI_ASV_Robot_Simulation`.

## Cara 1 – Direkomendasikan: Upload melalui Terminal Ubuntu

### 1. Ekstrak folder proyek

Unduh file ZIP GitHub-ready yang disediakan, lalu ekstrak. Pastikan folder `KKI_ASV_Robot_Simulation` berisi `README.md`, `.gitignore`, dan file Python/SDF proyek di level utama.

Buka Terminal dan masuk ke folder tersebut. Contoh jika diekstrak di Downloads:

```bash
cd ~/Downloads/KKI_ASV_Robot_Simulation
```

Lihat isi folder:

```bash
ls -la
```

### 2. Install Git (jika belum tersedia)

```bash
sudo apt update
sudo apt install git -y
```

Periksa instalasi:

```bash
git --version
```

### 3. Atur identitas Git (cukup sekali pada komputer ini)

Ganti nama dan email dengan identitas yang ingin ditampilkan pada riwayat commit. Gunakan email yang terhubung ke akun GitHub jika ingin commit dikaitkan dengan akun tersebut.

```bash
git config --global user.name "Nama Kamu"
git config --global user.email "email-kamu@example.com"
```

Periksa:

```bash
git config --global --list
```

### 4. Buat repository baru di GitHub

1. Buka https://github.com dan login.
2. Klik tombol **+** di kanan atas, lalu pilih **New repository**.
3. Isi nama repository, misalnya `KKI-ASV-Robot-Simulation`.
4. Tambahkan deskripsi, misalnya `ROS 2 and Gazebo Harmonic robot navigation simulation for KKI ASV 2026`.
5. Pilih **Public** atau **Private** sesuai kebutuhan dosen/tim.
6. Karena folder lokal sudah memiliki `README.md`, pilih repository kosong: jangan centang opsi untuk membuat README, `.gitignore`, atau License dari GitHub.
7. Klik **Create repository**.
8. Biarkan halaman repository terbuka untuk menyalin alamat HTTPS repository.

### 5. Inisialisasi Git pada folder proyek

Pastikan Terminal berada di folder `KKI_ASV_Robot_Simulation`:

```bash
git init
git add .
git status
```

Periksa daftar file yang akan diunggah. Pastikan tidak ada file rahasia, token, password, atau data pribadi.

Buat commit pertama:

```bash
git commit -m "Initial commit: KKI ASV robot simulation"
```

### 6. Hubungkan folder lokal ke repository GitHub

Ganti `USERNAME` dengan username GitHub dan sesuaikan nama repository jika berbeda:

```bash
git branch -M main
git remote add origin https://github.com/USERNAME/KKI-ASV-Robot-Simulation.git
git remote -v
```

### 7. Upload ke GitHub

```bash
git push -u origin main
```

Saat diminta autentikasi, ikuti proses login melalui browser/Git Credential Manager atau GitHub CLI. Jangan menaruh token akses di file proyek, README, atau chat.

### 8. Verifikasi

Refresh halaman repository GitHub. Pastikan file dan folder berikut tampil:

- `README.md`
- `course.py`, `planner.py`, `mission.py`
- `generate_world.py`, `kki_asv_world.sdf`
- `kki.rviz`, `test_plan.py`
- `config/ros_gz_bridge.yaml`
- `docs/PRAKTIKUM_NOTES.md`
- `GITHUB_UPLOAD_GUIDE.md`

README akan tampil otomatis sebagai halaman utama repository.

## Cara 2 – Upload melalui Browser GitHub

1. Ekstrak ZIP GitHub-ready ke komputer.
2. Buat repository baru di GitHub dengan nama `KKI-ASV-Robot-Simulation`.
3. Pada halaman repository, pilih **Add file → Upload files**.
4. Buka folder proyek hasil ekstrak, lalu seret isi folder proyek ke area upload. Pastikan folder `config` dan `docs` ikut disertakan.
5. Periksa daftar file sebelum upload.
6. Isi pesan commit, misalnya `Initial commit: KKI ASV robot simulation`.
7. Klik **Commit changes**.
8. Refresh repository dan periksa bahwa seluruh struktur folder sudah masuk.

Untuk proyek yang akan sering diperbarui, cara Terminal lebih disarankan karena perubahan berikutnya bisa dikirim dengan `git add`, `git commit`, dan `git push`.

## Upload Perubahan Berikutnya

Setelah mengedit kode atau dokumentasi, jalankan dari folder proyek:

```bash
git status
git add .
git commit -m "Update mission and project documentation"
git push
```

Gunakan pesan commit yang menjelaskan perubahan. Contoh:

```bash
git commit -m "Update route coordinates"
git commit -m "Improve HSV box detection"
git commit -m "Add simulation test results"
```

## Jika Muncul Kendala

### `remote origin already exists`

Lihat remote:

```bash
git remote -v
```

Jika alamatnya salah, ubah:

```bash
git remote set-url origin https://github.com/USERNAME/KKI-ASV-Robot-Simulation.git
```

### `src refspec main does not match any`

Biasanya belum ada commit. Jalankan:

```bash
git add .
git commit -m "Initial commit: KKI ASV robot simulation"
git branch -M main
git push -u origin main
```

### Repository GitHub sudah berisi README atau commit lain

Panduan utama mengasumsikan repository GitHub dibuat kosong. Jika repository sudah memiliki commit, cara paling aman adalah clone repository tersebut, salin file proyek ke folder hasil clone, lalu jalankan `git add`, `git commit`, dan `git push` dari folder clone. Hindari memaksa push (`--force`) karena dapat menimpa riwayat remote.

### File cache ikut terdeteksi

`.gitignore` sudah mengabaikan `__pycache__/`, file Python hasil kompilasi, file `.bak`, dan hasil foto lokal. Bila file tersebut pernah terlanjur di-commit sebelumnya, pengabaian `.gitignore` tidak otomatis menghapusnya dari riwayat Git.

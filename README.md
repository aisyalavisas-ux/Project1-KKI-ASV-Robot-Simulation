# KKI ASV 2026 – Robot Simulation

Proyek praktikum simulasi robot bergerak berbasis **ROS 2 dan Gazebo Harmonic**. Kode sumber menyebut platform yang disimulasikan sebagai **robot darat** (*ground robot*) dengan penggerak diferensial (*differential drive*). Nama KKI ASV mengikuti konteks kegiatan/proyek; isi arsip ini adalah simulasi robot darat, bukan model kapal atau robot fisik.

## 1. Ringkasan Proyek

Proyek ini membuat lingkungan lintasan berukuran 30 × 30 meter di Gazebo, menempatkan robot beroda dua, lalu menjalankan misi otomatis melalui tiga segmen:

1. Robot mengikuti jalur melewati pasangan penanda merah–hijau.
2. Robot berhenti di area kotak biru dan mengambil gambar.
3. Robot bergerak ke area kotak hijau dan mengambil gambar.
4. Robot melanjutkan perjalanan menuju area dermaga (*docking*).

Pergerakan direncanakan dengan kurva Catmull–Rom dan dikendalikan menggunakan algoritma Pure Pursuit. Gambar kamera diproses dengan OpenCV menggunakan rentang warna HSV untuk memeriksa objek/kotak biru dan hijau serta menandai kontur berbentuk empat sisi.

> **Ruang lingkup:** repositori ini berisi berkas simulasi dan program. Arsip sumber tidak memuat integrasi ke perangkat keras robot nyata.

## 2. Tujuan Praktikum

- Membuat dan menguji lingkungan lintasan robot pada Gazebo Harmonic.
- Membuat jalur misi dari koordinat lintasan yang dapat diubah.
- Mengimplementasikan navigasi berbasis Pure Pursuit.
- Menghubungkan perintah gerak, data odometri, dan citra kamera antara Gazebo dan ROS 2 melalui `ros_gz_bridge`.
- Menerapkan pemeriksaan warna sederhana pada citra kamera menggunakan OpenCV.
- Menampilkan lintasan rencana, posisi/jejak robot, marker lapangan, dan citra melalui RViz.
- Menguji perhitungan jalur sebelum menjalankan keseluruhan sistem.

## 3. Struktur Repositori

```text
KKI_ASV_Robot_Simulation/
├── README.md
├── .gitignore
├── GITHUB_UPLOAD_GUIDE.md
├── course.py
├── generate_world.py
├── kki_asv_world.sdf
├── kki.rviz
├── mission.py
├── planner.py
├── test_plan.py
├── config/
│   └── ros_gz_bridge.yaml
└── docs/
    └── PRAKTIKUM_NOTES.md
```

| File | Fungsi |
|---|---|
| `course.py` | Menyimpan ukuran lapangan, koordinat pasangan marker merah–hijau, kotak biru/hijau, titik awal, posisi dermaga, dan tiga segmen misi. |
| `planner.py` | Menyediakan fungsi pembentuk kurva Catmull–Rom, algoritma Pure Pursuit, normalisasi sudut, dan penyesuaian pose. Modul ini tidak bergantung pada ROS. |
| `generate_world.py` | Membuat ulang berkas SDF Gazebo berdasarkan koordinat dan objek di `course.py`. |
| `kki_asv_world.sdf` | Dunia Gazebo yang sudah dihasilkan; berisi lantai, marker, kotak, dermaga, robot differential-drive, dan sensor kamera. |
| `mission.py` | Node ROS 2 untuk membaca odometri dan kamera, menghitung perintah gerak, menjalankan urutan misi, menyimpan foto, dan menerbitkan data visualisasi. |
| `test_plan.py` | Menguji perhitungan lintasan dan Pure Pursuit secara numerik tanpa menjalankan ROS 2 atau Gazebo. |
| `kki.rviz` | Konfigurasi tampilan RViz untuk marker lapangan, model/jejak robot, jalur rencana, kamera langsung, dan gambar foto terakhir. |
| `config/ros_gz_bridge.yaml` | Konfigurasi bridge tambahan untuk meneruskan topik gerak, odometri, dan kamera antara Gazebo Transport dan ROS 2. Berkas ini dibuat untuk melengkapi arsip yang semula belum menyertakan konfigurasi bridge. |
| `docs/PRAKTIKUM_NOTES.md` | Catatan praktikum: latar belakang, tujuan, metode, hasil uji, batasan, dan kesimpulan. |
| `GITHUB_UPLOAD_GUIDE.md` | Langkah mengunggah proyek ke GitHub dari Ubuntu maupun melalui browser. |

## 4. Arsitektur Sistem

```text
course.py ──> generate_world.py ──> kki_asv_world.sdf ──> Gazebo Harmonic
     │                                                       │
     └──> mission.py <── planner.py                          │
                │                                            │
                ├── ROS 2 /cmd_vel ── ros_gz_bridge ─────────┘
                ├── ROS 2 /ground_truth <─ ros_gz_bridge <── Gazebo
                ├── ROS 2 /camera/image_raw <─ ros_gz_bridge <─ Gazebo
                ├── /dashboard/image
                ├── /field_markers, /robot_markers
                ├── /plan, /trail, TF map → base_link
                └──> OpenCV windows and RViz (kki.rviz)
```

## 5. Lingkungan dan Dependensi

Konfigurasi yang dituju adalah **Ubuntu 24.04 + ROS 2 Jazzy + Gazebo Harmonic**. Pasangan ini direkomendasikan pada dokumentasi resmi Gazebo.

Paket utama yang digunakan:

- ROS 2: `rclpy`, `geometry_msgs`, `nav_msgs`, `sensor_msgs`, `visualization_msgs`, `tf2_ros`.
- Integrasi Gazebo: `ros_gz` / `ros_gz_bridge`.
- Python: `numpy` dan `opencv` (`cv2`).
- Visualisasi: Gazebo GUI dan RViz 2.

Instalasi paket integrasi Gazebo untuk ROS 2 Jazzy dan pustaka Python dari Ubuntu:

```bash
sudo apt update
sudo apt install ros-jazzy-ros-gz python3-numpy python3-opencv
```

Aktifkan lingkungan ROS pada **setiap terminal** yang menjalankan perintah ROS:

```bash
source /opt/ros/jazzy/setup.bash
```

Pastikan perintah tersedia:

```bash
ros2 --help
gz sim --help
ros2 pkg list | grep ros_gz
```

Jika menggunakan distro ROS selain Jazzy, sesuaikan nama paket dan jalur `setup.bash` dengan distro yang dipakai.

## 6. Cara Menjalankan Simulasi

Buka beberapa terminal. Jalankan perintah dari direktori utama repositori.

### Terminal 1 – Gazebo

```bash
cd ~/KKI_ASV_Robot_Simulation
source /opt/ros/jazzy/setup.bash
gz sim -r kki_asv_world.sdf
```

### Terminal 2 – ROS–Gazebo Bridge

```bash
cd ~/KKI_ASV_Robot_Simulation
source /opt/ros/jazzy/setup.bash
ros2 launch ros_gz_bridge ros_gz_bridge.launch.py \
  bridge_name:=kki_bridge \
  config_file:="$PWD/config/ros_gz_bridge.yaml"
```

Konfigurasi bridge meneruskan tiga topik yang dipakai langsung oleh misi:

| Topik | Arah | Tipe ROS 2 | Tipe Gazebo |
|---|---|---|---|
| `/cmd_vel` | ROS 2 → Gazebo | `geometry_msgs/msg/Twist` | `gz.msgs.Twist` |
| `/ground_truth` | Gazebo → ROS 2 | `nav_msgs/msg/Odometry` | `gz.msgs.Odometry` |
| `/camera/image_raw` | Gazebo → ROS 2 | `sensor_msgs/msg/Image` | `gz.msgs.Image` |

Periksa apakah topik sudah muncul di ROS 2:

```bash
ros2 topic list | grep -E 'cmd_vel|ground_truth|camera/image_raw'
ros2 topic echo /ground_truth --once
```

`mission.py` menggunakan `/ground_truth` sebagai topik pose bawaan. SDF juga mendefinisikan `/odom` dari plugin differential drive, tetapi topik yang dibaca node misi secara default adalah `/ground_truth`.

### Terminal 3 – Node Misi

```bash
cd ~/KKI_ASV_Robot_Simulation
source /opt/ros/jazzy/setup.bash
python3 mission.py
```

Node akan menunggu data odometri. Setelah data pose diterima, status misi berubah dari `WAIT_ODOM` ke `NAV`. Program juga membuka jendela OpenCV untuk kamera dan hasil foto apabila lingkungan desktop mendukung GUI.

Foto disimpan ke direktori `~/kki_photos`, bukan ke dalam repositori proyek.

### Terminal 4 – RViz

```bash
cd ~/KKI_ASV_Robot_Simulation
source /opt/ros/jazzy/setup.bash
rviz2 -d kki.rviz
```

RViz menggunakan fixed frame `map`. Node misi menerbitkan marker lapangan, marker robot, jalur rencana, jejak robot, TF, dan gambar hasil foto.

## 7. Pengujian dan Regenerasi World

### Uji algoritma jalur (tanpa Gazebo)

```bash
cd ~/KKI_ASV_Robot_Simulation
python3 test_plan.py
```

Uji ini menjalankan simulasi numerik sederhana dari pose awal melalui tiga segmen. Uji ini **tidak** menjalankan Gazebo, ROS 2, kamera, ataupun robot fisik.

Hasil uji yang diperoleh saat penyusunan repositori:

```text
photo_blue ok [3.2, 6.29, -1.52]
photo_green ok [8.01, 4.8, 0.02]
dock ok [24.6, 2.41, -0.07]
total 130 s, jarak min ke marker/kotak 0.83 m
```

### Membuat ulang file SDF

Jika koordinat pada `course.py` diubah, jalankan:

```bash
cd ~/KKI_ASV_Robot_Simulation
python3 generate_world.py
```

Perintah tersebut menimpa `kki_asv_world.sdf` dengan world baru berdasarkan data terbaru pada `course.py`. Periksa perubahan sebelum melakukan commit ke GitHub.

## 8. Alur Kerja Misi

Node `mission.py` menggunakan state berikut:

- `WAIT_ODOM`: menunggu data odometri dari `/ground_truth`.
- `NAV`: mengikuti jalur yang dibentuk dari titik-titik misi.
- `ALIGN`: menyelaraskan arah robot terhadap orientasi akhir segmen.
- `ACT`: berhenti sejenak; mengambil foto jika aksi segmen adalah `photo_blue` atau `photo_green`.
- `DONE`: misi selesai dan perintah kecepatan nol dikirim.

Pengendali Pure Pursuit memakai kecepatan maksimum berbeda: segmen non-docking menggunakan nilai maksimum 0,8 m/s, sedangkan segmen docking menggunakan 0,3 m/s pada pemanggilan di `mission.py`.

## 9. Hasil dan Batasan

**Hasil yang dapat diverifikasi dari kode dan uji yang tersedia:**

- World SDF memuat area lintasan 30 × 30 meter, 10 pasangan marker merah–hijau, kotak biru dan hijau, area dermaga, tiga bola biru, dan robot differential-drive dengan kamera.
- Kode misi mendefinisikan tiga segmen: menuju kotak biru, menuju kotak hijau, dan menuju dermaga.
- Algoritma perencanaan jalur melewati tiga segmen pada uji numerik `test_plan.py` dengan status `ok`.
- Node misi memiliki pemrosesan citra warna HSV, penyimpanan foto, dan penerbitan topik untuk RViz.

**Batasan yang perlu diperhatikan:**

- Hasil `test_plan.py` adalah uji algoritma pada model gerak sederhana, bukan bukti uji penuh di Gazebo.
- Arsip awal belum menyertakan file bridge; repositori ini menambahkan YAML bridge berdasarkan nama topik dan tipe yang didefinisikan pada source code/SDF. Verifikasi topik saat menjalankan di komputer masing-masing tetap diperlukan.
- Deteksi kotak menggunakan ambang warna HSV dan pendekatan kontur sederhana; hasilnya dapat dipengaruhi pencahayaan dan tampilan kamera.
- Belum ada `package.xml`, `setup.py`, atau launch file ROS 2 khusus. Node dijalankan langsung sebagai skrip Python setelah environment ROS di-source.
- Tidak ada pengujian perangkat keras robot nyata yang disertakan.

## 10. Lisensi dan Pengembangan

Belum ada file lisensi pada arsip sumber. Tambahkan lisensi hanya setelah pemilik proyek menentukan hak penggunaan dan distribusi kode. Jangan mengunggah token, kata sandi, file `.env`, atau kredensial pribadi ke repositori.

Untuk detail latar belakang, tujuan, metode, hasil pengujian, dan kesimpulan praktikum, baca [`docs/PRAKTIKUM_NOTES.md`](docs/PRAKTIKUM_NOTES.md).

Untuk panduan mengunggah repositori, baca [`GITHUB_UPLOAD_GUIDE.md`](GITHUB_UPLOAD_GUIDE.md).

## Referensi teknis

- [Gazebo Harmonic – ROS 2 integration](https://gazebosim.org/docs/harmonic/ros2_integration/)
- [Gazebo – ROS installation and supported ROS/Gazebo pairings](https://gazebosim.org/docs/harmonic/ros_installation/)

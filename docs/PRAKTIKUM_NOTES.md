# Dokumentasi Praktikum – KKI 2026 Robot Navigation Simulation

**Teknologi:** ROS 2 Jazzy · Gazebo Harmonic · Python · OpenCV · RViz 2  
**Jenis model pada source code:** robot darat *differential-drive* dengan kamera simulasi

> **Catatan ruang lingkup:** Nama repository tetap menggunakan istilah KKI ASV sesuai nama proyek yang diberikan. Namun, model pada `kki_asv_world.sdf` yang tersedia saat ini adalah robot darat berpenggerak diferensial, bukan kendaraan permukaan air (*Autonomous Surface Vehicle*). Penjelasan teknis dalam laporan ini mengikuti model yang benar-benar ada pada source code.

## A. Judul Praktikum

**Perancangan dan Simulasi Navigasi Otonom Robot Darat Menggunakan ROS 2 Jazzy dan Gazebo Harmonic**

## B. Ringkasan

Praktikum ini mengembangkan lingkungan simulasi robot bergerak pada Gazebo Harmonic dan sistem navigasi berbasis ROS 2. Konfigurasi lintasan dan titik misi disimpan pada program Python, kemudian digunakan untuk membentuk jalur robot. Jalur dibuat menggunakan interpolasi Catmull–Rom, sedangkan perintah kecepatan linear dan angular dihitung menggunakan algoritma Pure Pursuit.

Node misi membaca data odometri dan citra kamera, mengirim perintah gerak, menjalankan urutan misi menuju area kotak biru dan hijau, mengambil gambar pada kedua area tersebut, lalu melanjutkan perjalanan ke titik docking. Informasi jalur, marker lapangan, posisi robot, dan jejak pergerakan diterbitkan agar dapat ditampilkan di RViz 2.

## C. Latar Belakang

Pengembangan dan pengujian navigasi robot membutuhkan lingkungan yang memungkinkan lintasan, posisi objek, pergerakan, odometri, dan sensor diamati secara terkontrol. Simulasi membantu proses pengembangan karena konfigurasi lingkungan serta parameter navigasi dapat diperiksa dan diubah sebelum pendekatan diterapkan pada perangkat fisik.

Pada proyek ini, lingkungan dibuat dalam bentuk world SDF dengan area lapangan 30 × 30 meter, sepuluh pasang marker merah–hijau, dua objek kotak berwarna, area docking, robot berpenggerak diferensial, dan kamera simulasi. Program ROS 2 mengatur urutan misi dan komunikasi data dengan simulasi Gazebo melalui `ros_gz_bridge`.

## D. Tujuan Praktikum

1. Membuat lingkungan simulasi dan objek lintasan menggunakan Gazebo Harmonic.
2. Mengatur koordinat lapangan, titik awal, target, dan urutan misi melalui Python.
3. Membentuk jalur yang halus menggunakan Catmull–Rom spline.
4. Menghitung perintah kecepatan robot menggunakan Pure Pursuit.
5. Menggunakan ROS 2 untuk menerima odometri dan citra kamera serta mengirim perintah gerak.
6. Menghubungkan Gazebo Transport dengan ROS 2 menggunakan `ros_gz_bridge`.
7. Memproses citra kamera untuk memeriksa area berwarna biru dan hijau menggunakan OpenCV.
8. Menampilkan jalur, marker, posisi, jejak robot, dan data gambar melalui RViz 2.
9. Menguji logika perencanaan jalur secara numerik dan mendokumentasikan bukti simulasi.

## E. Perangkat dan Lingkungan Pengembangan

| Komponen | Penggunaan |
|---|---|
| Ubuntu 24.04 | Sistem operasi pengembangan |
| ROS 2 Jazzy | Middleware komunikasi dan node misi |
| Gazebo Harmonic | Simulasi world, robot, gerak, odometri, dan kamera |
| Python 3 | Konfigurasi lintasan, perencanaan, dan logika misi |
| NumPy | Operasi numerik pada pemrosesan citra |
| OpenCV | Pemrosesan citra, segmentasi warna HSV, dan pemeriksaan kontur |
| `ros_gz_bridge` | Pertukaran pesan antara Gazebo Transport dan ROS 2 |
| RViz 2 | Visualisasi jalur, marker, pose, jejak, dan gambar |

## F. Deskripsi Struktur dan Fungsi Program

### 1. `course.py` – Konfigurasi Lapangan dan Misi

File ini menyimpan parameter lingkungan dan titik navigasi, antara lain:

- Ukuran lapangan 30 × 30 meter.
- Sepuluh pasang marker merah–hijau.
- Koordinat kotak biru dan kotak hijau.
- Posisi awal dan orientasi awal robot.
- Posisi area docking.
- Tiga segmen perjalanan yang terdiri dari titik-titik jalur, pose berhenti, dan aksi.

Pemisahan konfigurasi ini memudahkan perubahan koordinat tanpa harus mengubah seluruh logika pada node misi.

### 2. `planner.py` – Perencanaan dan Pengendalian Jalur

File ini berisi fungsi utama:

- `catmull_rom()` membentuk jalur halus dari sejumlah titik waypoint.
- `pure_pursuit()` menentukan target pada jalur dan menghitung kecepatan linear serta angular berdasarkan pose robot.
- `wrap()` menormalkan nilai sudut agar berada pada rentang sudut yang sesuai.
- `PoseTracker` menyesuaikan data pose dari odometri Gazebo ke koordinat lapangan yang digunakan oleh konfigurasi misi.

### 3. `generate_world.py` – Pembentukan World Gazebo

Program ini menggunakan konfigurasi pada `course.py` untuk menghasilkan file world SDF. Dengan demikian, perubahan pada koordinat atau objek lapangan dapat diterapkan kembali ke file simulasi.

### 4. `kki_asv_world.sdf` – Lingkungan Simulasi

File SDF memuat lantai, marker merah–hijau, kotak biru dan hijau, area docking, model robot, sensor kamera, plugin *differential drive*, dan publisher odometri.

Pada versi yang didokumentasikan, model robot menggunakan dua roda penggerak dan roda caster. Kamera simulasi menghasilkan citra pada topic `/camera/image_raw`.

### 5. `mission.py` – Node Utama Misi

Node ROS 2 ini menjalankan alur misi. Fungsinya meliputi:

- Membaca odometri dari `/ground_truth`.
- Membaca citra kamera dari `/camera/image_raw`.
- Mengirim perintah gerak melalui `/cmd_vel`.
- Membentuk jalur dari waypoint dan menjalankan Pure Pursuit.
- Menyelaraskan orientasi robot di akhir segmen.
- Mengambil dan menyimpan foto pada segmen kotak biru dan hijau.
- Menerbitkan gambar hasil foto melalui `/dashboard/image`.
- Menerbitkan marker, jalur rencana, jejak robot, dan TF untuk RViz 2.

Node menggunakan status `WAIT_ODOM`, `NAV`, `ALIGN`, `ACT`, dan `DONE` untuk mengatur urutan kerjanya.

### 6. `config/ros_gz_bridge.yaml` – Konfigurasi Komunikasi

File YAML ini mendefinisikan pemetaan topic antara ROS 2 dan Gazebo:

| Topic ROS 2 | Arah | Tipe ROS 2 | Tipe Gazebo |
|---|---|---|---|
| `/cmd_vel` | ROS 2 ke Gazebo | `geometry_msgs/msg/Twist` | `gz.msgs.Twist` |
| `/ground_truth` | Gazebo ke ROS 2 | `nav_msgs/msg/Odometry` | `gz.msgs.Odometry` |
| `/camera/image_raw` | Gazebo ke ROS 2 | `sensor_msgs/msg/Image` | `gz.msgs.Image` |

Pemetaan ini perlu diverifikasi saat dijalankan pada komputer dengan versi ROS 2 dan Gazebo yang digunakan.

### 7. `kki.rviz` – Konfigurasi Visualisasi

File ini menentukan tampilan RViz 2 dengan fixed frame `map`. Konfigurasi menampilkan marker lapangan, marker robot, jalur rencana, jejak robot, serta tampilan gambar kamera/foto.

### 8. `test_plan.py` – Pengujian Numerik

File ini menjalankan fungsi perencanaan dari `course.py` dan `planner.py` menggunakan model gerak numerik sederhana. Pengujian dapat dijalankan tanpa mengaktifkan ROS 2 atau Gazebo. Oleh karena itu, hasil file ini harus dibedakan dari hasil pengujian runtime simulasi terintegrasi.

### 9. `package.xml`, `setup.py`, `setup.cfg`, dan `launch/kki_sim.launch.py` – Integrasi Package ROS 2

Repository dilengkapi metadata package `ament_python` dengan nama `kki_asv_sim`. `setup.py` memasang modul `course`, `planner`, dan `mission`, serta menyediakan executable `kki_mission`. Launch file `kki_sim.launch.py` dirancang untuk menjalankan Gazebo, ROS-Gazebo bridge, node misi, dan RViz 2 dari satu perintah `ros2 launch`.

Penambahan package ini mempermudah instalasi dan startup, tetapi keberhasilan `colcon build` dan launch terintegrasi tetap harus diverifikasi pada komputer Ubuntu 24.04 / ROS 2 Jazzy / Gazebo Harmonic yang digunakan untuk praktikum.

## G. Arsitektur dan Alur Kerja Sistem

Alur komunikasi utama sistem adalah:

```text
course.py ──> generate_world.py ──> kki_asv_world.sdf ──> Gazebo Harmonic
    │                                                        │
    └──> mission.py <── planner.py                           │
             │                                                │
             ├── /cmd_vel ── ROS 2 ↔ ros_gz_bridge ───────────┘
             ├── /ground_truth <──── ros_gz_bridge <── Gazebo
             ├── /camera/image_raw <─ ros_gz_bridge <── Gazebo
             ├── OpenCV: pemeriksaan warna dan foto
             └── RViz 2: /field_markers, /robot_markers,
                         /plan, /trail, dan TF map → base_link
```

Urutan kerja misi:

1. Konfigurasi lapangan dan waypoint dibaca dari `course.py`.
2. World SDF dijalankan pada Gazebo Harmonic.
3. `ros_gz_bridge` menghubungkan topic yang diperlukan oleh node misi.
4. `mission.py` menunggu pesan odometri sebelum memulai navigasi.
5. `planner.py` membentuk jalur dan menghitung perintah gerak.
6. Robot mengikuti segmen pertama menuju area kotak biru.
7. Robot menyelaraskan orientasi, berhenti sejenak, dan mengambil foto.
8. Robot melanjutkan segmen kedua menuju area kotak hijau dan mengambil foto.
9. Robot menjalankan segmen ketiga menuju pose docking.
10. Informasi jalur dan pergerakan ditampilkan melalui RViz 2.

## H. Metode Pelaksanaan Praktikum

1. Memeriksa dan menyesuaikan konfigurasi lapangan pada `course.py`.
2. Menghasilkan world menggunakan `generate_world.py` atau menggunakan `kki_asv_world.sdf` yang tersedia.
3. Menjalankan Gazebo Harmonic dengan file world tersebut.
4. Menjalankan bridge menggunakan konfigurasi `config/ros_gz_bridge.yaml`.
5. Memastikan topic odometri, kamera, dan perintah gerak tersedia.
6. Menjalankan node utama `mission.py`.
7. Menjalankan RViz 2 menggunakan konfigurasi `kki.rviz`.
8. Mengamati pergerakan robot, status misi, jalur, marker, dan data kamera.
9. Memeriksa foto kotak biru dan hijau yang dihasilkan.
10. Menjalankan `test_plan.py` sebagai pengujian numerik terpisah.
11. Menyimpan screenshot dan video demonstrasi sebagai dokumentasi hasil praktikum.

## I. Cara Menjalankan Program

Pastikan dependensi Ubuntu/ROS 2 yang sesuai telah terpasang. Contoh instalasi paket utama:

```bash
sudo apt update
sudo apt install ros-jazzy-ros-gz python3-numpy python3-opencv
```

Pada setiap terminal ROS 2:

```bash
source /opt/ros/jazzy/setup.bash
```

Jalankan komponen pada terminal terpisah dari direktori root proyek.

**Terminal 1 – Gazebo:**

```bash
gz sim -r kki_asv_world.sdf
```

**Terminal 2 – ROS 2/Gazebo bridge:**

```bash
ros2 launch ros_gz_bridge ros_gz_bridge.launch.py \
  bridge_name:=kki_bridge \
  config_file:="$PWD/config/ros_gz_bridge.yaml"
```

**Terminal 3 – Node misi:**

```bash
python3 mission.py
```

**Terminal 4 – RViz 2:**

```bash
rviz2 -d kki.rviz
```

Pemeriksaan topic dapat dilakukan dengan:

```bash
ros2 topic list | grep -E 'cmd_vel|ground_truth|camera/image_raw'
ros2 topic echo /ground_truth --once
```

Untuk pengujian numerik mandiri:

```bash
python3 test_plan.py
```

### Menjalankan sebagai package ROS 2

Repository menyediakan metadata `ament_python` dan launch file. Untuk membangun package, letakkan repository di dalam folder `src` workspace ROS 2, kemudian jalankan:

```bash
cd ~/ros2_ws
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths src --ignore-src -r -y
colcon build --symlink-install --packages-select kki_asv_sim
source install/setup.bash
ros2 launch kki_asv_sim kki_sim.launch.py
```

Perintah launch dirancang untuk menjalankan Gazebo, bridge, node misi, dan RViz 2. Jalankan pengujian ini pada komputer target dan catat hasil aktualnya sebelum menyatakan package telah tervalidasi.

## J. Hasil Pengujian dan Bukti Praktikum

### 1. Hasil pengujian numerik

Keluaran pengujian `test_plan.py` yang tersedia pada proyek adalah:

```text
photo_blue ok [3.2, 6.29, -1.52]
photo_green ok [8.01, 4.8, 0.02]
dock ok [24.6, 2.41, -0.07]
total 130 s, jarak min ke marker/kotak 0.83 m
```

Interpretasi:

- Ketiga segmen (`photo_blue`, `photo_green`, dan `dock`) mencapai status `ok` pada model numerik dalam skrip.
- Estimasi waktu simulasi numerik pada skrip adalah sekitar 130 detik.
- Jarak minimum yang dilaporkan skrip terhadap marker/kotak yang masuk ke daftar pemeriksaan adalah 0,83 meter.

**Batas interpretasi:** hasil ini merupakan pengujian algoritma dan model gerak sederhana di `test_plan.py`. Angka 130 detik dan 0,83 meter bukan hasil pengukuran langsung dari simulasi Gazebo.

### 2. Bukti visual simulasi

Screenshot berikut disimpan di `docs/screenshots/` dan ditampilkan kembali pada README repository.

#### Lingkungan dan robot di Gazebo

![Gazebo environment](screenshots/01_gazebo.png)

#### Visualisasi RViz 2

![RViz visualization](screenshots/02_rviz.png)

#### Hasil foto kotak biru

![Blue box photo](screenshots/03_blue_box_photo.png)

#### Hasil foto kotak hijau

![Green box photo](screenshots/04_green_box_photo.png)

### 3. Video demonstrasi

Video demonstrasi proyek dirujuk melalui bagian **Project Demonstration Video** pada [README repository](../README.md). Pastikan tautan video pada README dapat diakses oleh dosen sebelum repository dikumpulkan.

### 4. Ringkasan bukti

| Bukti | Tujuan dokumentasi |
|---|---|
| Screenshot Gazebo | Menunjukkan lingkungan dan model robot di simulator |
| Screenshot RViz 2 | Menunjukkan visualisasi jalur, marker, pose, atau jejak robot |
| Foto kotak biru | Mendokumentasikan hasil pengambilan gambar pada target biru |
| Foto kotak hijau | Mendokumentasikan hasil pengambilan gambar pada target hijau |
| Video demonstrasi | Menunjukkan urutan kerja dan perilaku sistem dalam bentuk video |
| Output `test_plan.py` | Menunjukkan hasil uji numerik perencanaan jalur |

## K. Pembahasan

Proyek memisahkan konfigurasi lintasan, algoritma perencanaan, pembentukan world, dan eksekusi misi ke dalam file yang berbeda. Pembagian ini membuat perubahan pada waypoint lebih terarah dan memudahkan pemeriksaan fungsi setiap komponen.

Catmull–Rom digunakan untuk membentuk jalur halus dari waypoint, sementara Pure Pursuit menggunakan pose robot dan titik target pada jalur untuk menghitung perintah kecepatan. Node misi mengatur perpindahan antarsegmen dan aksi foto. Data odometri dan kamera diteruskan dari Gazebo ke ROS 2, sedangkan perintah kecepatan diteruskan dari ROS 2 ke Gazebo melalui bridge.

Pemrosesan kamera menggunakan ruang warna HSV untuk membuat mask warna biru dan hijau. Program kemudian mengambil kontur terbesar dan memeriksa pendekatan jumlah sisi poligon. Pendekatan ini merupakan pemeriksaan visual sederhana; hasilnya dapat dipengaruhi kondisi pencahayaan, warna material, jarak, sudut kamera, dan kualitas citra.

Bukti screenshot dan video melengkapi hasil numerik karena memperlihatkan keluaran visual dari pengerjaan. Masing-masing jenis bukti memiliki fungsi berbeda: screenshot mendokumentasikan tampilan pada kondisi tertentu, video memperlihatkan urutan demonstrasi, sedangkan `test_plan.py` memeriksa planner dalam model gerak numerik.

## L. Kendala dan Batasan

1. Model pada world saat ini adalah robot darat berpenggerak diferensial; belum merupakan model kendaraan permukaan air.
2. `test_plan.py` menggunakan model gerak numerik sederhana dan tidak menggantikan uji integrasi ROS 2/Gazebo.
3. Deteksi kotak menggunakan ambang HSV tetap sehingga dapat dipengaruhi pencahayaan dan kondisi citra.
4. Repository sudah dilengkapi metadata package `ament_python` dan launch file, tetapi `colcon build` dan launch terintegrasi belum diverifikasi pada komputer target. Sampai verifikasi tersebut selesai, metode menjalankan node secara langsung tetap tersedia sebagai alternatif.
5. Pemetaan topic pada bridge perlu diperiksa pada lingkungan ROS 2 dan Gazebo tempat proyek dijalankan.
6. Dokumentasi yang tersedia berfokus pada simulasi; tidak ada hasil pengujian perangkat keras robot nyata yang dinyatakan dalam laporan ini.

## M. Kesimpulan

Praktikum ini menghasilkan proyek simulasi navigasi robot bergerak menggunakan ROS 2 Jazzy dan Gazebo Harmonic. Source code memisahkan konfigurasi lintasan, pembentukan world, perencanaan jalur, pengendalian misi, komunikasi topic, pemrosesan citra, dan visualisasi RViz 2. Repository juga dilengkapi metadata package `ament_python` dan launch file untuk memudahkan pembangunan serta startup sistem; keduanya tetap memerlukan verifikasi `colcon build` dan runtime pada komputer target.

Pengujian numerik `test_plan.py` menunjukkan bahwa tiga segmen misi mencapai status `ok` pada model gerak yang digunakan dalam skrip. Dokumentasi screenshot Gazebo, RViz 2, hasil foto kotak biru dan hijau, serta video demonstrasi disediakan sebagai bukti visual pekerjaan. Hasil numerik dan bukti visual tersebut harus dibaca sesuai ruang lingkup masing-masing; hasil uji numerik tidak boleh dianggap sebagai metrik pengukuran langsung dari Gazebo.

## N. Saran Pengembangan

1. Memastikan model dan istilah proyek sesuai dengan spesifikasi tugas KKI yang sebenarnya.
2. Memverifikasi package `ament_python` dengan `colcon build` dan menguji launch file yang menjalankan seluruh komponen.
3. Menambahkan pemeriksaan otomatis untuk validitas SDF dan ketersediaan topic bridge.
4. Menguji perpindahan state misi dan perilaku saat odometri atau kamera terputus.
5. Mencatat metrik runtime seperti waktu misi aktual, galat lintasan, tingkat keberhasilan deteksi, dan jumlah foto yang tersimpan.
6. Menguji ambang HSV pada variasi pencahayaan dan jarak kamera.
7. Menambahkan tanggal, konfigurasi, dan kondisi pengujian pada setiap catatan demonstrasi agar hasil lebih mudah direproduksi.

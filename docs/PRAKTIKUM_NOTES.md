# Catatan Praktikum – KKI ASV 2026 Robot Simulation

## A. Judul Praktikum

Simulasi Navigasi Otonom Robot Darat Menggunakan ROS 2 dan Gazebo Harmonic.

## B. Latar Belakang

Pengujian algoritma navigasi robot dapat dilakukan terlebih dahulu dalam lingkungan simulasi sebelum diterapkan pada perangkat nyata. Simulasi memungkinkan lintasan, posisi objek, gerakan robot, data odometri, dan kamera diamati dalam lingkungan yang dapat dikendalikan.

Pada proyek ini dibuat lintasan berukuran 30 × 30 meter dengan pasangan penanda merah–hijau, dua area kotak berwarna, serta area dermaga. Robot yang digunakan pada berkas SDF adalah robot darat berpenggerak diferensial dan dilengkapi kamera simulasi.

## C. Tujuan

1. Membuat lingkungan lintasan robot menggunakan Gazebo Harmonic.
2. Menentukan koordinat dan urutan misi robot melalui program Python.
3. Membentuk jalur yang halus menggunakan Catmull–Rom spline.
4. Mengendalikan robot mengikuti jalur menggunakan Pure Pursuit.
5. Menerima data pose dan citra kamera melalui ROS 2.
6. Memeriksa warna biru dan hijau pada citra menggunakan OpenCV.
7. Menampilkan jalur, posisi, jejak robot, marker, dan gambar melalui RViz.
8. Melakukan uji numerik algoritma jalur sebelum uji sistem terintegrasi.

## D. Perangkat Lunak dan Komponen

- Ubuntu 24.04.
- ROS 2 Jazzy.
- Gazebo Harmonic.
- Python 3.
- NumPy dan OpenCV.
- `ros_gz_bridge` untuk pertukaran pesan ROS 2 dan Gazebo Transport.
- RViz 2 untuk visualisasi.

## E. Deskripsi Program

### 1. `course.py`

Menyimpan konfigurasi lapangan dan misi. Data di dalamnya meliputi ukuran lapangan 30 × 30 meter, sepuluh pasangan marker merah–hijau, posisi kotak biru dan hijau, titik awal robot, posisi dermaga, dan tiga segmen perjalanan.

### 2. `planner.py`

Berisi fungsi `catmull_rom()` untuk membentuk jalur halus, `pure_pursuit()` untuk menghitung kecepatan linear dan sudut robot, `wrap()` untuk menormalkan sudut, dan `PoseTracker` untuk menyesuaikan pose odometri terhadap koordinat lapangan.

### 3. `generate_world.py` dan `kki_asv_world.sdf`

`generate_world.py` menyusun berkas SDF menggunakan konfigurasi dari `course.py`. File SDF berisi lantai, objek marker, kotak, dermaga, robot differential-drive, plugin gerak/odometri, dan sensor kamera.

### 4. `mission.py`

Node ROS 2 utama. Node membaca pose dari `/ground_truth` dan gambar dari `/camera/image_raw`, lalu mengirim perintah gerak ke `/cmd_vel`. Node mengatur urutan navigasi, penyelarasan orientasi, jeda aksi, pengambilan foto, dan status penyelesaian. Pemeriksaan warna dilakukan menggunakan HSV dan kontur OpenCV.

Node juga menerbitkan marker lapangan dan robot, jalur rencana, jejak robot, TF `map` ke `base_link`, serta gambar foto terakhir untuk visualisasi.

### 5. `kki.rviz`

Konfigurasi RViz dengan fixed frame `map`. Tampilan mencakup marker lapangan, marker robot, jalur rencana, jejak robot, kamera langsung, dan foto terakhir.

### 6. `test_plan.py`

Program pengujian algoritma jalur secara numerik. Program ini tidak memerlukan ROS 2 atau Gazebo karena hanya menggunakan fungsi dari `course.py` dan `planner.py`.

## F. Metode / Alur Praktikum

1. Menentukan ukuran dan koordinat area lintasan pada `course.py`.
2. Menghasilkan atau memuat world SDF di Gazebo.
3. Menghubungkan topik Gazebo dan ROS 2 dengan `ros_gz_bridge`.
4. Menjalankan node `mission.py` untuk membaca pose dan kamera.
5. Membentuk jalur dari titik misi dan menjalankan Pure Pursuit.
6. Mengarahkan robot ke titik akhir setiap segmen dan menyelaraskan orientasinya.
7. Mengambil foto pada segmen kotak biru dan kotak hijau.
8. Menjalankan segmen terakhir menuju area docking.
9. Memantau visualisasi melalui RViz dan jendela OpenCV.
10. Menjalankan `test_plan.py` untuk memeriksa logika jalur secara terpisah.

## G. Hasil Pengujian yang Tersedia

Uji `test_plan.py` telah dijalankan pada kode dalam arsip. Hasilnya:

```text
photo_blue ok [3.2, 6.29, -1.52]
photo_green ok [8.01, 4.8, 0.02]
dock ok [24.6, 2.41, -0.07]
total 130 s, jarak min ke marker/kotak 0.83 m
```

Berdasarkan keluaran tersebut, ketiga segmen pada pengujian numerik mencapai kondisi `ok`: segmen menuju kotak biru, segmen menuju kotak hijau, dan segmen docking. Estimasi waktu total pada model uji adalah sekitar 130 detik. Jarak minimum yang dihitung oleh skrip terhadap marker/kotak yang dimasukkan dalam pemeriksaan adalah 0,83 meter.

**Catatan validitas hasil:** pengujian di atas hanya menguji perhitungan jalur dan model gerak numerik di `test_plan.py`. Pengujian tersebut tidak menjalankan Gazebo, ROS 2 bridge, kamera, atau perangkat robot nyata. Karena itu, hasil tersebut tidak boleh ditulis sebagai keberhasilan uji sistem terintegrasi.

## H. Hasil yang Diharapkan saat Sistem Terintegrasi Dijalankan

Jika Gazebo, bridge, dan node ROS 2 berjalan serta topik tersedia, sistem dirancang untuk:

- Menggerakkan robot mengikuti jalur tiga segmen.
- Berhenti dan mengambil gambar di area kotak biru dan hijau.
- Menyimpan gambar ke direktori `~/kki_photos`.
- Meneruskan gambar hasil foto ke `/dashboard/image`.
- Menampilkan marker, jalur rencana, dan jejak robot di RViz.
- Menghentikan perintah gerak ketika status misi mencapai `DONE`.

Bagian ini merupakan perilaku yang didefinisikan di program, bukan laporan pengujian runtime yang telah diverifikasi dari arsip.

## I. Kendala dan Batasan

1. File awal tidak menyertakan konfigurasi bridge ROS 2–Gazebo. Repositori GitHub-ready menambahkan `config/ros_gz_bridge.yaml` berdasarkan topik dan tipe pesan yang digunakan kode.
2. Node misi menunggu `/ground_truth`; jika bridge atau topik odometri belum aktif, misi tidak akan mulai bergerak.
3. Deteksi warna menggunakan nilai ambang HSV tetap, sehingga pencahayaan dan kualitas citra dapat memengaruhi deteksi.
4. GUI OpenCV memerlukan lingkungan desktop yang mendukung jendela grafis.
5. Repositori belum dilengkapi `package.xml`, `setup.py`, atau launch file ROS 2 khusus.
6. Belum ada bukti pengujian pada robot fisik di dalam berkas yang diberikan.

## J. Kesimpulan

Praktikum ini menghasilkan rancangan simulasi robot darat berbasis ROS 2 dan Gazebo Harmonic dengan lintasan, algoritma pembentukan jalur Catmull–Rom, pengendali Pure Pursuit, pemrosesan citra warna, dan visualisasi RViz. Uji numerik yang tersedia menunjukkan tiga segmen jalur dapat mencapai status `ok` pada model perhitungan yang digunakan. Validasi selanjutnya perlu dilakukan dengan menjalankan Gazebo, memastikan komunikasi melalui `ros_gz_bridge`, lalu menguji node misi dan hasil visualisasi secara terintegrasi.

## K. Saran Pengembangan

- Menambahkan launch file untuk menjalankan Gazebo, bridge, node misi, dan RViz secara lebih praktis.
- Menambahkan uji otomatis untuk pemeriksaan topik dan validasi SDF.
- Mengkalibrasi ambang HSV dari beberapa kondisi pencahayaan.
- Menambahkan pencatatan hasil eksperimen, waktu tempuh aktual, dan galat lintasan dari simulasi terintegrasi.
- Menambahkan dokumentasi tangkapan layar hasil Gazebo dan RViz setelah pengujian runtime dilakukan.

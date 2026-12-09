INF105-StrukturData-250403010038
Nama : Rifqi Maulana Azharudin
NIM  : 250403010040
Kelas: B

1. Pohon tersebut bukan Full, Complete, Perfect, maupun Skewed Binary Tree. Alasannya bukan Full karena simpul C hanya punya 1 anak (F, tidak punya anak kiri); bukan Complete karena pada level terakhir (kedalaman 2) simpul terisi di posisi D, E, dan F tetapi posisi anak kiri C kosong (tidak rata kiri penuh); bukan Perfect karena tidak semua internal node beranak 2 dan daun tidak berada di kedalaman yang sama (C memiliki kedalaman 1, sedangkan D, E, F berkedalaman 2); bukan Skewed karena cabang tidak miring satu arah saja.
Hasilnya:
pertemuan-09/png/Hasil Tugas 1.png


2. Karena pada pola Post-Order (LRN) kita harus memproses semua isi/anak (children) terlebih dahulu sebelum memproses folder induknya (parent). Pada perhitungan ukuran, ukuran folder bergantung pada akumulasi ukuran file/subfolder di dalamnya; pada penghapusan direktori, anak/isi di dalam folder harus dihapus lebih dulu sebelum folder induknya dihapus agar tidak terjadi yatim/inkonsistensi struktur. Jika memakai Pre-Order, folder induk diproses sebelum isinya diketahui/dihapus.
Hasilnya:
pertemuan-09/png/Hasil Tugas 2.png


3. Tidak, karena binary Tree tidak dapat direkonstruksi secara unik hanya berdasarkan Pre-Order dan Post-Order karena kedua urutan tersebut tidak selalu memberikan informasi yang cukup untuk menentukan apakah sebuah anak berada di sebelah kiri atau kanan induknya. Contohnya terdapat dua pohon berbeda:
Pohon pertama:
    A
   /
  B

Pohon kedua:
  A
   \
    B

Hasilnya:
pertemuan-09/png/Hasil Tugas 3.png


4. Hasil dari Unittest:
pertemuan-09/png/Unittest.png
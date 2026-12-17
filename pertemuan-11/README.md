INF105-StrukturData-250403010038
Nama : Rifqi Maulana Azharudin
NIM  : 250403010040
Kelas: B

# Modul Praktikum 10 — Implementasi Binary Search Tree (BST) Kustom & Simulasi Rotasi AVL


## Dokumentasi Output Program & Unit Test

### 1. Eksekusi `praktikum_10.py`
> ![alt text](<Screenshot (32).png>)

### 2. Eksekusi `test_praktikum_10.py` (`unittest`)
> ![alt text](<Screenshot (32).png>)

## Jawaban Pertanyaan Analisis

### 1. Mengapa operasi `inorder_traversal()` pada struktur Binary Search Tree selalu menghasilkan urutan elemen dari kecil ke besar (*ascending*), terlepas dari bagaimana urutan data tersebut pertama kali disisipkan?
Pada struktur *Binary Search Tree* (BST), setiap simpul memenuhi properti invarian di mana seluruh kunci pada *subtree* kiri (*left subtree*) bernilai lebih kecil daripada kunci simpul induknya, dan seluruh kunci pada *subtree* kanan (*right subtree*) bernilai lebih besar daripada kunci simpul induknya. Algoritma penelusuran *In-Order* bekerja dengan mengunjungi simpul secara rekursif mengikuti urutan **Left → Node → Right**. Karena seluruh elemen yang lebih kecil di sebelah kiri selalu diproses terlebih dahulu sebelum simpul induk dan seluruh elemen yang lebih besar di sebelah kanan, hasil akhirnya selalu terurut naik (*ascending*) terlepas dari urutan penyisipan data awalnya.

### 2. Pada Kasus 3 (penghapusan simpul dengan 2 anak), selain menggunakan *In-Order Successor* (nilai terkecil di *subtree* kanan), kita juga dapat menggunakan *In-Order Predecessor*. Di manakah letak *In-Order Predecessor* tersebut dan mengapa penggantian dengan salah satu dari keduanya tetap menjaga properti validitas BST?
*In-Order Predecessor* terletak pada **simpul dengan nilai kunci terbesar (simpul paling kanan) di dalam *subtree* kiri (*left subtree*)** dari simpul yang akan dihapus. Mengganti simpul target dengan *In-Order Predecessor* atau *In-Order Successor* tetap menjaga validitas BST karena keduanya merupakan nilai batas yang tepat berada tepat sebelum (*predecessor*) atau tepat sesudah (*successor*) simpul target dalam urutan terurut. Dengan demikian, seluruh elemen di *subtree* kiri tetap lebih kecil dan seluruh elemen di *subtree* kanan tetap lebih besar daripada nilai pengganti tersebut, sehingga integritas relasi BST tidak rusak setelah simpul pengganti dihapus dari posisi asalnya.

### 3. Jelaskan mengapa pustaka standar modern seperti `std::map` di C++ dan `TreeMap` di Java lebih memilih menggunakan *Red-Black Tree* dibandingkan *AVL Tree* untuk struktur penyimpanan *key-value* umum, meskipun pencarian pada *AVL Tree* sedikit lebih cepat!
*AVL Tree* mempertahankan keseimbangan tinggi pohon secara ketat ($\text{Balance Factor} \in \{-1, 0, 1\}$), yang membuat tinggi pohon lebih rendah dan pencarian (*lookup*) sedikit lebih cepat. Namun, keketatan tersebut menyebabkan operasi penyisipan (*insert*) dan penghapusan (*delete*) sering kali memicu lebih banyak operasi rotasi untuk memulihkan keseimbangan. Sebaliknya, *Red-Black Tree* memiliki syarat keseimbangan yang lebih longgar (tinggi maksimal sekitar $2\log_2(n+1)$), sehingga hanya membutuhkan maksimal 2 rotasi saat *insert* dan maksimal 3 rotasi saat *delete*. Untuk struktur penyimpanan *key-value* umum dengan kombinasi operasi baca, tulis, dan hapus yang intensif, *Red-Black Tree* memberikan performa keseluruhan yang lebih efisien dan stabil.

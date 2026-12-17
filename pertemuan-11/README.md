# Praktikum 11: Pemodelan Graf (Adjacency Matrix & List) & Traversal (BFS & DFS)

- **Nama:** Rifqi Maulana Azharudin
- **NIM:** 250403010040
- **Kelas:** kelas B

## Hasil Eksekusi & Pengujian Unit Test
*(Tempel screenshot terminal `python praktikum_11.py` dan `python -m unittest test_praktikum_11.py` di sini)*

## Jawaban Pertanyaan Analisis

### 1. Pola Simetri pada Adjacency Matrix (Undirected vs Directed)
Pada graf tak berarah (`directed=False`), matriks yang terbentuk bersifat **simetris terhadap diagonal utama** (`matrix[u][v] == matrix[v][u]`) karena setiap sisi berlaku dua arah (jika simpul `u` terhubung ke `v`, maka `v` otomatis terhubung ke `u`). Jika `directed=True` diaktifkan, sifat simetri tersebut hilang karena sisi hanya berlaku satu arah; nilai hanya diisi pada `matrix[u][v]`, sementara `matrix[v][u]` tetap bernilai `0` kecuali memang ada sisi balik secara eksplisit dari `v` ke `u`.

### 2. Alasan `visited.add(neighbor)` Dieksekusi Saat Enqueue pada BFS
Menandai simpul sebagai `visited` tepat saat dimasukkan ke antrean (`enqueue`) mencegah **simpul yang sama masuk ke dalam antrean berkali-kali** (duplikasi) ketika beberapa simpul yang sudah dieksplorasi berbagi tetangga yang sama. Jika penandaan baru dilakukan saat `dequeue`, memori antrean bisa membengkak secara tidak perlu dan simpul tersebut berisiko diproses lebih dari satu kali.

### 3. Mengapa BFS Menjamin Shortest Hop Path, Sedangkan DFS Tidak
BFS mengeksplorasi graf secara **melebar lapis demi lapis (level-order)** menggunakan antrean FIFO (`Queue`). Artinya, seluruh simpul dengan jarak 1 sisi (*hop*) dari titik awal diperiksa terlebih dahulu sebelum melangkah ke jarak 2 sisi, dan seterusnya—sehingga saat simpul tujuan pertama kali ditemukan, jalur tersebut pasti memiliki jumlah sisi paling sedikit. Sebaliknya, DFS menelusuri satu cabang **sedalam mungkin** terlebih dahulu tanpa mempedulikan jarak levelnya, sehingga DFS bisa saja menemukan simpul tujuan lewat jalur memutar yang lebih panjang lebih dulu.

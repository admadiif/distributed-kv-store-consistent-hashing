# Distributed Key-Value Store dengan Consistent Hashing

Proyek ini merupakan implementasi **Distributed Key-Value Store** sederhana yang dibangun untuk memenuhi tugas Ujian Akhir Semester (UAS) mata kuliah **Distributed Computing**.
Sistem ini menerapkan konsep **consistent hashing**, **replication**, dan **fault tolerance** untuk mendistribusikan data ke beberapa node serta menjaga ketersediaan data ketika terjadi kegagalan node.

---

## Tujuan Proyek
- Mengimplementasikan sistem penyimpanan data terdistribusi berbasis key-value
- Menerapkan mekanisme **consistent hashing** untuk menentukan node owner
- Menerapkan **replication** ke node successor
- Menyediakan **fault tolerance** saat node owner gagal
- Menyediakan logging sebagai bukti pengujian sistem

---

## Arsitektur Sistem
Sistem terdiri dari tiga node yang berjalan secara independen, yaitu :

| Node | Peran |
|-----|------|
| Node 5000 | Coordinator (routing, hashing, replication, fault tolerance) |
| Node 5001 | Storage node (replica) |
| Node 5002 | Storage node (replica) |

Komunikasi antar node dilakukan menggunakan **REST API (Flask)**.

---

## Mekanisme Consistent Hashing
- Sistem menggunakan fungsi hash **MD5** untuk key dan node
- Node ditempatkan pada **hash ring**
- Key dipetakan ke node owner secara **clockwise**
- Mekanisme ini memungkinkan distribusi data yang stabil dan merata

Implementasi mekanisme ini terdapat pada file `ring.py`.

---

## Cara Menjalankan Sistem

### 1.Jalankan semua node (di terminal terpisah)
```bash
python node.py
python node5001.py
python node5002.py
```
### 2. Endpoint Utama
- PUT /set (Menyimpan data ke sistem terdistribusi)
- GET /get_distributed?key=KEY (Mengambil data dengan mekanisme fault tolerance)
- GET /debug (Melihat isi storage lokal node)
- POST /internal_set (Digunakan untuk replikasi antar node (internal))

---

## Pengujian Sistem
Pengujian dilakukan dengan skenario :
- Penyimpanan data menggunakan consistent hashing
- Replikasi data ke node successor
- Simulasi kegagalan node owner
- Pengambilan data dari node replica (fault tolerance)

Hasil pengujian dicatat pada file `cluster_log.txt` dan ditampilkan melalui respons API.

## PENULIS
### ADAM ADI FITRIANTO (2442022)
### Program Studi Informatika - IF-Z
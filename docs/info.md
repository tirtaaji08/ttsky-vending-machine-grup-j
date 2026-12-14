<!---

This file is used to generate your project datasheet. Please fill in the information below and delete any unused
sections.

You can also include images in this folder and reference them in the markdown. Each image must be less than
512 kb in size, and the combined size of all images must be less than 1 MB.
-->

## How it works

Rancangan sistem vending machine ini diimplementasikan sebagai rangkaian sekuensial sinkron menggunakan pendekatan Moore machine, di mana keluaran ditentukan murni oleh state saat ini, tidak bergantung langsung pada masukan yang sedang aktif. Pendekatan ini dipilih karena sinyal keluaran pada sistem ini menggerakkan aktuator fisik (motor pendorong minuman dan mekanisme pengembalian uang) yang membutuhkan sinyal kontrol stabil selama satu siklus clock penuh, sehingga tidak rentan terhadap ketidakstabilan (glitch) akibat perubahan sesaat pada sinyal masukan. Diasumsikan motor pendorong minuman dilengkapi limiter, sehingga setiap transaksi hanya menghasilkan satu kali pengeluaran minuman. Terdapat dua pilihan minuman, yaitu kopi dengan harga Rp5.000 dan teh dengan harga Rp10.000. Sistem menggunakan register state sebanyak 3 bit (Q2 Q1 Q0) yang diimplementasikan dengan D flip-flop, serta lima sinyal keluaran biner yang disusun sebagai satu vektor keluaran berurutan [baca_aktif, tombol_aktif, M3, M4, refund]. 
Alur dimulai dari state S0 yang merepresentasikan kondisi idle dengan encoding 000 dan vektor keluaran 00000, artinya seluruh sinyal keluaran berada pada kondisi tidak aktif. Selama tidak ada koin yang terdeteksi masuk (coin_in = 0), state akan tetap berada pada S0 melalui self-loop. Ketika sebuah koin terdeteksi masuk (coin_in = 1), sistem berpindah ke state S1 (001) pada tepi clock berikutnya, dengan vektor keluaran 10000 yang mengaktifkan sinyal baca_aktif untuk mengaktifkan sensor pembaca nominal uang. 
Pada state S1, sensor akan menghasilkan salah satu dari dua sinyal validasi, yaitu valid5 untuk nominal Rp5.000 atau valid10 untuk nominal Rp10.000. Jika valid5 = 1, sistem berpindah ke state S2_5 (010); jika valid10 = 1, sistem berpindah ke state S2_10 (011); dan apabila kedua sinyal tersebut bernilai nol (uang yang dimasukkan tidak sesuai kedua nominal yang diterima), sistem langsung berpindah ke state S5 untuk melakukan pengembalian uang. 
State S2_5 dan S2_10 sama-sama menghasilkan vektor keluaran 01000, yang mengaktifkan sinyal tombol_aktif untuk membaca tombol pilihan minuman. Selama belum ada tombol yang ditekan (btn_teh = 0 dan btn_kopi = 0), kedua state ini akan bertahan pada posisinya masing-masing melalui self-loop. Pada state S2_5 (uang Rp5.000 telah terdeteksi), jika tombol kopi ditekan (btn_kopi = 1) maka nominal uang telah sesuai dengan harga kopi, sehingga sistem berpindah ke state S4 untuk mengeluarkan kopi; sebaliknya, jika tombol teh yang ditekan (btn_teh = 1) maka terjadi ketidaksesuaian nominal, dan sistem berpindah ke state S5 untuk mengembalikan uang. Logika yang berlawanan berlaku pada state S2_10 (uang Rp10.000 telah terdeteksi): penekanan tombol teh (btn_teh = 1) dianggap sesuai dan mengarahkan sistem ke state S3 untuk mengeluarkan teh, sedangkan penekanan tombol kopi (btn_kopi = 1) dianggap tidak sesuai dan mengarahkan sistem ke state S5. 
State S3 (100) dan S4 (101) masing-masing menghasilkan vektor keluaran 00100 dan 00010, yang secara berurutan mengaktifkan sinyal motor M3 untuk mendorong minuman teh dan sinyal motor M4 untuk mendorong minuman kopi. Adapun state S5 (110) menghasilkan vektor keluaran 00001, yang mengaktifkan sinyal refund untuk mengembalikan uang kepada pengguna. Ketiga state pengeluaran ini (S3, S4, dan S5) bersifat sementara. pada clock berikutnya, sistem akan kembali secara otomatis ke state S0 tanpa bergantung pada sinyal masukan apa pun (transisi unconditional), sehingga durasi aktifnya sinyal motor maupun pengembalian uang terjaga tepat satu siklus clock, sesuai dengan asumsi adanya limiter pada mekanisme pendorong minuman. 

## How to test

Skenario penggunaan
No	Skenario	Aksi	LCD yang diharapkan (baris 1)
1	Beli kopi	SW0 → SW1 → SW4	MEMBACA KOIN... → SALDO: RP5.000 → KOPI KELUAR
2	Beli teh	SW0 → SW2 → SW3	MEMBACA KOIN... → SALDO: RP10.000 → TEH KELUAR
3	Saldo 5 ribu, pilih teh	SW0 → SW1 → SW3	MEMBACA KOIN... → SALDO: RP5.000 → UANG KEMBALI
4	Saldo 10 ribu, pilih kopi	SW0 → SW2 → SW4	MEMBACA KOIN... → SALDO: RP10.000 → UANG KEMBALI
5	Koin tidak valid	SW0, lalu tunggu 5 detik	MEMBACA KOIN... → UANG KEMBALI
6	Reset di tengah transaksi	SW0 → SW1 → tekan KEY[0]	MEMBACA KOIN... → SALDO: RP5.000 → SILAKAN MASUKKAN

Pada skenario 1–5, setelah hasil akhir tampil sekitar 2 detik, LCD otomatis kembali ke SILAKAN MASUKKAN.

Di S1 kamu punya 5 detik untuk menaikkan SW1 atau SW2. Lewat dari itu, koin dianggap tidak valid.

## External hardware

List external hardware used in your project (e.g. PMOD, LED display, etc), if any

# DISCLAIMER — Peringatan Hukum & Etika

> **§1 — Baca ini sebelum menjalankan apa pun.**
> Plugin ini hanya untuk **pendidikan** dan **pengujian penetrasi yang sah (authorized penetration testing)**.

## 1.1 Lingkup penggunaan yang sah

Seluruh teknik, modul, payload, dan skrip yang dirujuk plugin ini **hanya boleh**
dipraktikkan terhadap:

- sistem, jaringan, akun, atau perangkat **milik Anda sendiri**, atau
- target yang telah memberi **izin tertulis yang jelas** — kontrak *Rules of
  Engagement* (RoE) / *authorization letter* dengan ruang lingkup, jendela waktu,
  dan daftar aset yang disepakati, atau
- **laboratorium latihan terisolasi** yang sengaja dibuat rentan (mis.
  Metasploitable 2/3, VulnHub, HackTheBox, TryHackMe, rentang lab pribadi).

Menerapkan teknik apa pun terhadap sistem pihak lain **tanpa izin** adalah
perbuatan melawan hukum dan dapat dipidana.

## 1.2 Kerangka hukum Indonesia

Undang-Undang No. 1 Tahun 2024 (Perubahan Kedua atas UU No. 11 Tahun 2008 tentang
Informasi dan Transaksi Elektronik / ITE) mengatur antara lain:

| Pasal | Perbuatan yang dilarang |
|-------|-------------------------|
| **Pasal 30** | Akses ilegal ke sistem elektronik milik orang lain tanpa hak |
| **Pasal 31** | Intersepsi / penyadapan ilegal atas transmisi elektronik |
| **Pasal 32** | Perubahan, penghapusan, atau perusakan informasi elektronik |
| **Pasal 33** | Perbuatan yang mengganggu sistem elektronik (mis. DoS) |
| **Pasal 35** | Manipulasi data agar seolah-olah otentik |

Ancaman pidananya meliputi penjara dan denda yang signifikan. Di yurisdiksi lain
berlaku aturan setara (mis. *Computer Fraud and Abuse Act* di AS, *Computer Misuse
Act* di UK). **Pengguna bertanggung jawab penuh** atas penggunaan pengetahuan ini.
Penulis/plugin **tidak bertanggung jawab atas penyalahgunaan.**

## 1.3 Semangat defender

Plugin ini disusun dengan semangat **defender**: memahami cara kerja serangan agar
mampu membangun pertahanan yang lebih baik. Setiap materi ofensif dipasangkan
dengan pembahasan **deteksi** dan **mitigasi** (lihat `references/pertahanan-pelaporan.md`).

## 1.4 Default aman plugin ini

- Skrip bawaan (`scripts/scanner_kustom.py`) bersifat **non-destruktif**: hanya
  pengecekan port TCP dan *banner grabbing* ringan — **tidak ada** eksploitasi,
  brute force, atau penulisan ke target.
- Perintah yang dapat mengubah keadaan target **tidak dijalankan** tanpa
  konfirmasi otorisasi eksplisit (lihat `AGENTS.md` §2).
- Jika memakai jembatan AI resmi (Metasploit MCP Server `msfmcpd`), *dangerous
  actions gate* **dibiarkan tertutup** secara default (lihat
  `references/mcp-otomasi.md`).

---
*Dengan menjalankan perintah apa pun dari plugin ini, Anda menyatakan memiliki izin
yang sah atas target dan menanggung seluruh konsekuensi hukumnya.*

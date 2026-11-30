# Integrasi Alat & Teknik Lanjutan (§6)

> Bagian IV & VIII buku. Semua di lab / sistem berizin.

## Metasploit + alat lain (alur integrasi)

- **Nmap**: `db_nmap -sV -sC -p- <target>` → hasil langsung ke DB Metasploit;
  isi `RHOSTS` dengan `services -p <port> -R`.
- Ekspor/impor: `db_import nmap.xml`, atau Nmap `-oX`.

## Scanning: integrasi Nmap (Bab 14)

- Teknik scan: `-sS` (SYN), `-sT` (connect), `-sU` (UDP), `-sV` (versi),
  `-O` (OS), `-sC`/`--script` (NSE), `-p-` (semua port), `-Pn` (lewati ping).
- Timing: `-T0..-T5` (hati-hati di produksi). Simpan: `-oA hasil`.
- Dari msfconsole gunakan `db_nmap` agar temuan terindeks.

## Bettercap & Man-in-the-Middle (Bab 27)

- Hanya di **lab**: ARP spoofing, sniffing, manipulasi trafik.
- Mitigasi (fokus defender): *Dynamic ARP Inspection*, DHCP snooping, 802.1X,
  HSTS/TLS, segmentasi, deteksi ARP anomali.

## Pemecahan kata sandi: John the Ripper & Hashcat (Bab 28)

- Dari sesi: `hashdump` / `post/windows/gather/hashdump` →
  `auxiliary/analyze/crack_windows` atau ekspor ke:
  - **John**: `john --wordlist=rockyou.txt hashes.txt`
  - **Hashcat**: `hashcat -m <mode> -a 0 hashes.txt rockyou.txt`
- Mitigasi: hashing kuat (bcrypt/argon2), salt, kebijakan sandi, MFA, kunci akun.

## Eksploitasi web & OWASP Top 10 (Bab 29)

- Kategori: Injection (SQLi, command), Broken Access Control, XSS, SSRF,
  Insecure Deserialization, Security Misconfiguration, Vulnerable Components,
  Auth failures, Logging gaps.
- Modul Metasploit web: `auxiliary/scanner/http/*` (dir_scanner, http_header,
  tomcat_mgr_login), exploit `multi/http/*`.
- Padukan dengan Burp Suite & sqlmap (lihat bawah).

## Serangan Active Directory di lab (Bab 30)

- Konsep (lab GOAD/Metasploitable3): enumerasi domain, Kerberoasting,
  AS-REP roasting, pass-the-hash, DCSync, abuse ACL.
- Alat: **BloodHound** (pemetaan jalur), **Responder** (LLMNR/NBT-NS poisoning),
  impacket. Dari docs resmi: panduan AD mencakup **AD CS** (serangan sertifikat)
  & **Kerberos** (ticket forging, Kerberoasting, delegation).
- Mitigasi: tiering admin, LAPS, nonaktifkan LLMNR/NBT-NS, pemantauan Kerberos,
  perlindungan AD CS template.

## Privilege escalation: Linux & Windows (Bab 31)

- Saran otomatis: `post/multi/recon/local_exploit_suggester`.
- Linux: SUID/SGID, sudo misconfig (`sudo -l`), cron, kernel (Dirty COW).
- Windows: token/privilege (`getprivs`), unquoted service path, AlwaysInstallElevated,
  `getsystem`. Gather: `post/windows/gather/enum_logged_on_users`.
- Mitigasi: least privilege, patch, audit konfigurasi.

## Pivoting & pergerakan lateral (Bab 32)

- `run autoroute -s 10.10.10.0/24` atau `post/multi/manage/autoroute`.
- `auxiliary/server/socks_proxy` + proxychains untuk menjangkau subnet internal.
- `portfwd add -l <lokal> -p <remote> -r <ip>`.
- Mitigasi: segmentasi jaringan, mikrosegmentasi, deteksi lateral movement.

## Otomasi dengan resource script (Bab 33)

- Lihat `mcp-otomasi.md` untuk detail resource script & RPC/MCP.

## Pendalaman perkakas (Bagian VIII)

| Alat | Guna | Catatan defender |
|------|------|------------------|
| **Burp Suite** | Proxy & pengujian web manual | pelajari pola serangan untuk tuning WAF |
| **sqlmap** | Otomasi deteksi/eksploitasi SQLi | mitigasi: prepared statements, least-priv DB |
| **Wireshark** | Analisis paket | forensik & deteksi anomali |
| **Hydra** | Uji kredensial (lab) | mitigasi: rate-limit, lockout, MFA |
| **Responder** | LLMNR/NBT-NS poisoning (lab) | mitigasi: matikan LLMNR/NBT-NS |
| **BloodHound** | Pemetaan jalur AD | mitigasi: pangkas jalur serangan |
| **Nikto / Gobuster** | Penemuan web/konten | mitigasi: kurangi berkas sensitif terekspos |

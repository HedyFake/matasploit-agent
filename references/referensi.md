# Referensi Cepat — Lampiran A–J

## A. Referensi perintah

### msfconsole (inti)
| Perintah | Fungsi |
|----------|--------|
| `search <kata>` | cari modul (operator: `name:`, `type:`, `cve:`, `platform:`, `rank:`) |
| `use <modul>` | pilih modul |
| `info` | metadata, opsi, target, referensi |
| `show options` / `show targets` / `show payloads` | tampilkan opsi/target/payload |
| `set <OPT> <nilai>` / `setg <OPT> <nilai>` | atur opsi (lokal/global) |
| `unset` / `unsetg` | hapus opsi |
| `check` | verifikasi rentan tanpa eksploitasi |
| `run` / `exploit` | jalankan modul |
| `exploit -j -z` | jalankan sebagai job, jangan interaksi otomatis |
| `back` | keluar konteks modul |
| `sessions -l/-i/-k/-u` | daftar/interaksi/tutup/upgrade sesi |
| `jobs` / `jobs -k <id>` | kelola job latar |
| `db_status` / `workspace` | status DB / workspace |
| `db_nmap` / `hosts` / `services` / `vulns` / `creds` / `loot` / `notes` | DB |
| `resource <file.rc>` | jalankan resource script |
| `edit` / `reload_all` | sunting sumber modul / muat ulang modul |

### Meterpreter
`sysinfo`, `getuid`, `getprivs`, `getsystem`, `ps`, `migrate <pid>`,
`hashdump`, `shell`, `upload`/`download`, `screenshot`, `webcam_snap`,
`keyscan_start`/`keyscan_dump`, `portfwd`, `run post/<modul>`, `background`,
`idletime`, `clearev`, `exit`.

### msfvenom
`-p` payload · `LHOST=`/`LPORT=` · `-f` format · `-o` output · `-e` encoder ·
`-i` iterasi · `-b` bad chars · `-x` template · `-a`/`--platform` ·
`-l payloads|encoders|formats|nops|all`.

## B. Referensi port & layanan
21 FTP · 22 SSH · 23 Telnet · 25 SMTP · 53 DNS · 80 HTTP · 110 POP3 · 111 rpcbind ·
139/445 NetBIOS/SMB · 143 IMAP · 443 HTTPS · 512-514 r-services · 1099 Java RMI ·
1524 ingreslock · 2049 NFS · 3306 MySQL · 3389 RDP · 5432 PostgreSQL · 5900 VNC ·
5985 WinRM · 6000 X11 · 6667 IRC · 8009 AJP · 8080/8180 HTTP(Tomcat).

## C. Katalog modul (yang dibahas)

**Scanner/auxiliary**: `auxiliary/scanner/portscan/tcp`,
`.../ftp/ftp_version`, `.../ftp/anonymous`, `.../ssh/ssh_version`,
`.../smb/smb_version`, `.../smb/smb_enumshares`, `.../smb/smb_ms17_010`,
`.../rdp/cve_2019_0708_bluekeep`, `.../http/http_version`, `.../http/http_header`,
`.../http/dir_scanner`, `.../http/tomcat_mgr_login`, `.../mysql/mysql_version`,
`.../mysql/mysql_login`, `.../postgres/postgres_login`, `.../telnet/telnet_version`,
`.../telnet/telnet_login`, `.../vnc/vnc_none_auth`, `.../vnc/vnc_login`,
`.../smtp/smtp_enum`, `.../smtp/smtp_version`, `.../snmp/snmp_enum`,
`.../ssl/openssl_heartbleed`, `.../x11/open_x11`.

**Exploit**: `exploit/unix/ftp/vsftpd_234_backdoor`,
`exploit/multi/samba/usermap_script`, `exploit/unix/irc/unreal_ircd_3281_backdoor`,
`exploit/unix/misc/distcc_exec`, `exploit/multi/misc/java_rmi_server`,
`exploit/multi/http/tomcat_mgr_upload`, `exploit/multi/http/php_cgi_arg_injection`,
`exploit/windows/smb/ms17_010_eternalblue`, `exploit/windows/smb/psexec`,
`exploit/windows/rdp/cve_2019_0708_bluekeep_rce`,
`exploit/multi/http/apache_mod_cgi_bash_env_exec`, `exploit/multi/handler`.

**Admin/post**: `auxiliary/admin/mysql/mysql_sql`,
`auxiliary/admin/postgres/postgres_sql`, `auxiliary/analyze/crack_windows`,
`auxiliary/server/socks_proxy`, `post/multi/recon/local_exploit_suggester`,
`post/multi/manage/autoroute`, `post/windows/gather/hashdump`,
`post/linux/gather/hashdump`, `post/windows/gather/enum_logged_on_users`,
`post/windows/manage/migrate`.

## D. Glosarium
**Payload** muatan pasca-eksekusi · **Stager/Stage** pengirim bertahap/muatan ·
**Reverse/Bind shell** koneksi balik/mendengar · **RHOSTS/RPORT** target ·
**LHOST/LPORT** penyerang/listener · **Meterpreter** payload in-memory serbaguna ·
**Pivoting** menjangkau subnet via host terkompromi · **Privesc** naik hak ·
**Ranking** keandalan modul · **RoE** aturan keterlibatan · **CVE/CVSS/CWE**
identitas/skor/klasifikasi kerentanan.

## E. Referensi CVE yang dibahas
CVE-2004-2687 (distcc) · CVE-2007-2447 (Samba usermap) · CVE-2010-2075 (UnrealIRCd) ·
CVE-2011-2523 (vsftpd 2.3.4) · CVE-2012-1823 (PHP CGI) · CVE-2014-0160 (Heartbleed) ·
CVE-2014-6271 (Shellshock) · CVE-2016-5195 (Dirty COW) · CVE-2017-0143/0144
(EternalBlue/MS17-010) · CVE-2019-0708 (BlueKeep) · CVE-2021-34527 (PrintNightmare) ·
CVE-2021-44228 (Log4Shell) · CVE-2022-22965 (Spring4Shell).

## F. Bank latihan (ide)
- Enumerasi penuh Metasploitable 2, petakan tiap port → modul.
- Dapatkan sesi Meterpreter via EternalBlue di lab Windows.
- Rangkai pivoting dari host DMZ ke subnet internal lab.
- Crack hash hasil `hashdump` dengan John/Hashcat + rockyou.
- Susun laporan temuan lengkap (gunakan `/msf-report`).

## G. Playbook enumerasi per-layanan (ringkas)
FTP→`ftp_version`/`anonymous`; SSH→`ssh_version`; SMB→`smb_version`/`smb_enumshares`/`smb_ms17_010`;
HTTP→`http_version`/`dir_scanner`/Nikto/Gobuster; MySQL/Postgres→`*_login`;
VNC→`vnc_none_auth`; NFS→`showmount -e`; SMTP→`smtp_enum`; SNMP→`snmp_enum`.

## H. Skenario lab lengkap — Metasploitable 2
1. `db_nmap -sV -p- <ip>` → daftar layanan rentan.
2. Pilih kasus dari `blackbox.md` (vsftpd, Samba, UnrealIRCd, distcc, Java RMI,
   Tomcat, PHP-CGI, MySQL/Postgres/VNC/NFS/Telnet/X11).
3. `check` → `run` → sesi → post-exploitation terukur.
4. Catat bukti → `/msf-report`.

## I. Ujian akhir (contoh pertanyaan)
- Jelaskan beda staged vs stageless payload.
- Perintah apa memverifikasi rentan tanpa mengeksploitasi? (`check`)
- Mengapa `check` penting sebelum BlueKeep? (risiko BSOD)
- Mitigasi utama EternalBlue? (patch MS17-010, matikan SMBv1)

## J. Sumber daya & peta belajar
Docs resmi `https://docs.metasploit.com/` · Metasploit Unleashed · Metasploitable ·
VulnHub/HTB/TryHackMe · rockyou.txt & SecLists (wordlist) · MITRE ATT&CK · OWASP ·
PTES · NIST SP 800-115. Jalur: fondasi → framework → lab → kasus → alat →
pertahanan → pelaporan → otomasi/MCP.

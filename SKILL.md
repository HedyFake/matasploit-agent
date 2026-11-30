---
name: metasploit-hermes
description: >-
  Panduan lengkap Metasploit Framework untuk pengujian penetrasi yang SAH
  (authorized/lab-only): fondasi jaringan & Linux, arsitektur Metasploit,
  msfconsole, msfvenom, Meterpreter, setup lab legal, metodologi PTES, katalog
  studi kasus per-CVE (vsftpd, Samba, EternalBlue, BlueKeep, Shellshock,
  Heartbleed, Log4Shell, Dirty COW, PrintNightmare, Spring4Shell), integrasi
  Nmap/Bettercap/Burp/sqlmap/Hydra/BloodHound, Active Directory, privilege
  escalation, pivoting, otomasi resource script, Metasploit MCP Server (msfmcpd),
  pertahanan Blue Team, dan pelaporan. Gunakan saat pengguna ingin belajar atau
  menjalankan Metasploit pada sistem milik sendiri atau yang berizin.
license: Apache-2.0
version: 1.0.0
metadata:
  sumber: "Panduan Lengkap Metasploit Framework (Edisi Lengkap 2026, 519 hal.) + https://docs.metasploit.com/"
  bahasa: id
  kategori: keamanan-siber / authorized-pentest
---

# Metasploit untuk Hermes — Skill Entry Point

Skill ini memberi agen (Hermes, Claude, atau Custom GPT) kemampuan memandu
penggunaan **Metasploit Framework** untuk pengujian penetrasi yang **sah**.
Materi diringkas dari buku *Panduan Lengkap Metasploit Framework* (62 bab +
lampiran A–J) dan disinkronkan dengan dokumentasi resmi `https://docs.metasploit.com/`.

> ⚠️ **Prasyarat mutlak:** baca `DISCLAIMER.md` (§1) dan patuhi `AGENTS.md` (§2).
> Hanya untuk sistem milik sendiri atau yang berizin tertulis.

## Cara agen memakai skill ini

1. **Tentukan maksud pengguna** → petakan ke salah satu perintah slash
   (lihat tabel di `AGENTS.md` §2.5) atau ke berkas rujukan.
2. **Jalankan gerbang otorisasi** (`AGENTS.md` §2.1) sebelum apa pun yang
   menyentuh target nyata.
3. **Muat hanya rujukan yang relevan** dari `references/` (jangan muat semua).
4. **Dahulukan langkah non-destruktif** (recon → enumerasi → analisis → baru
   eksploitasi di lab/izin), lalu pasangkan dengan **deteksi + mitigasi**.
5. **Tutup dengan pelaporan** bila ini bagian dari engagement.

## Peta berkas rujukan (`references/`)

| Berkas | Isi (bab buku) | Kapan dimuat |
|--------|----------------|--------------|
| `fondasi.md` | Bagian I — jaringan TCP/IP & OSI, Linux, CIA triad, hukum & etika | pemula / konsep dasar |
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

## Alur singkat end-to-end (lab/izin)

```
/msf-lab        → bangun Metasploitable + attacker VM di jaringan host-only
/msf-recon      → nmap + modul auxiliary/scanner/* untuk enumerasi
/msf-scan IP    → konfirmasi port & versi layanan (non-destruktif)
# analisis kerentanan → cocokkan versi ke modul (blackbox.md)
/msf-exploit samba   → use exploit/..., set RHOSTS/LHOST, run  (DI LAB)
# post-exploitation terukur (framework.md: Meterpreter)
/msf-report     → susun temuan + bukti + remediasi (pertahanan-pelaporan.md)
```

## Catatan lisensi & sumber

Materi adalah tulisan ulang orisinal berdasarkan buku sumber dan dokumentasi
resmi Metasploit (BSD/open-source milik Rapid7). Nama modul, perintah, dan CVE
bersifat faktual. Lihat `LICENSE` dan `README.md` §7.

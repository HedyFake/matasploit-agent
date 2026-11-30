# metasploit-hermes

> **§7 — Panduan plugin.** Skill/plugin Metasploit Framework untuk agen (Hermes,
> Claude, Custom GPT) — pengujian penetrasi yang **sah** (authorized / lab-only),
> dari fondasi hingga mahir, dengan sisi pertahanan & pelaporan.

Materi diringkas-ulang (orisinal) dari buku *Panduan Lengkap Metasploit Framework*
(Edisi Lengkap 2026, 519 hal., 62 bab + lampiran A–J) dan disinkronkan dengan
dokumentasi resmi **https://docs.metasploit.com/**.

## ⚠️ Baca dulu
- **`DISCLAIMER.md`** (§1) — peringatan hukum & etika (UU ITE, RoE).
- **`AGENTS.md`** (§2) — kontrak perilaku agen & gerbang otorisasi.
- Hanya untuk sistem **milik sendiri / berizin tertulis / lab terisolasi**.

## Struktur

```
metasploit-hermes/
├── SKILL.md                      # entry point skill (frontmatter + peta berkas)
├── plugin.yaml                   # manifest plugin Hermes (opsional)
├── __init__.py                   # entrypoint: /msf, /msf-lab, /msf-recon,
│                                 #   /msf-scan, /msf-exploit, /msf-report
├── references/
│   ├── fondasi.md                # Bagian I — jaringan, Linux, keamanan, hukum
│   ├── framework.md              # Bagian II — arsitektur, msfconsole, msfvenom, Meterpreter
│   ├── lab-metodologi.md         # Bab 9–10 — lab legal + PTES
│   ├── codereview.md             # §4 — anatomi & audit modul Ruby + dev
│   ├── blackbox.md               # §5 — recon + katalog studi kasus per-CVE
│   ├── tools.md                  # §6 — Nmap, Bettercap, Burp, sqlmap, Hydra, BloodHound…
│   ├── pertahanan-pelaporan.md   # Bagian V — Blue Team + pelaporan
│   ├── mcp-otomasi.md            # resource script + Metasploit MCP Server (msfmcpd)
│   └── referensi.md              # Lampiran A–J — perintah, port, modul, glosarium, CVE
├── scripts/
│   └── scanner_kustom.py         # scanner Python NON-DESTRUKTIF (port + banner)
├── gpt/
│   └── custom-gpt-instructions.md# instruksi Custom GPT
├── AGENTS.md                     # §2 — kontrak agen
├── DISCLAIMER.md                 # §1 — hukum & etika
├── README.md                     # §7 — berkas ini
└── LICENSE                       # Apache-2.0
```

> Catatan pemetaan: nama berkas `codereview.md`, `blackbox.md`, `tools.md`
> mengikuti pola skill audit web milik Anda, tetapi di sini isinya diadaptasi ke
> Metasploit (lihat tabel di `SKILL.md`).

## Cara pakai

### Sebagai plugin Hermes
Letakkan folder ini di direktori plugin Hermes Anda. Hermes membaca `plugin.yaml`
+ `SKILL.md`, lalu memanggil `register()` di `__init__.py` untuk mendaftarkan
perintah slash.

### Sebagai CLI mandiri (uji cepat)
```bash
python3 __init__.py                      # daftar perintah
python3 __init__.py msf                   # playbook utama
python3 __init__.py msf-lab               # panduan lab
python3 __init__.py msf-scan 192.168.56.101 21,22,80,139,445
```

### Scanner non-destruktif langsung
```bash
python3 scripts/scanner_kustom.py --yes-authorized 192.168.56.101 21,22,80,445
```
Tanpa `--yes-authorized`, scanner menolak berjalan.

### Sebagai Custom GPT
Gunakan `gpt/custom-gpt-instructions.md` sebagai Instructions, dan unggah
`references/*.md` sebagai knowledge files.

### Integrasi eksekusi (opsional, berizin)
Untuk eksekusi terprogram, hubungkan ke **Metasploit MCP Server resmi
(`msfmcpd`)** — lihat `references/mcp-otomasi.md`. Biarkan *dangerous-actions
gate* tertutup kecuali ada otorisasi eksplisit; mulai dari 12 tool read-only.

## Perintah slash

| Perintah | Fungsi | Menyentuh target |
|----------|--------|------------------|
| `/msf` | Playbook + metodologi PTES | — |
| `/msf-lab` | Setup lab legal terisolasi | — |
| `/msf-recon` | Panduan recon & enumerasi | tidak langsung |
| `/msf-scan <target> [ports]` | Scanner port & banner non-destruktif | read-only |
| `/msf-exploit <layanan\|cve>` | Eksploitasi terpandu (butuh otorisasi) | ya |
| `/msf-report` | Rangka laporan pentest | — |

## Lisensi & atribusi
- Kode & dokumentasi plugin: **Apache-2.0** (lihat `LICENSE`).
- Metasploit Framework adalah milik **Rapid7** (lisensi BSD/open-source); nama
  modul, perintah, dan CVE bersifat faktual/publik.
- Materi naratif adalah tulisan ulang orisinal, bukan salinan buku sumber.

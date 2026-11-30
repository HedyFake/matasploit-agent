# Laboratorium Legal & Metodologi PTES (Bab 9–10)

## Membangun laboratorium yang legal dan terisolasi

Tujuan: berlatih tanpa menyentuh sistem orang lain. Prinsip: **isolasi penuh**.

### Topologi minimal

- **Hypervisor**: VirtualBox / VMware / KVM.
- **Jaringan host-only atau internal** (mis. `192.168.56.0/24`). **Jangan**
  jembatani (*bridge*) lab ke jaringan produksi atau internet untuk VM rentan.
- **Attacker VM**: Kali Linux / Parrot (Metasploit sudah terpasang).
- **Target VM rentan** (pilih sesuai latihan):
  - **Metasploitable 2** — Linux penuh layanan rentan (vsftpd, Samba, UnrealIRCd,
    distcc, Java RMI, Tomcat, MySQL/PostgreSQL, VNC, NFS, Telnet, dsb.).
  - **Metasploitable 3** — Windows & Linux modern.
  - **VulnHub**, image **OWASP** (BWAPP/Juice Shop untuk web), lab AD (GOAD).
- **Snapshot** setiap VM sebelum latihan agar mudah dikembalikan.

### Checklist keamanan lab

- [ ] Adaptor jaringan VM rentan = host-only/internal (bukan NAT/bridge).
- [ ] Tidak ada data pribadi nyata di dalam lab.
- [ ] Snapshot bersih tersimpan.
- [ ] Catat alamat IP attacker & target (`ip a`).
- [ ] Verifikasi konektivitas satu arah: attacker → target (`ping`, `/msf-scan`).

### Verifikasi cepat

```bash
msfconsole -q
msf6 > db_status
msf6 > workspace -a lab
msf6 > db_nmap -sV 192.168.56.101
msf6 > services
```

## PTES — Penetration Testing Execution Standard (7 fase)

Kerangka metodologi yang dipakai plugin ini sebagai alur default.

1. **Pre-engagement Interactions** — definisikan lingkup, RoE, izin tertulis,
   jendela waktu, kontak darurat, penanganan data. *Tanpa ini, berhenti.*
2. **Intelligence Gathering (Reconnaissance)** — OSINT pasif + recon aktif ringan;
   petakan aset, domain, layanan. (lihat `blackbox.md` → Reconnaissance)
3. **Threat Modeling** — identifikasi aset bernilai & jalur serangan paling mungkin.
4. **Vulnerability Analysis** — cocokkan layanan/versi dengan kerentanan & modul;
   verifikasi dengan `check` sebelum eksekusi.
5. **Exploitation** — picu kerentanan **di lab/izin**; dahulukan modul ranking
   tinggi; hindari teknik berisiko DoS pada produksi.
6. **Post-Exploitation** — tentukan nilai akses (data, pivot, persistence
   *hanya bila RoE mengizinkan*), kumpulkan bukti minimal yang perlu.
7. **Reporting** — dokumentasikan temuan, dampak, bukti, dan **remediasi**
   (lihat `pertahanan-pelaporan.md`).

> Setiap fase ofensif selalu dipasangkan dengan catatan **deteksi & mitigasi**
> agar hasil pengujian langsung dapat ditindaklanjuti tim bertahan.

### Alur ringkas di msfconsole (lab)

```
workspace -a klien       # pisahkan data
db_nmap -sV -p- <target> # enumerasi → DB
vulns ; services         # tinjau temuan
use <modul>              # pilih modul yang cocok
set RHOSTS <target> ; check   # verifikasi dulu
run                      # eksekusi (lab/izin)
sessions -i <id>         # interaksi
# post-exploitation terukur, lalu bersih-bersih & laporan
```

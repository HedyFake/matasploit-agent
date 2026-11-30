# Pertahanan (Blue Team) & Pelaporan (Bagian V)

## Sudut pandang Blue Team & mitigasi (Bab 34)

Setiap teknik ofensif punya pasangan defensif. Prinsip lintas-kasus:

- **Patch & vulnerability management** — mayoritas studi kasus (EternalBlue,
  BlueKeep, Heartbleed, Log4Shell, Spring4Shell, PrintNightmare, Dirty COW)
  tertutup oleh *patch* tepat waktu.
- **Pengerasan (hardening)** — matikan layanan/protokol usang (SMBv1, Telnet,
  r-services, X11 terbuka, VNC tanpa auth); hapus kredensial default.
- **Segmentasi & least privilege** — batasi jalur lateral; pisahkan aset kritis.
- **Enkripsi & manajemen kunci** — TLS kuat; rotasi kunci setelah insiden
  (pelajaran Heartbleed).
- **Egress filtering** — batasi koneksi keluar (menahan reverse shell & JNDI).

### Deteksi

- **IDS/IPS** (Suricata/Snort) untuk tanda tangan serangan (EternalBlue,
  Shellshock `() { :; };`, pola `${jndi:`).
- **EDR** untuk perilaku pasca-eksploitasi: injeksi proses, `migrate`,
  `getsystem`, dump kredensial.
- **Logging terpusat (SIEM)**: autentikasi gagal beruntun, pembuatan layanan,
  perubahan konfigurasi, anomali SMB/RDP.
- **Baseline & anomali**: lonjakan scan, koneksi ke port tak biasa, trafik SMB
  lateral.
- **Threat hunting & tren** (Bab 62): hipotesis-driven, MITRE ATT&CK mapping.

### Pemetaan ke MITRE ATT&CK (ringkas)

| Fase plugin | Taktik ATT&CK |
|-------------|---------------|
| Recon/scan | Reconnaissance, Discovery |
| Exploitation | Initial Access, Execution |
| Meterpreter/post | Privilege Escalation, Credential Access, Collection |
| Pivoting | Lateral Movement |
| clearev/persistence | Defense Evasion, Persistence |

## Pelaporan hasil pengujian (Bab 35)

Laporan adalah **produk akhir** engagement. Rangka standar:

### 1. Ringkasan Eksekutif
- Tujuan & lingkup pengujian, periode, tim.
- Temuan utama dalam bahasa non-teknis + tingkat risiko keseluruhan.

### 2. Lingkup & Metodologi
- Aset dalam lingkup, RoE, batasan, metodologi (PTES), alat yang dipakai.

### 3. Temuan (per item)
Untuk setiap temuan:
- **Judul** & **tingkat keparahan** (CVSS + dampak bisnis).
- **Deskripsi** kerentanan & **lokasi** (host/port/endpoint).
- **Bukti** (Proof of Concept) — minimal perlu, redaksi data sensitif.
- **Dampak** jika dieksploitasi.
- **Rekomendasi remediasi** yang konkret & dapat ditindaklanjuti.
- **Referensi** (CVE, advisory, OWASP/CWE).

### 4. Rekomendasi Strategis
- Pola akar masalah (mis. manajemen patch lemah, kredensial default) & perbaikan
  sistemik.

### 5. Lampiran
- Daftar lengkap host/layanan, log, metodologi rinci.

### Template temuan (ringkas)

```
[ID-001] EternalBlue (MS17-010) — KRITIS (CVSS 9.8)
Host/Port : 192.168.56.20 : 445 (SMBv1)
Bukti     : check -> Vulnerable; sesi Meterpreter diperoleh di lab
Dampak    : RCE tanpa autentikasi, penguasaan penuh host, titik pivot
Remediasi : terapkan patch MS17-010; nonaktifkan SMBv1; blokir 445 dari luar;
            segmentasi; pantau anomali SMB
Referensi : CVE-2017-0144, Microsoft MS17-010
```

### Praktik baik pelaporan
- Objektif, dapat direproduksi, bebas jargon berlebih di ringkasan eksekutif.
- Prioritaskan temuan berdasarkan risiko, bukan jumlah.
- Sertakan **sisi positif** (kontrol yang sudah baik).
- Serahkan & diskusikan; dukung verifikasi perbaikan (*retest*).

# Otomasi: Resource Script, RPC, & Metasploit MCP Server

> Cara menjalankan Metasploit secara terprogram — termasuk jembatan resmi untuk
> **agen AI**. Untuk sistem milik sendiri / berizin / lab saja.

## 1. Resource script (Bab 33)

Berkas `.rc` berisi perintah msfconsole yang dijalankan berurutan.

```bash
# lab.rc
workspace -a lab
db_nmap -sV 192.168.56.101
use auxiliary/scanner/smb/smb_version
set RHOSTS 192.168.56.101
run
```

Jalankan: `msfconsole -q -r lab.rc`, atau dari dalam: `resource lab.rc`.
Resource script juga mendukung blok Ruby `<ruby> ... </ruby>` untuk logika.
msfconsole otomatis memuat `~/.msf4/msfconsole.rc` saat start.

## 2. RPC (msfrpcd)

Layanan RPC memungkinkan kontrol Metasploit dari program eksternal.

```bash
msfrpcd -U user -P password -p 55553 -a 127.0.0.1
# API: MessagePack atau JSON-RPC
```

Pustaka klien (Python: `pymetasploit3`) dapat `console.write`, menjalankan modul,
dan membaca sesi. Ini fondasi di bawah MCP Server.

## 3. Metasploit MCP Server resmi (`msfmcpd`)

Dari dokumentasi resmi: `msfmcpd` memberi aplikasi AI akses **terstruktur &
aman** ke data dan eksekusi Metasploit lewat **Model Context Protocol (MCP)**.
Ia menjadi lapisan middleware antara klien AI (Claude Desktop, Cursor, agen
Hermes) dan Metasploit (`msfrpcd`).

### Menjalankan

```bash
./msfmcpd                              # default; auto-start RPC dgn kredensial acak bila perlu
./msfmcpd --user USER --password PASS  # kredensial eksplisit
./msfmcpd --config config/mcp_config.yaml
```

Flag penting: `--mcp-transport stdio|http`, `--enable-logging`, `--log-file`,
`--no-auto-start-rpc`, `-h`, `-v`.

Jika menonaktifkan auto-start RPC, jalankan sendiri:
`msfrpcd -U USER -P PASS -p 55553`.

### Transport

- **stdio** (default pada config contoh) — dipakai saat klien desktop meluncurkan server.
- **http** — `--mcp-transport http` (contoh listen `http://localhost:3000/`).
  Autentikasi HTTP: klien kirim **Bearer token** di header `Authorization`.
  Token stabil via `MSF_MCP_AUTH_TOKEN` atau `auth_token` di config.

### ⚠️ Dangerous Actions Gate (fitur keamanan utama)

**Empat tool dinonaktifkan secara default**: `msf_module_execute`,
`msf_module_check`, `msf_session_stop`, `msf_session_write` — karena dapat
mengubah keadaan framework, target, atau sesi. Saat gerbang tertutup, panggilan
mengembalikan error dan **RPC tidak pernah dipanggil**.

Buka gerbang (urutan presedensi):
1. `--enable-dangerous-actions`
2. `MSF_MCP_DANGEROUS_ACTIONS=true`
3. `mcp.dangerous_actions: true` di `mcp_config.yaml`

> Kebijakan plugin ini (AGENTS.md §2): **biarkan gerbang tertutup** kecuali ada
> otorisasi eksplisit atas target. Server mencetak peringatan saat gerbang dibuka.

### 16 Tool MCP

**Read-only (12, selalu aktif):**
`msf_search_modules`, `msf_module_info`, `msf_host_info`, `msf_service_info`,
`msf_vulnerability_info`, `msf_note_info`, `msf_credential_info`, `msf_loot_info`,
`msf_module_results`, `msf_running_stats`, `msf_session_list`, `msf_session_read`.

**Dangerous (4, bergerbang):**
`msf_module_execute`, `msf_module_check`, `msf_session_stop`, `msf_session_write`.

Tool berbasis database butuh DB aktif: `msfdb init` lalu `msfdb start`, lalu
restart server.

### Variabel lingkungan utama

`MSF_API_TYPE` (`messagepack`|`json-rpc`), `MSF_API_HOST`, `MSF_API_PORT`,
`MSF_API_SSL`, `MSF_API_ENDPOINT`, `MSF_API_USER`, `MSF_API_PASSWORD`,
`MSF_API_TOKEN`, `MSF_AUTO_START_RPC`, `MSF_MCP_TRANSPORT`, `MSF_MCP_HOST`,
`MSF_MCP_PORT`, `MSF_MCP_AUTH_TOKEN`, `MSF_MCP_DANGEROUS_ACTIONS`.

### Menghubungkan aplikasi AI (contoh `mcpServers`)

```json
{
  "mcpServers": {
    "metasploit": {
      "command": "/path/to/metasploit-framework/msfmcpd",
      "args": ["--config", "/path/to/config/mcp_config.yaml"],
      "env": {}
    }
  }
}
```

Uji dengan MCP Inspector:
`npx @modelcontextprotocol/inspector -- bundle exec ./msfmcpd`.

## 4. Pola integrasi untuk Hermes

Rekomendasi: Hermes memakai plugin ini untuk **pengetahuan & panduan** (non-
destruktif), lalu—bila dan hanya bila otorisasi terpenuhi—terhubung ke `msfmcpd`
untuk eksekusi. Mulai dengan **12 tool read-only** (search/info/list/read) untuk
recon & analisis; aktifkan 4 tool bergerbang hanya pada engagement berizin dengan
konfirmasi manual. Ini selaras dengan prinsip "non-destruktif dulu" di
`AGENTS.md` §2.4.

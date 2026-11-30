#!/usr/bin/env python3
"""
scanner_kustom.py — Scanner port & banner NON-DESTRUKTIF untuk plugin metasploit-hermes.

Tujuan: mengonfirmasi port TCP yang terbuka dan mengambil banner ringan agar
versi layanan dapat dicocokkan dengan modul Metasploit yang relevan — TANPA
mengeksploitasi, TANPA brute force, TANPA menulis apa pun ke target.

Yang DILAKUKAN:
  * TCP connect() biasa (seperti `nmap -sT`) ke daftar port.
  * Membaca banner yang dikirim layanan saat koneksi dibuka (read-only).
  * Mengirim satu probe teks minimal yang aman untuk HTTP/SMTP/FTP agar banyak
    layanan membalas baris versi (mis. "HEAD / HTTP/1.0").

Yang TIDAK DILAKUKAN:
  * Tidak ada payload, exploit, atau perintah administratif.
  * Tidak ada login / brute force kredensial.
  * Tidak ada penulisan, penghapusan, atau perubahan data target.

Pakai hanya pada sistem milik sendiri / berizin / lab. Lihat DISCLAIMER.md (§1).

Pemakaian:
    python3 scanner_kustom.py --yes-authorized <target> [ports] [--timeout 2]
Contoh:
    python3 scanner_kustom.py --yes-authorized 192.168.56.101 21,22,80,139,445,3306
    python3 scanner_kustom.py --yes-authorized 10.10.10.5            # port umum
"""

from __future__ import annotations

import argparse
import socket
import sys
from datetime import datetime, timezone

# Port umum + layanan yang sering muncul di lab (Metasploitable dll.)
DEFAULT_PORTS = [
    21, 22, 23, 25, 53, 80, 110, 111, 139, 143, 443, 445, 512, 513, 514,
    1099, 1524, 2049, 2121, 3306, 3389, 5432, 5900, 5985, 6000, 6667, 8009,
    8080, 8180, 8443,21,22,23,25,53,80,110,139,143,443,445,1433,1521,2049,
    3306,3389,5432,5900,6379,8080,8443,27017
]

# Probe aman (read-only) per port untuk memancing baris versi.
PROBES = {
    80: b"HEAD / HTTP/1.0\r\n\r\n",
    8080: b"HEAD / HTTP/1.0\r\n\r\n",
    8180: b"HEAD / HTTP/1.0\r\n\r\n",
    443: b"HEAD / HTTP/1.0\r\n\r\n",
    8443: b"HEAD / HTTP/1.0\r\n\r\n",
}

SERVICE_HINT = {
    21: "ftp", 22: "ssh", 23: "telnet", 25: "smtp", 53: "dns", 80: "http",
    110: "pop3", 111: "rpcbind", 139: "netbios-ssn", 143: "imap", 443: "https",
    445: "microsoft-ds/smb", 512: "exec", 513: "login", 514: "shell",
    1099: "java-rmi", 1524: "ingreslock(bindshell?)", 2049: "nfs",
    2121: "ftp-alt", 3306: "mysql", 3389: "rdp", 5432: "postgresql",
    5900: "vnc", 5985: "winrm", 6000: "x11", 6667: "irc", 8009: "ajp13",
    8080: "http-proxy", 8180: "http(tomcat?)", 8443: "https-alt",
}


def grab_banner(host: str, port: int, timeout: float) -> tuple[bool, str]:
    """Kembalikan (terbuka, banner). Hanya baca; satu probe aman bila perlu."""
    try:
        with socket.create_connection((host, port), timeout=timeout) as s:
            s.settimeout(timeout)
            banner = b""
            try:
                banner = s.recv(256)  # beberapa layanan kirim banner lebih dulu
            except (socket.timeout, OSError):
                pass
            if not banner and port in PROBES:
                try:
                    s.sendall(PROBES[port])
                    banner = s.recv(256)
                except (socket.timeout, OSError):
                    pass
            text = banner.decode("latin-1", "replace").strip().replace("\r", " ").replace("\n", " ")
            return True, text[:200]
    except (socket.timeout, ConnectionRefusedError, OSError):
        return False, ""


def parse_ports(spec: str | None) -> list[int]:
    if not spec:
        return DEFAULT_PORTS
    out: list[int] = []
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a, b = part.split("-", 1)
            out.extend(range(int(a), int(b) + 1))
        else:
            out.append(int(part))
    return out


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Scanner port & banner non-destruktif (authorized only).")
    ap.add_argument("target", help="IP atau hostname target (milik sendiri/izin/lab)")
    ap.add_argument("ports", nargs="?", default=None, help="daftar port, mis. 21,22,80 atau 1-1000")
    ap.add_argument("--timeout", type=float, default=2.0, help="timeout koneksi (detik)")
    ap.add_argument("--yes-authorized", action="store_true",
                    help="konfirmasi bahwa Anda berwenang atas target")
    args = ap.parse_args(argv)

    if not args.yes_authorized:
        print("TOLAK: jalankan ulang dengan --yes-authorized HANYA jika target milik Anda / berizin / lab.")
        print("Baca DISCLAIMER.md (§1) dan AGENTS.md (§2.1).")
        return 2

    try:
        ip = socket.gethostbyname(args.target)
    except OSError as e:
        print(f"Tidak dapat meresolusi {args.target}: {e}")
        return 1

    ports = parse_ports(args.ports)
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%SZ")
    print(f"# scanner_kustom.py (NON-DESTRUKTIF) — {ts}")
    print(f"# target: {args.target} ({ip})  port: {len(ports)}  timeout: {args.timeout}s\n")
    print(f"{'PORT':<8}{'STATE':<8}{'LAYANAN':<22}BANNER")
    print("-" * 72)

    open_count = 0
    findings = []
    for port in ports:
        is_open, banner = grab_banner(ip, port, args.timeout)
        if is_open:
            open_count += 1
            svc = SERVICE_HINT.get(port, "?")
            print(f"{port:<8}{'open':<8}{svc:<22}{banner}")
            findings.append((port, svc, banner))

    print("-" * 72)
    print(f"# selesai: {open_count} port terbuka dari {len(ports)} diperiksa.")
    if findings:
        print("\n# Langkah lanjut (DI LAB/IZIN): cocokkan banner/versi di atas dengan")
        print("# modul di references/blackbox.md, lalu verifikasi dengan `check` sebelum `run`.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

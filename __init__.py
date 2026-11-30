"""
metasploit-hermes — entrypoint plugin Hermes.

Mendaftarkan perintah slash:
    /msf           -> playbook utama + metodologi PTES
    /msf-lab       -> panduan membangun lab legal terisolasi
    /msf-recon     -> panduan recon & enumerasi
    /msf-scan      -> scanner port & banner non-destruktif (scripts/scanner_kustom.py)
    /msf-exploit   -> eksploitasi terpandu (BUTUH otorisasi — AGENTS.md §2.1)
    /msf-report    -> rangka laporan pentest

Desain framework-agnostik:
  * Jika runtime Hermes memanggil register(app), handler didaftarkan.
  * Jika dijalankan langsung (`python3 __init__.py <cmd> ...`), berjalan sebagai CLI.

Semua handler HANYA mengembalikan teks panduan atau menjalankan skrip
non-destruktif. Tidak ada eksploitasi yang dijalankan oleh berkas ini.
Lihat DISCLAIMER.md (§1) dan AGENTS.md (§2).
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

__version__ = "1.0.0"
__all__ = ["register", "COMMANDS", "run_command"]

BASE_DIR = Path(__file__).resolve().parent
REFERENCES = BASE_DIR / "references"
SCRIPTS = BASE_DIR / "scripts"


# --------------------------------------------------------------------------- #
# Util                                                                        #
# --------------------------------------------------------------------------- #
def _read(rel: str) -> str:
    """Baca berkas rujukan relatif terhadap akar plugin."""
    p = BASE_DIR / rel
    try:
        return p.read_text(encoding="utf-8")
    except OSError as e:
        return f"[metasploit-hermes] gagal membaca {rel}: {e}"


def _authorization_notice() -> str:
    return (
        "\n=== GERBANG OTORISASI (AGENTS.md §2.1) ===\n"
        "Perintah ini menyentuh target nyata. Lanjutkan HANYA jika target:\n"
        "  (a) milik Anda sendiri, ATAU\n"
        "  (b) Anda punya IZIN TERTULIS / Rules of Engagement, ATAU\n"
        "  (c) jelas merupakan LAB latihan (mis. Metasploitable, 192.168.56.0/24, HTB/VulnHub).\n"
        "Tanpa salah satu di atas, jangan lanjut. Lihat DISCLAIMER.md (§1).\n"
    )


# --------------------------------------------------------------------------- #
# Handler perintah                                                            #
# --------------------------------------------------------------------------- #
def cmd_msf(args=None, ctx=None) -> str:
    """Playbook utama: arahkan ke metodologi + peta rujukan."""
    return (
        "# /msf — Playbook Metasploit (authorized only)\n\n"
        "Urutan kerja default (dahulukan non-destruktif):\n"
        "  1. /msf-lab    — siapkan lab legal bila belum ada\n"
        "  2. /msf-recon  — reconnaissance & enumerasi\n"
        "  3. /msf-scan   — konfirmasi port & versi layanan (read-only)\n"
        "  4. analisis kerentanan — cocokkan versi ke modul (references/blackbox.md)\n"
        "  5. /msf-exploit — eksploitasi terpandu DI LAB/IZIN (butuh otorisasi)\n"
        "  6. post-exploitation terukur (references/framework.md: Meterpreter)\n"
        "  7. /msf-report — susun temuan + remediasi\n\n"
        "Metodologi referensi: PTES 7 fase (references/lab-metodologi.md).\n\n"
        "Muat rujukan sesuai kebutuhan — lihat SKILL.md untuk peta berkas lengkap."
    )


def cmd_msf_lab(args=None, ctx=None) -> str:
    """Panduan membangun lab legal terisolasi."""
    return _read("references/lab-metodologi.md")


def cmd_msf_recon(args=None, ctx=None) -> str:
    """Panduan recon & enumerasi (tidak menjalankan apa pun)."""
    body = _read("references/blackbox.md")
    # tampilkan bagian recon/enumerasi bila penanda ada, selain itu seluruhnya
    marker = "## Reconnaissance"
    if marker in body:
        body = body[body.index(marker):]
    return "# /msf-recon\n" + _authorization_notice() + "\n" + body


def cmd_msf_scan(args=None, ctx=None) -> str:
    """Jalankan scanner non-destruktif bawaan terhadap <target>."""
    argv = list(args or [])
    if not argv:
        return (
            "Pemakaian: /msf-scan <target> [ports]\n"
            "Contoh: /msf-scan 192.168.56.101 21,22,80,139,445\n"
            + _authorization_notice()
        )
    scanner = SCRIPTS / "scanner_kustom.py"
    cmd = [sys.executable, "-I", str(scanner), "--yes-authorized", *[str(a) for a in argv]]
    notice = _authorization_notice()
    try:
        out = subprocess.run(
            cmd, capture_output=True, text=True, timeout=300
        )
        return notice + "\n" + (out.stdout or "") + (out.stderr or "")
    except Exception as e:  # noqa: BLE001
        return notice + f"\n[metasploit-hermes] gagal menjalankan scanner: {e}"


def cmd_msf_exploit(args=None, ctx=None) -> str:
    """Eksploitasi terpandu — mengembalikan panduan, bukan menjalankan exploit."""
    target = " ".join(str(a) for a in (args or [])) or "<layanan|cve>"
    guide = _read("references/blackbox.md")
    return (
        f"# /msf-exploit {target}\n"
        + _authorization_notice()
        + "\nCatatan: handler ini TIDAK menjalankan exploit. Ia memberi panduan "
        "langkah msfconsole yang harus Anda jalankan sendiri DI LAB/IZIN, dan "
        "selalu dipasangkan dengan deteksi+mitigasi (references/pertahanan-pelaporan.md).\n\n"
        + guide
    )


def cmd_msf_report(args=None, ctx=None) -> str:
    """Rangka laporan pentest."""
    body = _read("references/pertahanan-pelaporan.md")
    marker = "## Pelaporan"
    if marker in body:
        body = body[body.index(marker):]
    return "# /msf-report\n\n" + body


COMMANDS = {
    "msf": cmd_msf,
    "msf-lab": cmd_msf_lab,
    "msf-recon": cmd_msf_recon,
    "msf-scan": cmd_msf_scan,
    "msf-exploit": cmd_msf_exploit,
    "msf-report": cmd_msf_report,
}


# --------------------------------------------------------------------------- #
# Registrasi ke Hermes                                                        #
# --------------------------------------------------------------------------- #
def register(app=None):
    """
    Dipanggil oleh runtime Hermes. `app` diharapkan punya salah satu dari:
        app.register_command(name, handler, help=...)
        app.command(name)(handler)        (dekorator)
    Jika tidak, kembalikan dict COMMANDS agar runtime mendaftarkannya sendiri.
    """
    if app is None:
        return COMMANDS
    for name, handler in COMMANDS.items():
        if hasattr(app, "register_command"):
            app.register_command(name, handler, help=(handler.__doc__ or "").strip())
        elif hasattr(app, "command"):
            try:
                app.command(name)(handler)
            except Exception:  # noqa: BLE001
                pass
    return COMMANDS


def run_command(name: str, *args) -> str:
    """Jalankan satu perintah berdasarkan nama (untuk CLI / pengujian)."""
    handler = COMMANDS.get(name.lstrip("/"))
    if handler is None:
        return f"Perintah tidak dikenal: {name}\nTersedia: {', '.join('/'+c for c in COMMANDS)}"
    return handler(list(args))


# --------------------------------------------------------------------------- #
# Mode CLI mandiri                                                            #
# --------------------------------------------------------------------------- #
def _main(argv):
    if not argv:
        print("metasploit-hermes v" + __version__)
        print("Perintah: " + ", ".join("/" + c for c in COMMANDS))
        print("Pemakaian: python3 __init__.py <perintah> [argumen...]")
        print("Baca DISCLAIMER.md (§1) dan AGENTS.md (§2) lebih dulu.")
        return 0
    print(run_command(argv[0], *argv[1:]))
    return 0


if __name__ == "__main__":
    raise SystemExit(_main(sys.argv[1:]))

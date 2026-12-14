#!/usr/bin/env python3
"""Igelnet CLI: passive Wi-Fi device inventory for Termux/Linux.

This tool only reads locally exposed system information. It does not inject
802.11 frames, change interface settings, or attempt exploitation.
"""
from __future__ import annotations

import os
import platform
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INVENTORY = ROOT / "defensive-tests" / "collect-wifi-inventory.sh"
REPORTS = ROOT / "reports"

GREEN = "\033[92m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
RED = "\033[91m"
DIM = "\033[2m"
RESET = "\033[0m"
BOLD = "\033[1m"


def color_enabled() -> bool:
    return sys.stdout.isatty() and os.environ.get("NO_COLOR") is None


def c(value: str, shade: str) -> str:
    return f"{shade}{value}{RESET}" if color_enabled() else value


def pause() -> None:
    input("\nTekan Enter untuk kembali ke menu...")


def banner() -> None:
    print(c(r"""
  _____ _____ _____ _     _   _ _____ _____
 |_   _| ____| ____| |   | \ | | ____|_   _|
   | | |  _| |  _| | |   |  \| |  _|   | |
   | | | |___| |___| |___| |\  | |___  | |
   |_| |_____|_____|_____|_| \_|_____| |_|
""", GREEN))
    print(c("       WiFi Security Research Toolkit", CYAN))
    print(c("       Termux / Linux Edition", DIM))
    print()


def run_inventory() -> tuple[int, str]:
    if not INVENTORY.is_file():
        return 2, f"Skrip inventaris tidak ditemukan: {INVENTORY}"
    bash = shutil.which("bash")
    if not bash:
        return 2, "Bash tidak ditemukan. Pasang bash terlebih dahulu."
    try:
        result = subprocess.run(
            [bash, str(INVENTORY)],
            cwd=ROOT,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            timeout=90,
            check=False,
        )
        return result.returncode, result.stdout
    except subprocess.TimeoutExpired as exc:
        output = exc.stdout or ""
        if isinstance(output, bytes):
            output = output.decode(errors="replace")
        return 124, output + "\nPemeriksaan melewati batas waktu 90 detik."
    except OSError as exc:
        return 2, f"Gagal menjalankan pemeriksaan: {exc}"


def show_device_info() -> None:
    print(c("\n[ DEVICE INFORMATION ]", CYAN))
    print(f"Platform : {platform.platform()}")
    print(f"System   : {platform.system()}")
    print(f"Release  : {platform.release()}")
    print(f"Machine  : {platform.machine()}")
    print(f"Python   : {platform.python_version()}")
    if "ANDROID_ROOT" in os.environ or "com.termux" in os.environ.get("PREFIX", ""):
        print(c("Environment: Android / Termux terdeteksi", GREEN))
    else:
        print(c("Environment: Linux atau lingkungan Python lain", YELLOW))
    print(c("\nCatatan: identitas perangkat Android tidak selalu membuka detail chipset/driver ke Termux.", YELLOW))
    pause()


def adapter_analysis(save: bool = False) -> str:
    print(c("\n[ PASSIVE WI-FI INVENTORY ]", CYAN))
    print("Mengumpulkan informasi yang tersedia secara lokal...")
    code, output = run_inventory()
    print()
    print(output if output.strip() else "(Tidak ada output dari skrip.)")
    if save:
        REPORTS.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        path = REPORTS / f"igelnet-audit-{stamp}.txt"
        header = (
            "IGELNET PASSIVE AUDIT REPORT\n"
            f"Generated: {datetime.now().astimezone().isoformat()}\n"
            f"Exit code: {code}\n"
            "Scope: read-only local inventory; no exploitability test performed.\n"
            + "=" * 64 + "\n"
        )
        path.write_text(header + output, encoding="utf-8")
        print(c(f"\nLaporan tersimpan: {path.relative_to(ROOT)}", GREEN))
    return output


def menu() -> None:
    while True:
        banner()
        print(c("  [01] Device & OS Information", GREEN))
        print(c("  [02] Wi-Fi Adapter / Chipset Inventory", GREEN))
        print(c("  [03] Driver & Firmware Evidence", GREEN))
        print(c("  [04] Vulnerability Assessment Guide", GREEN))
        print(c("  [05] Generate Audit Report", GREEN))
        print(c("  [00] Exit", YELLOW))
        print()
        choice = input(c("igelnet@termux:~$ ", BOLD)).strip().lower()

        if choice in {"0", "00", "q", "quit", "exit"}:
            print(c("Igelnet selesai. Tetap lakukan audit secara berizin.", DIM))
            break
        if choice in {"1", "01"}:
            show_device_info()
        elif choice in {"2", "02"}:
            adapter_analysis()
            pause()
        elif choice in {"3", "03"}:
            print(c("\n[ DRIVER & FIRMWARE EVIDENCE ]", CYAN))
            print("Menu ini menjalankan inventaris lokal yang sama, lalu menampilkan")
            print("bagian driver, modul kernel, dan petunjuk firmware jika Android")
            print("atau Linux mengizinkan aksesnya.")
            adapter_analysis()
            pause()
        elif choice in {"4", "04"}:
            print(c("\n[ VULNERABILITY ASSESSMENT ]", CYAN))
            print("Status yang dapat diberikan:")
            print("  - POTENTIALLY AFFECTED: bukti cocok dengan perangkat/driver terdampak.")
            print("  - NO MATCH FOUND: tidak ditemukan kecocokan pada data yang tersedia.")
            print("  - INCONCLUSIVE: data chipset, driver, atau versi firmware tidak cukup.")
            print(c("\nInventaris pasif saja tidak dapat membuktikan perangkat aman atau rentan.", YELLOW))
            print("Temuan artikel berfokus pada sisi Access Point dengan driver tertentu.")
            print("Adapter Android sebagai client bukan otomatis terdampak oleh bug AP.")
            pause()
        elif choice in {"5", "05"}:
            adapter_analysis(save=True)
            pause()
        else:
            print(c("Pilihan tidak dikenal. Masukkan 01 sampai 05 atau 00.", RED))
            pause()


if __name__ == "__main__":
    try:
        menu()
    except KeyboardInterrupt:
        print("\nDihentikan oleh pengguna.")

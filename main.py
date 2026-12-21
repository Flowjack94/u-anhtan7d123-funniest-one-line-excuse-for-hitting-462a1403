"""Tulis satu kalimat alasan menekan tombol snooze ke berkas entry.txt."""

import os
from pathlib import Path

# Kalimat tunggal yang menjadi isi entry; sengaja dibuat seperti negosiasi
# singkat dengan alarm yang terlalu bersemangat di pagi hari.
ENTRY = "Five more minutes, please: stop screaming and I won't tell everyone you woke a grown adult at 6:47 like the house was on fire and you were the hero."

# Pemeriksaan cepat agar format entry tidak berubah tanpa sengaja.
assert len(ENTRY) == 148
assert ENTRY.endswith(".")
assert ENTRY.count(".") == 1
assert "\n" not in ENTRY
assert ENTRY.startswith("Five more minutes")
assert "6:47" in ENTRY


def main() -> None:
    # Folder keluaran bisa diarahkan lewat variabel lingkungan saat pengujian.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

from pathlib import Path
import os, subprocess, sys
root = Path(__file__).resolve().parents[2]
day = sys.argv[1]
folder = root / "attachments/nhap-hang-victory" / ("NhapHang_Victory_" + day)
base = Path("/data/state/ocr-apt/root")
env = os.environ.copy()
env["LD_LIBRARY_PATH"] = str(base / "usr/lib/x86_64-linux-gnu")
env["TESSDATA_PREFIX"] = str(base / "usr/share/tesseract-ocr/5/tessdata")
out = folder / "kiem-tra/ocr"
out.mkdir(parents=True, exist_ok=True)
for image in sorted((folder / "nguon").glob("*.jpg")):
    subprocess.run([str(base / "usr/bin/tesseract"), str(image), str(out / image.stem), "-l", "vie+eng", "--psm", "6"], env=env, check=True)
print("OCR saved:", out)

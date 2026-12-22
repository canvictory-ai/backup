#!/usr/bin/env python3
"""Check supplier import workbooks in a daily folder before sending."""
from __future__ import annotations
def image_id(path):
    from PIL import Image
    from hashlib import sha256
    from pathlib import Path
    path = Path(path)
    digest = sha256(path.read_bytes()).hexdigest()
    with Image.open(path) as im:
        pixels = list(im.convert("L").resize((9, 8)).getdata())
    bits = 0
    for y in range(8):
        for x in range(8):
            bits = (bits << 1) | (pixels[y*9+x] > pixels[y*9+x+1])
    return digest, format(bits, "016x")

import argparse
from pathlib import Path
from openpyxl import load_workbook

IMPORT_HEADERS = ['Mã hàng', 'Tên hàng', 'Đơn vị tính', 'Đơn giá', 'Giảm giá', 'Giảm giá (%)', 'Số lượng']
RETURN_HEADERS = ['Mã hàng', 'Tên hàng', 'Đơn vị tính', 'Số lượng', 'Giá nhập', 'Giá trả lại', 'Giảm giá trả lại', 'Giảm giá trả lại (%)']
PRODUCT_PREFIXES = ('DanhSachSanPham', 'MauFileSanPham')
SKIP_NAMES = ('MauFileNhapHang.xlsx', 'MauFileTraHangNhap.xlsx', 'DoiChieu.xlsx')

def blank(row):
    return all(v is None or str(v).strip() == '' for v in row)

def num(v, label, path, row, errors):
    if v is None or v == '':
        errors.append(f'{path.name} row {row}: missing {label}')
        return None
    try:
        return float(v)
    except (TypeError, ValueError):
        errors.append(f'{path.name} row {row}: non-numeric {label}={v!r}')
        return None

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('folder', type=Path, help='daily folder containing supplier XLSX files')
    args = ap.parse_args()
    if not args.folder.is_dir():
        raise SystemExit(f'Folder not found: {args.folder}')
    errors, warnings = [], []
    supplier_total = {}
    seen_files = 0
    for path in sorted(args.folder.glob('*.xlsx')):
        if path.name in SKIP_NAMES or path.name.startswith(PRODUCT_PREFIXES):
            continue
        try:
            wb = load_workbook(path, data_only=True, read_only=True)
            ws = wb.active
            headers = [ws.cell(1, c).value for c in range(1, ws.max_column + 1)]
            returning = headers[:len(RETURN_HEADERS)] == RETURN_HEADERS
            expected = RETURN_HEADERS if returning else IMPORT_HEADERS
            if headers[:len(expected)] != expected:
                warnings.append(f'{path.name}: unrecognized header, skipped')
                continue
            seen_files += 1
            total = 0.0
            for rn, row in enumerate(ws.iter_rows(min_row=2, values_only=True), start=2):
                if blank(row):
                    continue
                code, name, unit = row[:3]
                if not code: errors.append(f'{path.name} row {rn}: missing item code')
                if not name: errors.append(f'{path.name} row {rn}: missing item name')
                if not unit: warnings.append(f'{path.name} row {rn}: missing unit')
                qty = num(row[3] if returning else row[6], 'quantity', path, rn, errors)
                price = num(row[5] if returning else row[3], 'unit price', path, rn, errors)
                if qty is not None and qty < 0: errors.append(f'{path.name} row {rn}: negative quantity')
                if price is not None and price < 0: errors.append(f'{path.name} row {rn}: negative price')
                if qty is not None and price is not None:
                    total += qty * price
            supplier_total[path.stem] = total
            wb.close()
        except Exception as exc:
            errors.append(f'{path.name}: cannot read workbook ({exc})')
    print(f'Files checked: {seen_files}')
    for supplier, total in supplier_total.items():
        print(f'{supplier}: line subtotal {total:,.0f}')
    for warning in warnings: print(f'WARNING: {warning}')
    for error in errors: print(f'ERROR: {error}')
    print('CHECK FAILED' if errors else 'CHECK PASSED (invoice totals and VAT still require comparison with original evidence)')
    return 1 if errors else 0

if __name__ == '__main__':
    raise SystemExit(main())

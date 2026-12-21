#!/usr/bin/env python3
"""Kiểm tra hồ sơ nhập/trả theo ngày. Xem HuongDanNhapHang.md."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from contextlib import closing
from datetime import date, datetime
from decimal import Decimal as D, ROUND_HALF_UP
from hashlib import sha256
import json
from pathlib import Path
import re
from statistics import median
import unicodedata
from zoneinfo import ZoneInfo

from openpyxl import load_workbook
from PIL import Image, ImageOps, UnidentifiedImageError

ROOT = Path(__file__).resolve().parents[2] / 'attachments/nhap-hang-victory'
ARCHIVE = ROOT / 'kiem-soat'
VN = ZoneInfo('Asia/Ho_Chi_Minh')
HEADERS = {
    'nhap': ['Mã hàng','Tên hàng','Đơn vị tính','Đơn giá','Giảm giá','Giảm giá (%)','Số lượng'],
    'tra': ['Mã hàng','Tên hàng','Đơn vị tính','Số lượng','Giá nhập','Giá trả lại','Giảm giá trả lại','Giảm giá trả lại (%)']
}


def check(ok, message):
    if not ok:
        raise ValueError(message)


def norm(v):
    return ' '.join(str(v if v is not None else '').casefold().split())


def key(v):
    s = unicodedata.normalize('NFD', norm(v).replace('đ','d'))
    return re.sub('[^a-z0-9]', '', s)


def num(v):
    n = D(str(v))
    check(n.is_finite() and n >= 0, f'Số không hợp lệ {v}')
    return n


def money(v):
    return v.quantize(D('1'), rounding=ROUND_HALF_UP)


def read(path):
    return json.loads(path.read_text(encoding='utf-8'), parse_float=D)


def rows(path, single=False):
    with closing(load_workbook(path, read_only=True, data_only=False)) as book:
        if single:
            check(len(book.worksheets) == 1, f'{path.name} cần đúng một trang')
        sheet = book.active
        sheet.reset_dimensions()
        return list(sheet.iter_rows(values_only=True))


def catalog(path, new=False):
    header, *data = rows(path, new)
    idx = [header.index(h) for h in ('Mã hàng','Tên hàng','ĐVT')]
    type_i, group_i = header.index('Loại hàng'), header.index('Nhóm hàng(3 Cấp)')
    result = defaultdict(set)
    for i, row in enumerate(data, 2):
        if not any(norm(x) for x in row):
            continue
        c, name, unit = [norm(row[k]) if k < len(row) else '' for k in idx]
        if new:
            check(c and name and norm(row[type_i]) == 'hàng hóa' and
                  norm(row[group_i]) == 'vật tư' and
                  c not in result and all(not norm(v) for k,v in enumerate(row)
                  if k not in (*idx,type_i,group_i)),
                  f'{path.name}:{i} cần loại hàng, nhóm hàng, mã, tên; ĐVT có thể trống theo nguồn')
        if c:
            result[c].add((name,unit))
    return result


def image_id(path):
    check(path.is_file() and path.stat().st_size, f'Thiếu bản gốc {path}')
    digest = sha256(path.read_bytes()).hexdigest()
    try:
        with Image.open(path) as img:
            small = ImageOps.exif_transpose(img).convert('L').resize((9,8))
            bits = ''.join('1' if small.getpixel((x,y)) > small.getpixel((x+1,y))
                           else '0' for y in range(8) for x in range(8))
            return digest, format(int(bits,2), '016x')
    except UnidentifiedImageError:
        check(path.suffix.lower() not in ('.jpg','.jpeg','.png','.webp','.heic'), f'Ảnh lỗi {path}')
        return digest, None


def history():
    head, *data = rows(ROOT/'SoLichSuGiaNhap.xlsx')
    check(tuple(head[:10]) == ('Ngày gửi phiếu','Mã hàng','Tên hàng','Đơn vị tính','Đơn giá gồm VAT',
          'Số lượng','Thành tiền dòng','Nhà cung cấp','Số phiếu','Loại chứng từ'), 'Sai mẫu sổ giá')
    prices = defaultdict(list)
    old = defaultdict(list)
    for r in data:
        if len(r)<11 or norm(r[9]) != 'nhập hàng' or not r[0] or not r[1] or not r[4]:
            continue
        d, code, u, p, supplier = date.fromisoformat(str(r[0])[:10]), norm(r[1]), norm(r[3]), num(r[4]), norm(r[7])
        if not (p and u and supplier and r[5] and num(r[5])):
            continue
        prices[code,u].append((d,p,supplier))
        old[d,key(supplier),key(r[8]) or norm(r[10])].append((code,u,num(r[5]),p))
    return prices, old


def price_info(records, day, supplier, current, qty, earlier):
    prior = sorted((v for v in records if v[0]<day), key=lambda v:v[0])
    prior.extend((day,p,s) for _,p,s in earlier)
    if not prior or not current:
        return {'note':'Chưa đủ cơ sở'}
    result = {}
    d,p,s = prior[-1]
    last = {(v,w) for t,v,w in prior if t==d}
    if earlier:
        last = {(v,w) for t,v,w in earlier if t==earlier[-1][0]}
    if len(last)==1:
        result['last'] = [str(d),p,s]
        if abs(current-p)*10 >= p:
            result['alert_pct'] = round(100*(current-p)/p,2)
    else:
        result['note'] = 'Lần gần nhất có nhiều giá/NCC cùng ngày, cần xác định giờ'
    for days in (30,90):
        window = [(v,w,str(t)) for t,v,w in prior if (day-t).days<=days]
        if window:
            result[f'min_{days}'] = min(window)
    recent = [(v,w,str(t)) for t,v,w in prior if (day-t).days<=90]
    if len(recent)>=3:
        base = median(v for v,_,_ in recent)
        result['median_90'] = base
        if current > base:
            result['above_median'] = current-base
    vendors = {}
    for t,v,w in prior:
        if (day-t).days<=90 and not re.fullmatch(r'ncc\s*\d+',w):
            vendors[w] = (v,str(t))
    result['vendors_last_90'] = vendors
    if not re.fullmatch(r'ncc\s*\d+',supplier):
        options = [(v,w,t) for w,(v,t) in vendors.items() if key(w)!=key(supplier) and v<current]
        if options:
            v,w,t = min(options)
            result['potential_only_verify_terms'] = [money((current-v)*qty),w,v,t]
    return result


def workbooks(folder):
    lines, products = {}, {}
    for f in sorted(folder.iterdir()):
        if f.suffix.lower()!='.xlsx' or f.name=='DoiChieu.xlsx':
            continue
        if f.name.startswith('DanhSachSanPham'):
            check(not products, 'Nhiều danh sách sản phẩm')
            products = catalog(f, True)
            check(products, 'Danh sách sản phẩm rỗng')
            continue
        head,*data = rows(f, True)
        while head and head[-1] is None:
            head = head[:-1]
        kind = next((k for k,h in HEADERS.items() if list(head)==h), None)
        check(kind, f'{f.name} sai tiêu đề hoặc sai mẫu')
        count = 0
        for i,r in enumerate(data,2):
            if not any(norm(x) for x in r):
                continue
            check(not any(norm(x) for x in r[len(head):]),f'{f.name}:{i} thừa cột')
            r = list(r[:len(head)])+[None]*(len(head)-len(r))
            check(not any(str(x).startswith('=') for x in r), f'{f.name}:{i} cần giá trị đã xác minh')
            lines[f.name,i] = (kind,r)
            count += 1
        check(count, f'{f.name} không có dòng hàng')
    check(lines, 'Không có dòng nhập/trả hợp lệ')
    return lines,products

def check_line(r, item, kind, master, aliases, where):
    c,name,u = map(norm,r[:3])
    check(c and name and c==norm(item['code']) and u==norm(item['unit'])
          and norm(item['source_name']), f'{where} sai/thiếu mã, tên gốc hoặc ĐVT')
    choices = master.get(c,set())
    check((name,u) in choices or ((name,'') in choices and not u) or
          ((name,'') in choices and item.get('unit_verified') is True),
          f'{where} tên/ĐVT không khớp master')
    codes = aliases.get(norm(item['source_name']),set())
    check(not codes or codes=={c}, f'{where} tên từng xác nhận có mã {codes}, cần đối chiếu')
    qty,price,discount,percent = (r[6],r[3],r[4],r[5]) if kind=='nhap' else (r[3],r[5],r[6],r[7])
    q,p = num(qty),num(price)
    check(q>0 and q==num(item['qty']), f'{where} sai số lượng')
    if kind=='tra' and (r[4] is not None or item.get('purchase_price') is not None):
        check(num(r[4])==num(item['purchase_price']),f'{where} sai giá nhập gốc')
    mode = item['vat']
    source = num(item['price'])
    if mode=='missing':
        check(source==p==0, f'{where} thiếu giá phải ghi 0')
    elif mode=='included':
        check(p==source, f'{where} sai giá đã gồm VAT')
    elif mode=='excluded':
        check(('rate' in item) != ('tax' in item), f'{where} cần thuế suất hoặc tiền thuế dòng')
        tax = q*source*num(item['rate'])/100 if 'rate' in item else num(item['tax'])
        check(money(q*p)==money(q*source+tax), f'{where} sai giá sau VAT')
    else:
        raise ValueError(f'{where} chưa rõ VAT')
    a,b = num(discount or 0),num(percent or 0)
    check(not (a and b) and a<=p and b<=100, f'{where} chiết khấu không hợp lệ')
    net = (p-a)*(1-b/100)
    amount = money(q*net)
    check(amount==num(item['amount']), f'{where} sai thành tiền {amount}')
    return c,u,q,p,amount,net


def validate(folder, save):
    evidence = read(folder/'ChungTu.json')
    day = date.fromisoformat(evidence['date'])
    check(folder.name.endswith(str(day)), 'Sai ngày thư mục')
    checkpoint = read(ROOT/'checkpoint.json')
    master = catalog(ROOT/'DanhSachSanPham_Kiotviet_master.xlsx')
    prices, old = history()
    aliases = defaultdict(set)
    for pair in checkpoint['product_alias_mappings'] + read(ROOT/'TenHangDaXacNhan.json'):
        aliases[norm(pair['alias'])].add(norm(pair['canonical_code']))
    lines,products = workbooks(folder)
    check(set(products)==set(map(norm,evidence['new_codes'])), 'Sai tập mã mới')
    for code,values in products.items():
        check(values<=master.get(code,set()),f'{code} chưa khớp master')
    ids,files,times = set(),{},{}
    for src in evidence['sources']:
        mid = src['id']
        ts = datetime.fromisoformat(src['sent'])
        check(isinstance(mid,str) and mid.strip() and mid not in ids and ts.tzinfo
              and ts.astimezone(VN).date()==day, f'Trùng ID hoặc sai ngày nguồn {mid}')
        ids.add(mid)
        times[mid] = ts.astimezone(VN)
        if src.get('verified') is True:
            files[mid] = image_id(folder/src['path'])
    check(len(ids)==evidence['source_count'], 'Thiếu/thừa tệp so với danh sách Zalo')
    docs = evidence['documents']
    check(len(docs)==evidence['document_count'], 'Sai số chứng từ gốc')
    numbers = defaultdict(set)
    previous = set(map(str,checkpoint['processed_receipts'])) | set(map(str,checkpoint['processed_message_ids']))
    for x in checkpoint['processed_invoice_keys']:
        if key(x.get('invoice_no')):
            numbers[key(x['supplier']),key(x['invoice_no'])].add(str(x['message_id']))
    signatures = defaultdict(set)
    images = {}
    for (d,s,ref),items in old.items():
        if d<day:
            signatures[s,tuple(sorted(items))].add(f'{d} {ref}')
    retained = {}
    for path in ARCHIVE.glob('????-??-??.json'):
        for prior in read(path)['approved']:
            ref = prior['ref']
            if path.stem == str(day):
                retained[ref] = prior
                continue
            for mid in prior['ids']:
                previous.add(mid)
            if prior['number']:
                numbers[prior['supplier'],prior['number']].update(prior['ids'])
            signatures[prior['supplier'],tuple(sorted((c,u,num(q),num(p)) for c,u,q,p in prior['items']))].add(ref)
            for digest,visual in prior['images']:
                images[digest] = (visual,ref)
    report = {'date':str(day),'approved':[], 'excluded':[], 'prices':[], 'suppliers':{},
              'totals':{'nhap':D(0),'tra':D(0)}}
    assigned, owner, covered, refs, seen_codes = set(), {}, Counter(), set(), set()
    today_prices = defaultdict(list)
    def sent_at(doc):
        return min(times[mid] for mid in doc['ids'])

    for doc in sorted(docs, key=sent_at):
        ref = doc['ref']
        check(norm(ref) and ref not in refs, f'Trùng định danh {ref}')
        refs.add(ref)
        srcs = doc['ids']
        check(srcs and len(set(srcs))==len(srcs) and set(srcs)<=ids,f'{ref} sai danh sách nguồn')
        covered.update(srcs)
        if doc['status']!='ok':
            check(doc['status'] in ('duplicate','pending') and norm(doc['reason']), f'{ref} thiếu lý do')
            if doc['status']=='duplicate':
                check(date.fromisoformat(doc['first_date'])<=day and norm(doc['first_ref']), f'{ref} thiếu phiếu đầu')
            report['excluded'].append(doc)
            continue
        check(set(srcs)<=files.keys(),f'{ref} nguồn chưa xác minh')
        vendor,number,kind = key(doc['supplier']),key(doc['number']),doc['kind']
        if re.fullmatch(r'ncc\d+',vendor):
            vendor = str(day)+'/'+vendor
        check(vendor and kind in HEADERS and doc['lines'],f'{ref} thiếu NCC, loại phiếu hoặc dòng')
        check(doc['line_count']==len(doc['lines']),f'{ref} sai số dòng nguồn')
        file = doc['file']
        check(owner.setdefault(file,vendor)==vendor,f'{file} lẫn NCC')
        amount, items, details = D(0), [], []
        for item in doc['lines']:
            pos = file,item['row']
            check(pos in lines and pos not in assigned, f'{ref} thiếu/trùng dòng {pos}')
            assigned.add(pos)
            actual,r = lines[pos]
            check(kind==actual,f'{ref} sai loại nhập/trả')
            c,u,q,p,value,net = check_line(r,item,kind,master,aliases,f'{ref} {pos}')
            seen_codes.add(c)
            amount += value
            items.append((c,u,q,p))
            details.append([*pos,*map(norm,r[:3]),str(q),str(p),str(value)])
            if kind=='nhap':
                earlier = [v for v in today_prices[c,u] if v[0]<sent_at(doc)]
                info = price_info(prices[c,u],day,norm(doc['supplier']),p,q,earlier)
                if p:
                    today_prices[c,u].append((sent_at(doc),p,norm(doc['supplier'])))
                if net!=p:
                    info.pop('potential_only_verify_terms',None)
                    info['note_discount']='So giá trước giảm, cần rà điều kiện chiết khấu'
                report['prices'].append([ref,item['row'],c,u,p,info])
        check(amount==num(doc['total']), f'{ref} tổng hạch toán sai, tính được {amount}')
        printed = doc['printed']
        if printed is None or num(printed)!=amount:
            check(norm(doc.get('explanation')) and doc.get('resolved') is True, f'{ref} chưa rõ chênh lệch')
        row = dict(ref=ref,ids=srcs,supplier=vendor,number=number,kind=kind,
                   items=[[c,u,str(q),str(p)] for c,u,q,p in items],details=details,
                   images=[list(files[mid]) for mid in srcs],total=str(amount),printed=None if printed is None else str(printed),
                   explanation=doc.get('explanation',''))
        if ref in retained:
            check(retained.pop(ref)==row,f'{ref} đã gửi nhưng nay thay đổi, phải đối chiếu bản điều chỉnh')
            row['sent_before']=True
        else:
            check(not set(srcs)&previous, f'{ref} ID đã xử lý, so lại phiếu cũ')
        if number:
            prior_ids = numbers[vendor,number]
            check(not prior_ids or (row.get('sent_before') and prior_ids<=set(srcs)),
                  f'{ref} trùng số phiếu {number} với {prior_ids}')
            prior_ids.update(srcs)
        hits = set(signatures[vendor,tuple(sorted(items))])
        for digest,visual in row['images']:
            for h,(v,other) in images.items():
                if digest==h or (visual and v and (int(visual,16)^int(v,16)).bit_count()<=4):
                    hits.add(other)
        if hits:
            check(set(doc.get('distinct_from',[]))==hits and norm(doc.get('distinct_proof')),
                  f'{ref} nghi trùng ảnh/nội dung, so lại {sorted(hits)}')
        signatures[vendor,tuple(sorted(items))].add(ref)
        for digest,visual in row['images']:
            images[digest]=(visual,ref)
        report['approved'].append(row)
        report['totals'][kind]+=amount
        totals=report['suppliers'].setdefault(doc['supplier'],{'nhap':D(0),'tra':D(0)})
        totals[kind]+=amount
    check(not retained, f'Thiếu phiếu đã gửi trong hồ sơ cả ngày {list(retained)}')
    check(set(covered)==ids, f'Nguồn chưa phân loại {ids-set(covered)}')
    check(assigned==set(lines), f'Dòng ngoài chứng từ {set(lines)-assigned}')
    check(set(products)<=seen_codes,'Mã mới ngoài chứng từ')
    for src in evidence['sources']:
        check(covered[src['id']]==src.get('document_count',1),f"Thiếu/thừa phiếu của {src['id']}")
    check(report['suppliers']==evidence['suppliers'],f"Sai tổng NCC {report['suppliers']}")
    check(report['totals']==evidence['totals'],f"Sai tổng ngày {report['totals']}")
    check(report['approved'], 'Không có phiếu hợp lệ')
    report['source_count']=len(ids)
    report['document_count']=len(docs)
    report['line_count']=len(assigned)
    report['new_refs']=[r['ref'] for r in report['approved'] if not r.get('sent_before')]
    if save:
        ARCHIVE.mkdir(exist_ok=True)
        record = ARCHIVE/f'{day}.json'
        for row in report['approved']:
            row.pop('sent_before',None)
        tmp = record.with_suffix('.tmp')
        tmp.write_text(json.dumps(report,ensure_ascii=False,indent=2,default=str), encoding='utf-8')
        tmp.replace(record)
    print(json.dumps(report,ensure_ascii=False,indent=2,default=str))


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('folder', type=Path)
    ap.add_argument('--record', action='store_true', help='Chỉ lưu chỉ mục chống trùng sau xác nhận gửi')
    args=ap.parse_args()
    try:
        validate(args.folder,args.record)
    except Exception as exc:
        print(f'CHECK FAILED - DỪNG GỬI: {type(exc).__name__}: {exc}')
        return 1
    print('CHECK PASSED - Đối chiếu lại với bản gốc trước khi gửi' if not args.record else 'Đã lưu chỉ mục')
    return 0


if __name__=='__main__':
    raise SystemExit(main())

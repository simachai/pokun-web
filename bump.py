#!/usr/bin/env python3
"""ใช้: python tools/bump.py 1.1.13 "สิ่งที่เปลี่ยนในเวอร์ชันนี้"
ปรับเลขเวอร์ชันใน index.html, package.json และ version.json ให้ตรงกัน"""
import re, json, sys, os
if len(sys.argv) < 2: sys.exit(__doc__)
v = sys.argv[1].lstrip('v'); notes = sys.argv[2] if len(sys.argv) > 2 else ''
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(root, 'index.html'); s = open(p, encoding='utf8').read()
s = re.sub(r"VER='v[^']*'", "VER='v%s'" % v, s); open(p, 'w', encoding='utf8').write(s)
p = os.path.join(root, 'package.json'); d = json.load(open(p, encoding='utf8')); d['version'] = v
json.dump(d, open(p, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
vj = os.path.join(root, 'version.json'); old = json.load(open(vj, encoding='utf8')) if os.path.exists(vj) else {}
old.update({'version': v, 'notes': notes or old.get('notes', '')})
json.dump(old, open(vj, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
print('ปรับเป็นเวอร์ชัน', v, 'แล้ว')

"""Gói three.js (bản module 2 tệp) thành một tệp script thường, để video.html mở được bằng file://.
Dùng: python tools/goi-three.py <thư mục package/build của three> <tệp ra>"""
import re, sys, os
sys.stdout.reconfigure(encoding="utf-8")
B, OUT = sys.argv[1], sys.argv[2]
core = open(os.path.join(B, "three.core.js"), encoding="utf-8").read()
mod = open(os.path.join(B, "three.module.js"), encoding="utf-8").read()

def names(block):
    r = []
    for x in block.split(","):
        x = x.strip()
        if x:
            a, _, b = x.partition(" as ")
            r.append((a.strip(), (b or a).strip()))
    return r

def tach(src):
    """Bỏ import/export, trả về (thân, tên import từ core, tên tái xuất từ core, tên xuất riêng)."""
    imp, re_ex, ex = [], [], []
    def f_imp(m): imp.extend(names(m[1])); return ""
    def f_re(m): re_ex.extend(names(m[1])); return ""
    def f_ex(m): ex.extend(names(m[1])); return ""
    src = re.sub(r"^import\s*\{([^}]*)\}\s*from\s*'[^']+';?", f_imp, src, flags=re.M)
    src = re.sub(r"^export\s*\{([^}]*)\}\s*from\s*'[^']+';?", f_re, src, flags=re.M)
    src = re.sub(r"^export\s*\{([^}]*)\};?", f_ex, src, flags=re.M)
    assert not re.search(r"^(import|export)\s", src, flags=re.M), "còn import/export chưa xử lý"
    return src, imp, re_ex, ex

cb, _, _, cex = tach(core)
mb, imp, rex, mex = tach(mod)
ret = lambda ex: "return {" + ",".join(f"{b}:{a}" if a != b else a for a, b in ex) + "};"
js = ("/* three.js r188 · MIT · đóng gói bằng tools/goi-three.py */\nwindow.THREE=(()=>{'use strict';\n"
      "const __c=(()=>{\n" + cb + "\n" + ret(cex) + "})();\n"
      "const __m=(()=>{\nconst {" + ",".join(f"{a}:{b}" if a != b else a for a, b in imp) + "}=__c;\n" + mb + "\n" + ret(mex) + "})();\n"
      "const o={...__m};" + "".join(f"o.{b}=__c.{a};" for a, b in rex) + "return o;})();\n")
open(OUT, "w", encoding="utf-8", newline="\n").write(js)
print(OUT, len(js) // 1024, "KB ·", len(rex), "tên từ core ·", len(mex), "tên từ module")

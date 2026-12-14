#!/usr/bin/env python3
"""產生疊在原本詞庫上的個人詞庫外殼。

Rime 的 *.dict.yaml 不能用 custom.yaml 打補丁，所以要讓個人詞庫
（personal_words.dict.yaml）參與整句組字，就得有一份詞庫「匯入原本詞庫的
全部表，再加上 personal_words」，然後在方案的 custom.yaml 裡把
translator/dictionary 指到它。

這個腳本從原本的詞庫（例如洋蔥的 bo_mixin.extended.dict.yaml）讀出
import_tables，產生 personal.extended.dict.yaml。洋蔥更新、匯入清單變了之後，
重跑一次就會跟上，不用手動對。

用法（在 Rime 使用者資料夾裡跑）：
    python3 tools/personal_dict.py                 # 用下面 BASE 的設定
    python3 tools/personal_dict.py --base 別的.extended  # 換一個原本的詞庫
    python3 tools/personal_dict.py --check         # 只檢查是否已是最新，不寫檔
    python3 tools/personal_dict.py --base bopomo_onion.extended --out personal_onion.extended
                                                   # 另一個方案用另一份外殼

換方案時：--base 改成那個方案原本用的詞庫（看它 schema 的 translator/dictionary），
那個詞庫要是帶聲調的地球拼音編碼（洋蔥注音／雙拼、Rime 官方注音、地球拼音）。
"""
import argparse
import os
import re
import sys

BASE = "bo_mixin.extended"      # 目前方案原本用的詞庫
OUT = "personal.extended"       # 產生的詞庫名稱（custom.yaml 指到這裡）
PERSONAL = "personal_words"     # 自己的詞庫，排在最前面


def read_base(path):
    """讀原本詞庫的 YAML 檔頭，回傳 (檔頭各行, import_tables 清單)。"""
    with open(path, encoding="utf-8") as f:
        text = f.read()
    head = text.split("\n...", 1)[0]
    m = re.search(r"^import_tables:\n((?:[ \t]+.*\n?|#.*\n?)+)", head, re.M)
    if not m:
        sys.exit(f"{path}: 找不到 import_tables")
    tables = []
    for line in m.group(1).splitlines():
        s = line.split("#", 1)[0].strip()
        if s.startswith("- "):
            tables.append(s[2:].strip())
    return head, tables


def render(out_name, base_name, head, tables):
    # 原本詞庫的其他頂層設定（sort、vocabulary 等）照抄，詞頻與排序才會一樣；
    # name、version、import_tables 由這裡重寫。
    keys = {}
    for m in re.finditer(r"^([A-Za-z_]+):[ \t]*(\S.*)$", head, re.M):
        k = m.group(1)
        if k not in ("name", "version", "import_tables"):
            keys[k] = m.group(2).split(" #", 1)[0].strip()
    lines = [
        "# Rime dictionary",
        "# encoding: utf-8",
        "#",
        f"# 由 tools/personal_dict.py 從 {base_name}.dict.yaml 產生，不要手改。",
        f"# 原本詞庫的匯入清單照抄，最前面加上 {PERSONAL}。",
        "# 原本詞庫更新後重跑：python3 tools/personal_dict.py",
        "---",
        f"name: {out_name}",
        f'version: "{base_name}"',
    ]
    for k, v in keys.items():
        lines.append(f"{k}: {v}")
    lines.append("import_tables:")
    lines.append(f"  - {PERSONAL}")
    lines += [f"  - {t}" for t in tables if t != PERSONAL]
    lines.append("...")
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default=BASE)
    ap.add_argument("--out", default=OUT, help="同時要疊兩個以上的原本詞庫時，每個給不同名稱")
    ap.add_argument("--dir", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    base_path = os.path.join(a.dir, a.base + ".dict.yaml")
    out_path = os.path.join(a.dir, a.out + ".dict.yaml")
    if not os.path.exists(os.path.join(a.dir, PERSONAL + ".dict.yaml")):
        sys.exit(f"缺少 {PERSONAL}.dict.yaml")
    head, tables = read_base(base_path)
    new = render(a.out, a.base, head, tables)
    old = open(out_path, encoding="utf-8").read() if os.path.exists(out_path) else None
    if a.check:
        if old != new:
            sys.exit(f"{a.out}.dict.yaml 不是最新，請重跑 tools/personal_dict.py")
        print(f"{a.out}.dict.yaml 是最新的（{len(tables)} 個表＋{PERSONAL}）")
        return
    if old == new:
        print(f"{a.out}.dict.yaml 沒有變化")
        return
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(new)
    print(f"已寫入 {a.out}.dict.yaml（{len(tables)} 個表＋{PERSONAL}），記得重新部署")


if __name__ == "__main__":
    main()

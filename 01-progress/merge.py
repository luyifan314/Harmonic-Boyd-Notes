"""Assemble the four compiled PDFs with unique internal link targets."""
from pathlib import Path
from collections import Counter
import pymupdf as pdf

root = Path(__file__).resolve().parent
out = pdf.open()
toc = []
links = []
parts = [
    ("cover", 1, "导读", []),
    ("HarmonicBounds", 12, "一　平方间距与一致计数界", [
        "连续逆幂和的平方间距", "差函数与前缀恢复", "退化阶数与端点对",
        "随机切口与单边信息量", "跨尺度平方和与切口选择", "局部平方和与指数尾界",
        "临界范围的定量上界", "固定素数的常数与大损失尺度",
        "用短块上界替换大损失", "超过对数范围后的一致幂指数", "核查要点与可复现实验"]),
    ("entropy_local", 9, "二　分支限制与固定素数的计数常数", None),
    ("density", 6, "三　调和数图像的 p 进稠密性与端点分支", [
        "端点分支的矩与局部行为", "有限次平移与反射", "可变中心与定理 A 的证明",
        "固定升高分支下的定量结论", "逐层下界的证明"]),
]
for name, count, title, sections in parts:
    start = len(out)
    with pdf.open(root / (name + ".pdf")) as source:
        if len(source) != count:
            raise ValueError("Check pagination in cover.tex after recompiling " + name)
        toc.append([1, title, start + 1])
        if sections is None:
            toc.extend([level + 1, heading, start + page]
                       for level, heading, page in source.get_toc())
        else:
            toc.extend([2, heading, start + j] for j, heading in enumerate(sections, 2))
        out.insert_pdf(source, links=False)
        # Resolve named destinations inside each source before merging.
        for p in source:
            for item in p.get_links():
                if item["kind"] == pdf.LINK_URI:
                    link = dict(kind=pdf.LINK_URI, uri=item["uri"])
                else:
                    assert 0 <= item["page"] < count
                    link = dict(kind=pdf.LINK_GOTO, page=start + item["page"],
                                to=item["to"], zoom=0)
                link["from"] = item["from"]
                links.append((start + p.number, link))

for page, link in links:
    out[page].insert_link(link)
out.set_toc(toc, collapse=1)
out.set_metadata({"title": "调和数分子的素数整除问题", "subject": "一致计数界、固定素数的渐近常数与端点分支"})
dest = root / "HarmonicProgress.pdf"
out.save(dest, garbage=4, deflate=True)
out.close()

def key(i, link):
    return i, link["kind"], link.get("page", -1), link.get("uri", "")

with pdf.open(dest) as doc:
    assert doc.get_toc() == toc and len(doc) == 28
    assert all(len(p.get_text()) > 350 for p in doc)
    assert Counter(key(p.number, l) for p in doc for l in p.get_links()) == Counter(
        key(i, l) for i, l in links)
    print(f"{len(doc)} pages, {len(toc)} bookmarks, {len(links)} checked links.")

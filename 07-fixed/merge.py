"""Merge the research notes with section bookmarks. Requires PyMuPDF."""
import fitz
dst = fitz.open()
toc = []
notes = [
    ('Product', '主文　固定素数下的分支集中与短块熵'),
    ('S1', '多分支　未知共同后段与线性名单'),
    ('S5', '后段区分　递归复制和非线性编码'),
    ('Binary', '三位同余　排除一种跨区间线性混合'),
    ('S2', '调和状态　线性递推与临界轨道'),
    ('S7', '调和状态　三次回访消元'),
    ('Check', '计算附录　固定素数的解树复核'),
]
for name, title in notes:
    with fitz.open(name + '.pdf') as doc:
        start = len(dst)
        toc.append([1, title, start + 1])
        toc.extend([[level + 1, text, page + start] for level, text, page in doc.get_toc()])
        dst.insert_pdf(doc, links=False)
        for page in doc:
            new = dst[start + page.number]
            for link in page.get_links():
                if link['kind'] == fitz.LINK_URI:
                    new.insert_link(dict(kind=fitz.LINK_URI, uri=link['uri'], **{'from':link['from']}))
                else:
                    num = link['page']
                    pos = link['to']
                    if link['kind'] == fitz.LINK_NAMED:
                        pos = fitz.Point(pos.x, doc[num].rect.height - pos.y)
                    new.insert_link(dict(kind=fitz.LINK_GOTO,page=start+num,to=pos, **{'from':link['from']}))
dst.set_toc(toc)
dst.set_metadata({'title':'固定素数的 Boyd 问题与分支集中 · 第七稿', 'subject':'固定奇素数的调和数分子整除问题'})
dst.save('Boyd-Round7.pdf', garbage=4, deflate=True)

with fitz.open('Boyd-Round7.pdf') as doc:
    print('pages',len(doc))
    for level,title,page in doc.get_toc():
        if level==1: print(page,title)
        assert 1<=page<=len(doc)
    for page in doc:
        assert '??' not in page.get_text()
        for ref in page.get_links():
            if ref['kind']==fitz.LINK_GOTO:
                assert 0<=ref['page']<len(doc)

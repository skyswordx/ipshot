"""合并 tex/gloss-*.tex 里的术语行，按拼音排序分组，写出 tex/ch98-glossary.tex。
用法：python tools/make_glossary.py tex   （需要 pypinyin）"""
import glob, os, re, sys
from pypinyin import lazy_pinyin
src = sys.argv[1]
rows = {}
for f in sorted(glob.glob(os.path.join(src, 'gloss-*.tex'))):
    for l in open(f, encoding='utf-8'):
        l = l.strip()
        if not l or l.startswith('%') or not l.endswith('\\\\'):
            continue
        term = l.split('&')[0].strip()
        rows.setdefault(term, l)          # 同名术语保留先出现的一行
def key(term):
    plain = re.sub(r'\$[^$]*\$|\\[a-zA-Z]+|[{}()（）]', '', term).strip()
    return ''.join(lazy_pinyin(plain)).lower()
groups = {}
for t, l in rows.items():
    k = key(t)
    m = re.search('[a-z]', k) or re.search('[a-zA-Z]', t)
    g = m.group(0).upper() if m else 'Z'
    groups.setdefault(g, []).append((k, l))
letters = sorted(groups)
head = r'''\chapter*{术语表}\addcontentsline{toc}{chapter}{术语表}\phantomsection\label{ch:glossary}\phantomsection\label{tab:glossary}\markboth{术语表}{术语表}
\noindent 按第一个字的拼音查，英文缩写按字母查；符号写在术语名后面。页码列先列第零章的入门页（有的话），再列后面各章的详解页。由 \texttt{tools/make\_glossary.py} 从 \texttt{gloss-*.tex} 生成。

{\footnotesize\setlength{\tabcolsep}{2.5pt}\renewcommand{\arraystretch}{1.16}
\begin{longtable}{@{}P{3.8cm}P{11.6cm}>{\raggedleft\arraybackslash}p{1.0cm}@{}}
\toprule
术语 & 释义 & 页码\\ \midrule
\endfirsthead
\toprule
术语 & 释义 & 页码\\ \midrule
\endhead
\bottomrule
\endfoot
'''
body = ''
def row(l):
    # 源文件四列：术语 & 释义 & 入门页 & 详解页；输出三列，两个页码并成一列（只印数字）
    c = [x.strip() for x in l[:-2].split('&')]
    t, d, a, b = c[0], '&'.join(c[1:-2]).strip(), c[-2], c[-1]
    labs = [re.sub(r'\\pageref\{([^{}]*)\}', r'\1', x) for x in (a, b) if x]
    pg = r'\pgs{%s}' % ','.join(labs)
    return '%s & %s & %s\\\\' % (t, d, pg)
for g in letters:
    body += r'\multicolumn{3}{@{}l}{\rule{0pt}{13pt}\normalsize\sffamily\bfseries %s}\\*' % g + '\n'
    body += '\n'.join(row(l) for _, l in sorted(groups[g])) + '\n'
open(os.path.join(src, 'ch98-glossary.tex'), 'w', encoding='utf-8').write(head + body + '\\end{longtable}}\n')
print(len(rows), 'terms,', len(letters), 'groups')

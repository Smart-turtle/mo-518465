from pathlib import Path
import re
for lang in ('en','zh'):
    pre=(r'\documentclass[UTF8,fontset=fandol,a4paper,10pt]{ctexart}' if lang=='zh' else r'\documentclass[a4paper,10pt]{article}')+r'''
\usepackage[margin=20mm]{geometry}
\usepackage{amsmath,amssymb}
\usepackage[colorlinks=true,urlcolor=blue]{hyperref}
\setlength{\parindent}{0pt}
\setlength{\parskip}{5pt}
\setlength{\emergencystretch}{3em}
\begin{document}
'''
    raw=Path('density-'+lang+'.md').read_text(encoding='utf-8-sig')
    raw=re.sub(r'^# (.+)$',r'\\begin{center}\\Large\\bfseries \1\\end{center}',raw,flags=re.M)
    raw=re.sub(r'^## (.+)$',r'\\section*{\1}',raw,flags=re.M)
    raw=re.sub(r'\[([^\]]+)\]\((https[^)]+)\)',r'\\href{\2}{\1}',raw)
    raw=re.sub(r'\*\*(.+?)\*\*',r'\\textbf{\1}',raw)
    raw=re.sub(r'(    from math import isqrt.*?!= s)',r'\\begin{verbatim}\n\1\n\\end{verbatim}',raw,flags=re.S)
    raw=raw.replace('·',' / ').replace('%',r'\%')
    raw=re.sub(r'\$\$([^$]+?)\\tag\{(\d+)\}\s*\$\$',r'\\begin{equation*}\1\\tag{\2}\\end{equation*}',raw)
    Path('density-'+lang+'.tex').write_text(pre+raw+r'\end{document}',encoding='utf8')



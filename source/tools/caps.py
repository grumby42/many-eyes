import sys,re,glob,html,os
T='/tmp/claude-0/-home-claude/fa284f55-6839-573e-8ba4-d29a7355a349/scratchpad/v16tools/repos/'
for r in sys.argv[1:]:
    files=[f for f in glob.glob(T+r+'/**/*.htm*',recursive=True)]
    print('#####',r,[os.path.relpath(f,T+r) for f in files])
    for f in files:
        s=open(f,encoding='utf-8',errors='replace').read()
        for m in re.finditer(r'''<img[^>]*src=["']([^"']+)["'][^>]*>''',s,re.I):
            alt=re.search(r'alt="([^"]*)"',m.group(0)); after=s[m.end():m.end()+500]
            after=re.sub(r'<[^>]+>',' ',after); after=html.unescape(re.sub(r'\s+',' ',after)).strip()[:160]
            print(' ',m.group(1),'|',(alt.group(1) if alt else '')[:100],'|',after)

import sys,re,html,glob
T='/tmp/claude-0/-home-claude/fa284f55-6839-573e-8ba4-d29a7355a349/scratchpad/v17tools/repos/'
repo,img=sys.argv[1],sys.argv[2]
f=glob.glob(T+repo+'/*-h/*.htm*')[0]; s=open(f,encoding='utf-8',errors='replace').read()
i=s.find(img); t=s[max(0,i-300):i+900]; t=re.sub(r'<[^>]+>',' ',t); print(html.unescape(re.sub(r'\s+',' ',t)))

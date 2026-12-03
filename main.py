import json,re,glob
W=lambda s:re.findall(r'[^\W_]+',s.lower())
N=lambda s:[w for w in re.findall(r'[^\W_]+',s)if w[0].isupper()and'I'!=w]
for f in glob.glob('/input/*.in'):
 d=json.loads(open(f,'rb').read());n=d['name'];m=d['message'];c=''
 q={w for w in W(m)if w[2:]}
 R=[]
 for h in d['history']:
  if'u'>h:c=h
  elif q&{*W(h[6:])}:R+=N(h[6:])
 w=dict(happy='yay',sad='hug',tired='nap',anxious='calm',angry='vent',excited='hype',lonely='friend',bored='game')[d['mood']]
 r=' '.join([n,w]+R)
 if W(r)==W(c[11:]):r+=' '+w
 open('/output'+f[6:-2]+'out','w').write(json.dumps({'reply':r,'remember':N(m)}))

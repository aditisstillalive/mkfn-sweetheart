import json,re,glob
L=lambda s:[w for w in re.findall(r'\w+',s.lower())if w[2:]]
N=lambda s:[w for w in re.findall(r'\w+',s)if w[0].isupper()]
f,=glob.glob('/input/*')
n,o,H,m=json.load(open(f)).values()
c=''
R=[n,'yay safe quest alone heart hype vent rest'.split()['hxboscat'.find(o[-5::9])]]
for h in H:
 if'u'>h:c=h
 elif{*L(m)}&{*L(h)[1:]}:R+=N(h)
r=' '.join(R)
if L(r)==L(c)[1:]:r+=' '+o
json.dump({'reply':r,'remember':N(m)},open('/output'+f[6:-2]+'out','w'))
import json,re,glob,textwrap
L=lambda s:[w for w in re.findall(r'\w+',s.lower())if w[2:]]
N=lambda s:[w for w in re.findall(r'\w+',s)if w[0].isupper()and'I'!=w]
f,=glob.glob('/input/*')
n,o,H,m=json.load(open(f)).values()
R=[c:=n,'yay safe quest friend heart hype vent rest'.split()['hxboscat'.find(o[-5::9])]]
for h in H:
 if'u'>h:c=h
 elif{*L(m)}&{*L(h)[1:]}:R+=N(h)
R=[*dict.fromkeys(R)]
while len(' '.join(R))>400-~len(o)*-(L(' '.join(R))==L(c)[1:])and R[2:]:R.pop()
R+=[o]*(L(' '.join(R))==L(c)[1:])
json.dump(dict(reply=' '.join(R),remember=textwrap.wrap(' '.join(dict.fromkeys(N(m))),100)[:10]),open('/output'+f[6:-2]+'out','w'))
import re
base="C:/Users/LENOVO/Obside/chos-dang-chos-nyid-rnam-byed-rails/"
r=open(base+"1-SOURCES/Text/ཆོས་དང་ཆོས་ཉིད་རྣམ་པར་འབྱེད་པའི་ཚིག་ལེའུར་བྱས་པ།.md",encoding="utf-8").read().split("\n")
buf=[];n=0
for l in r:
    l=l.strip()
    if not l or l.startswith("#"): buf=[];continue
    m=re.search(r"\s*\^1-(\d+)$",l)
    if m: l=l[:m.start()]
    elif re.search(r"\^\S+$",l): buf=[];continue
    buf.append(l)
    if m:
        print(m.group(1)+": "+" / ".join(f"{i}){x.rstrip('། ')}" for i,x in enumerate(buf,1)));n+=len(buf);buf=[]
print(n)

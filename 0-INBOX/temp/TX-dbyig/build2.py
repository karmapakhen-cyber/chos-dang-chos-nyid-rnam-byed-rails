import json,re,collections
V='C:/Users/LENOVO/Obside/chos-dang-chos-nyid-rnam-byed-rails/'
D=V+'0-INBOX/temp/TX-dbyig/'
rd=lambda p:open(V+p,encoding='utf-8').read().split('\n')
C=rd('1-SOURCES/Commentaries/ཆོས་དང་ཆོས་ཉིད་རྣམ་པར་འབྱེད་པའི་འགྲེལ་པ།.md')
R=rd('1-SOURCES/Text/ཆོས་དང་ཆོས་ཉིད་རྣམ་པར་འབྱེད་པའི་ཚིག་ལེའུར་བྱས་པ།.md')
T=rd('0-INBOX/raw-data/ཆོས་དང་ཆོས་ཉིད་རྣམ་པར་འབྱེད་པའི་འགྲེལ་པ།/འགྲེལ་པ། TOC Tree.md')
tocs={m.group(1) for l in T for m in [re.match(r'\s*\* (\d+(?:\.\d+)*)\.? ',l)] if m}
base=json.load(open(D+'units.json',encoding='utf-8'))
N=None
def u(first,last,line,phrase,toc,gloss,note=''):
    return {"first":first,"last":last,"line":line,"phrase":phrase,"toc":toc,"gloss":gloss,"note":note}

# old unit (by first line) -> replacement units
S={}
S['5.1']=[
 u('5.1','5.1',31,N,'1.1','མེད་པ་སྣང་བའི་ཕྱིར་ཡང་དག་པ་མ་ཡིན་པའོ','The passage also opens with the end of 4.4.'),
 u('5.2','5.3',31,'ཀུན་ཏུའི་སྒྲ་དང་','1.1','རྟོག་པ་ཙམ་ཡིན་པའི་ཕྱིར་ཀུན་ཏུ་རྟོག་པའོ')]
S['9.4']=[
 u('9.4','10.1',43,N,'2','འཆད་པར་འགྱུར་བ་རྣམ་པ་དྲུག་གིས་སོ'),
 u('10.2','11.2',43,'འདི་ལྟ་སྟེ། མཚན་ཉིད་དང་། གྲུབ་པ་དང་། གཅིག་ཉིད་མ་ཡིན་ཞིང་སོ་སོ་བ་ཉིད་མ་ཡིན་པ་དང་།','2','གཟུང་བ་དང་འཛིན་པར་སྣང་བ་མེད་པ་ལ་འཇུག་པས་སོ','Kept long: one enumeration sentence listing the six items, with no gloss between them.')]
S['21.2']=[
 u('21.2','21.4',57,'དེ་ལས་ཀྱང་གཟུང་བ་དང་','2.6','འཇུག་པའི་རིམ་གྱིས་གྲུབ་པར་རིག་པར་བྱའོ','The end of 21.4 (thog med pa\'i) opens the next unit\'s sentence.'),
 u('22.1','22.1',57,'དེ་ཅིའི་ཕྱིར་ཞེ་ན། ཐོག་མ་མེད་པའི་','2.6','ཀུན་ནས་ལྡང་བ་གྲུབ་པའི་ཕྱིར','Explanation continues into line 59.')]
S['22.4']=[
 u('22.4','23.1',61,N,'3','འཆད་པར་འགྱུར་བ་དྲུག་གིས་སོ'),
 u('23.2','24.1',61,'འདི་ལྟ་སྟེ། མཚན་ཉིད་དང་། གནས་དང་།','3','དེའི་བདག་ཉིད་དུ་ཉེ་བར་སོན་པ་ལ་འཇུག་པས་སོ')]
S['29.3']=[
 u('29.3','29.4',69,N,'4','འཆད་པར་འགྱུར་བ་རྣམ་པ་བཅུས་སོ'),
 u('30.1','30.4',69,'འདི་ལྟ་སྟེ། རང་བཞིན་དང་།','4','ཕན་ཡོན་ལ་འཇུག་པས་སོ')]
S['34.2']=[
 u('34.2','35.1',71,'དེ་ལ་གང་ཟག་ལ་འཇུག་པ་ནི','4.3','དང་པོ་གཉིས་ནི་སངས་རྒྱས'),
 u('35.2','35.3',71,'ཕྱི་མ་ནི་ཉན་ཐོས་','4.3','རང་སངས་རྒྱས་རྣམས་ཀྱི་ཡང་ཡིན')]
S['39.1']=[
 u('39.1','39.2',79,N,'4.6.1','འཇུག་པ་རྣམ་པ་དྲུག་གིས་སོ'),
 u('39.3','40.2',79,'འཇུག་པ་རྣམ་པ་དྲུག་ཀྱང་།','4.6.1','ཡོངས་སུ་ཤེས་པ་ལས་སོ','The commentary list has seven items (adds rjes su bsngags pa).')]
S['40.3']=[
 u('40.3','40.4',79,'དེ་ལ་དམིགས་པ་ལ་འཇུག་པ་ནི','4.6.1.1','དེ་མ་ཐག་ཏུ་འཆད་པར་འགྱུར་བས་སོ'),
 u('41.1','41.3',79,'འདི་ལྟ་སྟེ། ཐེག་པ་ཆེན་པོ་སྟོན་པ་དང་།','4.6.1.1','ཚོགས་ཡོངས་སུ་རྫོགས་པས་སོ','Explanation continues into line 81.')]
S['44.1']=[
 u('44.1','44.2',83,'དེ་  ལ་ཡང་དག་པའི་སྦྱོར་བ་ལ་འཇུག་པ་ནི','4.6.1.3','རྣམ་པ་གཉིས་ཏེ','The commentary reads two kinds (gnyis) but then gives four. Phrase keeps the double space in the source.'),
 u('44.3','44.3',83,'དམིགས་པའི་སྦྱོར་བས་ནི་རྣམ་པར','4.6.1.3.1','རྣམ་པར་རིག་པ་ཙམ་དམིགས་པའི་སྦྱོར་བ་ལས་སོ'),
 u('44.4','44.4',83,'མི་དམིགས་པའི་སྦྱོར་བས་ནི་དོན་མི','4.6.1.3.2','དོན་མི་དམིགས་པ་ལས་སོ'),
 u('45.1','45.1',83,'དམིགས་པ་མི་དམིགས་པའི་སྦྱོར་བས་ནི','4.6.1.3.3','རྣམ་པར་རིག་པ་ཙམ་མི་དམིགས་པ་ལས་ཏེ'),
 u('45.2','45.2',83,'དམིགས་པ་མི་དམིགས་པའི་སྦྱོར་བ་ནི་གཉིས་པ','4.6.1.3.4','གཉིས་མེད་པ་དམིགས་པ་ལས་སོ')]
S['45.3']=[
 u('45.3','45.4',85,N,'4.6.1.4','རྣམ་པ་གསུམ་གྱིས་ཏེ'),
 u('46.1','46.3',85,'ཆོས་ཉིད་གནས་པ་ལས་ནི','4.6.1.4.1','བརྗོད་དུ་མེད་པའི་མཚན་ཉིད་ལ་གནས་པའི་ཕྱིར')]
S['50.2']=[
 u('50.2','50.2',89,N,'4.6.1.6','ཕན་ཡོན་ལ་འཇུག་པ་ནི་རྣམ་པ་བཞི་སྟེ'),
 u('50.3','50.3',89,'ཆོས་ཀྱི་སྐུ་རྫོགས་པར་ཐོབ་པས་ནི','4.6.1.6.1','གནས་ཡོངས་སུ་གྱུར་པས་སོ'),
 u('50.4','50.4',89,'བདེ་བར་གནས་པ་མཆོག་ཐོབ་པས་ནི','4.6.1.6.2','ཟག་པ་དང་བཅས་པའི་བདེ་བ་སྤངས་པ'),
 u('51.1','51.1',89,'སྟོན་པ་ལ་དབང་འབྱོར་པས་ནི','4.6.1.6.3','ཤེས་བྱ་ཇི་ལྟ་བ་དང་','Matched by order: the commentary says ston pa where the root says gzigs pa.'),
 u('51.2','51.2',89,'འདོམས་པ་ལ་དབང་འབྱོར་བ་ཉིད་ཐོབ་པས་ནི','4.6.1.6.4','ཇི་ལྟར་འོས་པར་བསྟན་པའི་སྒོ','Matched by order: the commentary says \'doms pa where the root says ston.')]
S['66.1']=[
 u('66.1','66.1',107,N,'4.7','གཟུང་བ་དང་འཛིན་པ་མི་དམིགས་པ་ལས་སོ','The last words of 66.1 (gnyis po) are quoted with 66.2.'),
 u('66.2','66.2',107,'གཉིས་པོ་ཁྱད་པར་མེད་པ་དམིགས་པ་ལ་འཇུག་གོ','4.7','གཉིས་སུ་མེད་པ་ཉིད་ཀྱིས')]
S['67.1']=[
 u('67.1','67.1',109,N,'4.7','དམིགས་པ་མེད་པ་ཞེས་བྱ་བ་ནི'),
 u('67.2','67.3',109,'དེ་ནི་མཚན་མ་ཐམས་ཅད་','4.7','རབ་ཏུ་ཕྱེ་བ་ཡིན་པའི་ཕྱིར')]
S['67.4']=[
 u('67.4','68.1',111,N,'4.8','སྦྱོར་བ་ལ་འཇུག་པ་དེ་ཡང་རྣམ་པ་བཞི་སྟེ'),
 u('68.2','68.3',111,'མོས་པའི་སྦྱོར་བས་ནི་མོས་པས','4.8.1','མོས་པས་སྤྱོད་པའི་ས་ལ་སྟེ'),
 u('68.4','68.4',111,'དེ་ནི་སྔར་བསྟན་པའི་ངེས་པར','4.8.1','ངེས་པར་རྟོགས་པའི་གནས་སྐབས')]
S['69.1']=[
 u('69.1','69.2',111,'རབ་ཏུ་རྟོགས་པའི་སྦྱོར་བས་ནི','4.8.2','མཐོང་བའི་ལམ་གྱིས་ཆོས་ཀྱི་དབྱིངས'),
 u('69.3','69.3',111,'དེ་ཡང་སྔར་བསྟན་པའི་རེག་པའི','4.8.2','རེག་པའི་གནས་སྐབས')]
S['69.4']=[
 u('69.4','70.1',111,'སྒོམ་པའི་སྦྱོར་བས་ནི་ཡོངས་སུ','4.8.3','མཚན་མ་ཀུན་ཏུ་སྤྱོད་པའི་ཕྱིར'),
 u('70.2','70.2',111,'ཡོངས་སུ་དག་པའི་ས་གསུམ་དུ','4.8.3','བརྒྱད་པ་ལ་སོགས་པར་རོ'),
 u('70.3','70.3',113,N,'4.8.3','རྗེས་སུ་དྲན་པའི་གནས་སྐབས་ཉིད་དེ')]
S['70.4']=[
 u('70.4','71.2',113,'མཐར་ཐུག་པའི་སྦྱོར་བས་ནི་སངས་རྒྱས་ཀྱི','4.8.4','སངས་རྒྱས་ཀྱི་མཛད་པ་རྒྱུན་མི་འཆད་པའི་ཕྱིར'),
 u('71.3','71.4',113,'དེ་ཡང་སྔར་བསྟན་པའི་དེའི་བདག་ཉིད','4.8.4','ཉེ་བར་སོན་པའི་གནས་སྐབས་ཉིད་དོ')]
S['72.1']=[
 u('72.1','72.3',115,N,'4.9','ཉེས་དམིགས་བཞི་སྟེ','The end of 72.3 (nyon mongs pa) opens the next unit\'s sentence.'),
 u('72.4','72.4',115,'འདི་ལྟ་སྟེ། ཉོན་མོངས་པ་','4.9.1','མི་འཇུག་པའི་རྟེན་མེད་པའི་ཉེས་དམིགས')]

# reasons / notes for units kept whole
NOTE={
'1.1':'Kept as four lines: line 13 quotes all four in full before any explanation. Lines 18-21 then re-quote 1.1-1.2 and gloss 1.1-1.2, then 1.3.',
'14.1':'Kept long: all six lines are quoted as one sentence ending thun mong ba\'o, then explained as a whole.',
'15.3':'Kept long: eight items quoted in full as one sentence, then explained; only gnas, rnam rig and las get their own gloss, the rest is left as in the root.',
'16.4':'Kept long: one quotation closed by zhes bya ba ni, then explained as a whole.',
'18.1':'Kept long: one sentence (subject 18.1-18.3, predicate 18.4-19.2); the reason clause that follows is the next unit.',
'27.1':'Quoted in full (the commentary puts the content of 27.4 first), then explained; 27.4 is re-quoted further on in line 65.',
'31.1':'Kept long: one definition sentence quoted in full, then explained as a whole.',
'32.2':'Kept long: the three bases are quoted in full as one sentence closed by zhes bya ba la, then explained together.',
'37.3':'Kept long: quoted in full (closed by zhes bya ba la), then explained item by item through line 77.',
'41.4':'Kept long: heading and four items form one unbroken sentence; the item glosses follow it.',
'47.4':'Kept long: the six epithets are quoted in full, then glossed one by one in line 87.',
'51.3':'Kept long: heading and four items form one enumeration sentence; each item is explained under its own later unit.',
'53.1':'Kept long: quoted in full (closed by zhes bya ba la), then explained, including the five wrong apprehensions.',
'54.4':'Kept long: the five are quoted in full as one sentence, then refuted one by one through line 95.',
'56.1':'Kept long: the five distinctions are quoted in full as one sentence, then explained through line 99.',
'57.3':'Kept long: the five activities are quoted in full as one quotation (closed by zhes bya ba la), then explained one by one in the rest of line 101.',
'60.4':'Kept long: heading and 61.1-61.4 are paraphrased as one sentence.',
'62.1':'The passage beneath glosses 62.2-62.3 only; 62.1 (de bzhin nyid mi shes pa) is glossed later in line 103, after 63.1, because the commentary orders the words differently.',
}
units=[]
for e in base:
    if e['first'] in S: units+=S[e['first']]
    else:
        e=dict(e)
        if e['first'] in NOTE: e['note']=NOTE[e['first']]
        units.append(e)

errs=[]
starts=[0]
for l in C: starts.append(starts[-1]+len(l)+1)
full='\n'.join(C)
P=[]
for e in units:
    l=C[e['line']-1]; p=e['phrase']
    if not l.strip(): errs.append((e['first'],'empty line'))
    if p is None: P.append(starts[e['line']-1]); continue
    n=len(re.findall('(?='+re.escape(p)+')',l))
    if n!=1 or l.find(p)<=0: errs.append((e['first'],'phrase',n,l.find(p),p))
    P.append(starts[e['line']-1]+l.find(p))
for i,e in enumerate(units):
    if i and P[i]<=P[i-1]: errs.append((e['first'],'order'))
    nxt=P[i+1] if i+1<len(P) else len(full)
    if e['gloss'] not in full[P[i]:nxt]: errs.append((e['first'],'gloss',e['gloss']))
    if e['toc'] not in tocs: errs.append((e['first'],'toc',e['toc']))
verse={}; buf=0
for l in R:
    s=l.strip()
    if not s or s.startswith('#'): continue
    buf+=1
    m=re.search(r'\^(\d+-\d+)$',s)
    if m: verse[m.group(1)]=buf; buf=0
lines=[f'{i}.{j}' for i in range(1,76) for j in range(1,verse[f'1-{i}']+1)]
cov=[]; sizes=[]
for e in units:
    s=lines[lines.index(e['first']):lines.index(e['last'])+1]; cov+=s; sizes.append(len(s))
if cov!=lines: errs.append(('coverage',len(cov),len(lines),[x for x in lines if cov.count(x)!=1]))
json.dump(units,open(D+'units2.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('units',len(units),'lines',len(cov),'dist',sorted(collections.Counter(sizes).items()))
for e,n in zip(units,sizes):
    if n>=5: print(e['first'],e['last'],n,e['line'],'' if e['note'].startswith('Kept long') else 'NO REASON')
for e in errs: print(e)
print('errors',len(errs))

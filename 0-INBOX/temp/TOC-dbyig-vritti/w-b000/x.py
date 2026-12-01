import glob,io
f=glob.glob('1-SOURCES/Commentaries/ཆོས་དང་ཆོས་ཉིད་རྣམ་པར་འབྱེད་པའི་འགྲེལ་པ།.md')[0]
L=io.open(f,encoding='utf-8').read().split('\n')
def cut(n,a,b):
    s=L[n-1]; i=s.index(a); j=s.index(b,i)+len(b); return s[i:j].strip()
blocks=[
 cut(23,'ཕུང་པོ་དང་། ཁམས་དང་སྐྱེ་མཆེད','ཆོས་དང་ཆོས་ཉིད་དོ། །'),
 cut(43,'རྣམ་པ་དྲུག་གིས་ཆོས་ལ','འཇུག་པས་སོ། །')+'\n'+cut(43,'གསུམ་པོ་འདི་ནི','སོ་སོ་བ་ཉིད་མ་ཡིན་པའོ། །'),
 cut(61,'རྣམ་པ་དྲུག་གིས་ཆོས་ཉིད','འཇུག་པས་སོ། །'),
 cut(69,'རྣམ་པ་བཅུས་གནས','འཇུག་པས་སོ། །'),
]
out=''.join('Enumeration Block %d:\n%s\n'%(k+1,b) for k,b in enumerate(blocks))
io.open('0-INBOX/temp/TOC-dbyig-vritti/enumerations/chunk_000.md','w',encoding='utf-8',newline='\n').write(out)
print(out)

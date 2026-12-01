import json,re
V='C:/Users/LENOVO/Obside/chos-dang-chos-nyid-rnam-byed-rails/'
D=V+'0-INBOX/temp/TX-dbyig/'
rd=lambda p:open(V+p,encoding='utf-8').read().split('\n')
C=rd('1-SOURCES/Commentaries/ཆོས་དང་ཆོས་ཉིད་རྣམ་པར་འབྱེད་པའི་འགྲེལ་པ།.md')
R=rd('1-SOURCES/Text/ཆོས་དང་ཆོས་ཉིད་རྣམ་པར་འབྱེད་པའི་ཚིག་ལེའུར་བྱས་པ།.md')
T=rd('0-INBOX/raw-data/ཆོས་དང་ཆོས་ཉིད་རྣམ་པར་འབྱེད་པའི་འགྲེལ་པ།/འགྲེལ་པ། TOC Tree.md')
tocs={m.group(1) for l in T for m in [re.match(r'\s*\* (\d+(?:\.\d+)*)\.? ',l)] if m}

# units: first,last,line,phrase,toc,gloss,note
N=None
U=[
('1.1','1.4',13,N,'1','རིམ་པ་ཇི་ལྟ་བ་བཞིན་དུ་ཀུན་ནས་ཉོན་མོངས་པའི་མཚན་ཉིད','Quoted at line 13; lines 1.1-1.2 are re-quoted at line 18 and glossed in line 21.'),
('2.1','2.4',23,N,'1','འདི་ཐམས་ཅད་ནི་གཉིས་ཏེ',''),
('3.1','3.2',25,'དེ་ལྟར་ཁྱད་པར་མེད་པར་བརྗོད་ནས།','1','ཆོས་ཀྱིས་རབ་ཏུ་ཕྱེ་བ་ནི་འཁོར་བའོ',"The end of 3.2 (chos nyid kyis) opens the next passage."),
('3.3','3.4',27,N,'1','ཐེག་པ་གསུམ་གྱིས་མྱ་ངན་ལས་འདས་པའོ',''),
('4.1','4.4',29,N,'1.1','གཉིས་དང་ཇི་ལྟར་མངོན་པར་བརྗོད་པར་སྣང་བ་ནི','Second half of 4.4 (med snang phyir) is taken up in line 31; even split, kept here.'),
('5.1','5.3',31,N,'1.1','རྟོག་པ་ཙམ་ཡིན་པའི་ཕྱིར་ཀུན་ཏུ་རྟོག་པའོ','The passage also opens with the end of 4.4.'),
('5.4','6.3',33,N,'1.2','དེ་ནི་ཆོས་ཉིད་ཀྱི་མཚན་ཉིད་དོ','5.4 is reflected only in the opening phrase (chos nyid kyi mtshan nyid ni); gzhan yang is not echoed.'),
('6.4','7.1',35,N,'1.2','ཀུན་ནས་ཉོན་མོངས་པའི་རྒྱུ་ཡིན་ཏེ','TOC has no separate node for lines 35-39; 1.2 is the preceding node.'),
('7.2','7.2',35,'མེད་པ་སྣང་བ་ཡང་ཇི་ལྟ་བུ་ཞེ་ན།','1.2','སྒྱུ་མའི་གླང་པོ་ཆེ་ལ་སོགས་པ་སྣང་བ་བཞིན་ནོ',''),
('7.3','7.3',35,'གཞན་ཡང་ཡོད་པ་ཡང་མི་སྣང་བའི་ཕྱིར་རོ།','1.2','ཡོད་པ་ཡང་མི་སྣང་བའི་ཕྱིར་རོ',''),
('7.4','8.3',37,N,'1.2','འཁྲུལ་པ་དང་། མ་འཁྲུལ་པ་དང་',"Explanation runs through line 39."),
('8.4','9.3',41,N,'1.2','གཉིས་པོ་དག་ནི་གཅིག་ཉིད་མ་ཡིན','TOC 2.3 has a matching title, but this passage precedes node 2.'),
('9.4','11.2',43,N,'2','རྣམ་པ་དྲུག་གིས་ཆོས་ལ་འཇུག་པ',''),
('11.3','12.1',43,'དེ་ལ་མཚན་ཉིད་དང་། གྲུབ་པ་དང་།','2.1','མདོ་ཇི་ལྟ་བ་བཞིན','Line 45 restates the three items (TOC 2.1-2.3) under this unit.'),
('12.2','12.4',47,N,'2.4','གང་ཞིག་གང་དུ་འཁོད་པ',''),
('13.1','13.2',47,'དེ་ལ་འཇིག་རྟེན་གྱི་ཁམས་ནི','2.4','ཐུན་མོང་པ་ལྟ་བུའི་རྣམ་པར་རིག་པ',''),
('13.3','13.4',47,'དེ་ཡང་ཅིག་ཤོས་ནི','2.4','དེ་ཡང་ཐུན་མོང་དང་ཐུན་མོང་མ་ཡིན་པའོ',''),
('14.1','15.2',47,'དེ་ཡང་སྐྱེ་བ་དང་། ཐ་སྙད་དང་།','2.4','བདག་པོ་ཉིད་ཀྱིས་ཕན་ཚུན་རྒྱུ',''),
('15.3','16.3',49,N,'2.5','གནས་དང་། རྣམ་པར་རིག་པ་དང་། ལས་དང་','Explanation runs through line 51.'),
('16.4','17.4',53,N,'2.6','ཕྱི་རོལ་གྱི་གཟུང་བ་ཐུན་མོང་པར་སྣང་བ',''),
('18.1','19.2',55,N,'2.6','ཕན་ཚུན་ཡུལ་དུ་འགྱུར་བ་མ་ཡིན་པ་སྟེ',''),
('19.3','19.4',55,'དེ་ཅིའི་ཕྱིར་ཞེ་ན། མཉམ་པར་མ་བཞག་པ','2.6','རང་གི་རྣམ་པར་རྟོག་པ་སྣང་བའི་ཕྱིར',''),
('20.1','20.3',55,'ཅིག་ཤོས་མཉམ་པར་བཞག་པ་ལ་ཡང་','2.6','དེའི་གཟུགས་བརྙན་སྣང་བའི་ཕྱིར','Explanation continues into line 57.'),
('20.4','21.1',57,'གཟུང་བར་སྣང་བ་དེ་མེད་པར་གྲུབ་པ་ན','2.6','འཛིན་པར་སྣང་བ་མེད་པར་གྲུབ་སྟེ',''),
('21.2','22.1',57,'དེ་ལས་ཀྱང་གཟུང་བ་དང་','2.6','ཐོག་མ་མེད་པའི་ཀུན་ནས་ལྡང་བ་གྲུབ་པའི་ཕྱིར','Explanation continues into line 59.'),
('22.2','22.3',59,'འདི་ལས་ཀྱང་གཟུང་བ་དང་','2.6','གཉིས་ཡོངས་སུ་མ་གྲུབ་པར་རབ་ཏུ་གྲུབ་པའི་ཕྱིར',''),
('22.4','24.1',61,N,'3','རྣམ་པ་དྲུག་གིས་ཆོས་ཉིད་ལ་འཇུག་པ',''),
('24.2','24.2',61,'དེ་ལ་མཚན་ཉིད་ནི་གཟུང་བ','3.1','ཆོས་ཉིད་ཀྱི་མཚན་ཉིད་དོ་ཞེས་བྱ་བ་མདོ་ཇི་ལྟ་བ་བཞིན','Only restated, with the remark that it is as in the root; not further explained.'),
('24.3','24.4',61,'དེ་ལ་གནས་ནི་ཆོས་ཐམས་ཅད','3.2','གསུང་རབ་ཡན་ལག་བཅུ་གཉིས','Explanation continues into line 63.'),
('25.1','25.4',63,'དེ་ལ་ངེས་པར་རྟོག་པ་ནི།','3.3','སྦྱོར་བའི་ལམ་ཐམས་ཅད',''),
('26.1','26.4',63,'དེ་ལ་རེག་པ་ནི་ཡང་དག','3.4','ཡང་དག་པའི་ལྟ་བ་ཐོབ་པའི་ཕྱིར','Explanation continues into line 65.'),
('27.1','27.4',65,'རེག་པའི་དོན་དེ་དག་ཏུ','3.5','དེའི་དྲི་མ་དྲུངས་དབྱུང་བའི་དོན་དུ',''),
('28.1','28.4',67,N,'3.6','དེ་བཞིན་ཉིད་དྲི་མ་མེད་པར་གྱུར་པ་ན','The quotation also takes the first word (snang ba) of 29.1.'),
('29.1','29.2',67,'དེ་ཡང་གནས་ཡོངས་སུ་གྱུར་པ་ཡོངས་སུ་གྲུབ་པ','3.6','ཡོངས་སུ་གྲུབ་པ་ཡིན་ཏེ','Passage boundaries fall inside lines: snang ba (29.1) goes with 28; rnam pa bcus (end of 29.2) opens line 69.'),
('29.3','30.4',69,N,'4','རྣམ་པ་བཅུས་གནས་ཡོངས་སུ་གྱུར་པ་ལ་འཇུག་པ',''),
('31.1','32.1',69,'དེ་ལ་དང་པོར་རང་བཞིན་ལ་འཇུག་པ་ནི','4.1','གློ་བུར་གྱི་དྲི་མ་དང་',''),
('32.2','34.1',71,N,'4.2','ཐུན་མོང་པ་སྣོད་ཀྱི་རྣམ་པར་རིག་པའི',''),
('34.2','35.3',71,'དེ་ལ་གང་ཟག་ལ་འཇུག་པ་ནི','4.3','དང་པོ་གཉིས་ནི་སངས་རྒྱས',''),
('35.4','36.2',73,N,'4.4','ཞིང་ཡོངས་སུ་དག་པའི་ཁྱད་པར',''),
('36.3','37.2',73,'ཆོས་ཀྱི་སྐུ་དང་། ལོངས་སྤྱོད་རྫོགས་པ་དང་། སྤྲུལ་པའི་སྐུ་ཐོབ་པས','4.4','འདོམས་པ་དང་། དབང་འབྱོར་པ་ཉིད་ཐོབ་པའི་ཁྱད་པར',''),
('37.3','38.3',75,N,'4.5','སྔོན་གྱི་སྨོན་ལམ་གྱི་ཁྱད་པར','One quotation, then explained item by item (TOC 4.5.1-4.5.3) through line 77.'),
('38.4','38.4',77,'དེ་ལ་གནས་ཡོངས་སུ་གྱུར་པའི་རྟེན་ནི','4.6','རྣམ་པར་མི་རྟོག་པའི་ཡེ་ཤེས་ཡིན་ཏེ',''),
('39.1','40.2',79,N,'4.6.1','འཇུག་པ་རྣམ་པ་དྲུག་གིས་སོ','Commentary says six but lists seven items.'),
('40.3','41.3',79,'དེ་ལ་དམིགས་པ་ལ་འཇུག་པ་ནི','4.6.1.1','ཐེག་པ་ཆེན་པོ་སྟོན་པ་དང་། དེ་ལ་མོས་པ་དང་','Explanation continues into line 81.'),
('41.4','42.4',81,'དེ་ལ་མཚན་མ་སྤངས་པ་ལ་འཇུག་པ་ནི','4.6.1.2','མི་མཐུན་པའི་ཕྱོགས་དང་། གཉེན་པོ་དང་',''),
('43.1','43.4',81,'དེ་ལྟར་ཡིན་དང་འདིས་ནི','4.6.1.2','རགས་པ་དང་། འབྲིང་དང་། ཕྲ་མོ་དང་','Explanation continues into line 83.'),
('44.1','45.2',83,'དེ་  ལ་ཡང་དག་པའི་སྦྱོར་བ་ལ་འཇུག་པ་ནི','4.6.1.3','དམིགས་པའི་སྦྱོར་བས་ནི','Phrase keeps the double space found in the source.'),
('45.3','46.3',85,N,'4.6.1.4.1','ཆོས་ཉིད་གནས་པ་ལས་ནི',''),
('46.4','47.3',85,'མི་སྣང་བ་ལས་ནི་གཉིས་དང་།','4.6.1.4.2','སྣོད་ཀྱི་འཇིག་རྟེན་མི་སྣང་བའི་ཕྱིར',''),
('47.4','49.1',85,'དེ་ལྟར་གྱུར་ན་ཅི་ཞིག་བསྟན་པར་འགྱུར་ཞེ་ན།','4.6.1.4.2','བརྟག་ཏུ་མེད་པ། བསྟན་དུ་མེད་པ','Explanation continues into line 87.'),
('49.2','49.3',87,'སྣང་བ་ལས་ནི་ཆོས་ཐམས་ཅད','4.6.1.4.3','ནམ་མཁའི་དཀྱིལ་འཁོར་དང་མཉམ་',''),
('49.4','50.1',87,'འདུ་བྱེད་ཐམས་ཅད་སྒྱུ་མ','4.6.1.4.3','སྒྱུ་མ་ལ་སོགས་པ་ལྟ་བུར་སྣང་བའི་ཕྱིར',''),
('50.2','51.2',89,N,'4.6.1.6','ཆོས་ཀྱི་སྐུ་རྫོགས་པར་ཐོབ་པས',''),
('51.3','52.4',91,N,'4.6.1.7','གཉེན་པོ་ཡོངས་སུ་ཤེས་པ་དང་',''),
('53.1','54.3',91,'དེ་ལ་གཉེན་པོ་ཡོངས་སུ་ཤེས་པ་ནི།','4.6.1.7.1','མེད་པར་འཛིན་པ་རྣམ་པ་ལྔའི་གཉེན་པོ',''),
('54.4','55.4',93,N,'4.6.1.7.2','ཡིད་ལ་མི་བྱེད་པ་དང་','Explanation runs through line 95.'),
('56.1','57.2',97,N,'4.6.1.7.3','ཉི་ཚེ་བ་མ་ཡིན་པ་ཉིད་དང་','Explanation runs through line 99.'),
('57.3','60.3',101,N,'4.6.1.7.4','རྣམ་པར་རྟོག་པ་རིང་དུ་བྱེད་པ་དང་',''),
('60.4','61.4',103,N,'4.7','འཇུག་པར་འདོད་པའི་བྱང་ཆུབ་སེམས་དཔའ',''),
('62.1','62.3',103,'གོ་རིམས་ཀྱང་སྟོན་ཏེ།','4.7','ས་བོན་ཐམས་ཅད་པ་ཞེས་བྱ་བ་ནི','The commentary orders the words differently: 62.1 (de bzhin nyid mi shes pa) is glossed later in line 103, after the gloss of 63.1.'),
('62.4','62.4',103,'མེད་པ་གཉིས་སུ་སྣང་བའི་རྒྱུ་ཞེས','4.7','བག་ཆགས་ཀྱིས་ཡོངས་སུ་ཟིན་པའི་ཕྱིར',''),
('63.1','63.1',103,'དེ་ལ་བརྟེན་པའི་རྒྱུད་གཞན','4.7','འཇུག་པའི་རྣམ་པར་ཤེས་པར་རྟོགས་པའོ','The gloss of 62.1 follows inside this passage.'),
('63.2','63.3',103,'དེའི་ཕྱིར་ཞེས་བྱ་བ་ནི','4.7','རྒྱུ་དང་བཅས་པའི་འབྲས་བུ',''),
('63.4','63.4',103,'གཞན་ཡང་དེ་སྣང་བས་ནི','4.7','དེ་བཞིན་ཉིད་མི་སྣང་བའོ',''),
('64.1','64.1',103,'དེ་མི་སྣང་བས་ནི་ཆོས་ཉིད','4.7','དེ་མེད་པས་རབ་ཏུ་ཕྱེ་བ','The commentary reads chos nyid mi snang where the root reads chos nyid snang.'),
('64.2','64.4',105,N,'4.7','རྣམ་པར་མི་རྟོག་པའི་ཡེ་ཤེས་ལ་འཇུག་པ་ཡིན་ནོ',''),
('65.1','65.1',105,'དེ་ལྟར་དམིགས་པ་ལས་ནི་ཞེས','4.7','རྣམ་པར་རིག་པ་ཙམ་དུ་དམིགས་པ་ལ་འཇུག་གོ',''),
('65.2','65.2',105,'རྣམ་པར་རིག་པ་ཙམ་དུ་དམིགས་པ་ལས་ནི་དོན','4.7','དོན་ཐམས་ཅད་མི་དམིགས་པ་ལ་འཇུག་གོ',''),
('65.3','65.4',105,'དོན་ཐམས་ཅད་མི་དམིགས་པ་ལས་ནི་རྣམ','4.7','རྣམ་པར་རིག་པ་ཙམ་དུ་མི་དམིགས་པ་ལ་འཇུག་གོ',''),
('66.1','66.2',107,N,'4.7','གཉིས་པོ་ཁྱད་པར་མེད་པ་དམིགས་པ་ལ་འཇུག་གོ',''),
('66.3','66.3',107,'དེ་ལ་གཉིས་མི་དམིགས་པ་གང་ཡིན་པ','4.7','གཟུང་བ་དང་འཛིན་པ་མི་དམིགས་པའོ',''),
('66.4','66.4',107,'དེ་ནི་རྣམ་པར་མི་རྟོག་པའི་ཡེ་ཤེས་ཞེས','4.7','བརྗོད་པར་བྱ་བ་བསྟན་ཏེ','The word ye shes (start of 67.1) is quoted here.'),
('67.1','67.3',109,N,'4.7','མཚན་མ་ཐམས་ཅད་མི་དམིགས་པས',''),
('67.4','68.4',111,N,'4.8','མོས་པའི་སྦྱོར་བས་ནི','Includes the first item, TOC 4.8.1.'),
('69.1','69.3',111,'རབ་ཏུ་རྟོགས་པའི་སྦྱོར་བས་ནི','4.8.2','མཐོང་བའི་ལམ་གྱིས་ཆོས་ཀྱི་དབྱིངས',''),
('69.4','70.3',111,'སྒོམ་པའི་སྦྱོར་བས་ནི་ཡོངས་སུ','4.8.3','ཡོངས་སུ་དག་པའི་ས་གསུམ','Explanation continues into line 113.'),
('70.4','71.4',113,'མཐར་ཐུག་པའི་སྦྱོར་བས་ནི་སངས་རྒྱས་ཀྱི','4.8.4','སངས་རྒྱས་ཀྱི་མཛད་པ་རྒྱུན་མི་འཆད་པའི་ཕྱིར',''),
('72.1','72.4',115,N,'4.9','ཉོན་མོངས་པ་མི་འཇུག་པའི་རྟེན་མེད','Includes the first fault, TOC 4.9.1.'),
('73.1','73.1',115,'དེ་བཞིན་དུ་ཇི་ལྟར་ཟག་པ','4.9.2','ལམ་འཇུག་པའི་རྟེན་མེད་པའི་ཉེས་པར',''),
('73.2','73.3',117,N,'4.9.3','མྱ་ངན་ལས་འདས་པའི་གང་ཟག་ཏུ་གདགས་པའི་གཞི་མེད',''),
('73.4','74.1',117,'བྱང་ཆུབ་གསུམ་གྱི་ཁྱད་པར','4.9.4','ཉེས་པ་ནི་བཞི་པ་ཡིན་ནོ','The fourth fault is only named, not explained.'),
('74.2','74.3',117,'དེའི་ཕྱིར་གཞིའི་དངོས་པོ་མེད་པའི','4.10','དེ་ལས་བཟློག་པ་ཕན་ཡོན་རྣམ་པ་བཞི','The four benefits are only stated, not itemised.'),
('74.4','75.1',119,N,'4.10','མེད་པར་སྣང་བའི་དཔེ་ནི་སྒྱུ་མ','TOC has no node for the closing examples (lines 119-125); 4.10 is the last node.'),
('75.2','75.3',121,N,'4.10','གནས་ཡོངས་སུ་གྱུར་པའི་དཔེ་ནི་ནམ་མཁའ','Explanation runs through line 125. No TOC node of its own (see 74.4-75.1).'),
]
Um={u[0]:u for u in U}

# blocks: (ids, line, phrase, toc, evidence, note)
def at(first, ids, ev=None, note=''):
    u=Um[first]; return (ids,u[2],u[3],u[4],ev or u[5],note)
B=[
(['0-1'],1,N,'','བོད་སྐད་དུ། ཆོས་དང་ཆོས་ཉིད་རྣམ་པར་འབྱེད་པའི་འགྲེལ་པ',"Title: the commentary gives its own (vritti) title, not the root's; not explained. No TOC node."),
(['0-2'],1,'བཅོམ་ལྡན་འདས་མ་ཕམ་པ་ལ་ཕྱག་འཚལ་ལོ།','','མ་ཕམ་པ་ལ་ཕྱག་འཚལ་ལོ',"Placed by position and meaning: the homage to Ajita differs in wording from the root's homage to Maitreya; not explained. No TOC node."),
at('1.1',['1-1']),
at('2.1',['1-2']),
at('3.1',['1-3'],note='3.3-3.4 are treated in line 27.'),
at('4.1',['1-4']),
at('5.1',['1-5'],note='5.4 opens line 33.'),
at('5.4',['1-6'],ev='བརྗོད་པར་བྱ་བ་དང་། རྗོད་པར་བྱེད་པ',note='6.4 is treated in line 35.'),
at('6.4',['1-7'],note='7.4 is treated in line 37.'),
at('7.4',['1-8'],note='8.4 is treated in line 41.'),
at('8.4',['1-9'],note='9.4 opens line 43.'),
at('9.4',['1-10','1-11']),
at('12.2',['1-12'],note='12.1 closes the passage in lines 43-45.'),
at('13.1',['1-13']),
at('14.1',['1-14','1-15']),
at('15.3',['1-16'],note='16.4 is treated in line 53.'),
at('16.4',['1-17']),
at('18.1',['1-18','1-19']),
at('20.1',['1-20'],note='20.4 is treated in line 57.'),
at('21.2',['1-21'],note='21.1 is treated just before, in line 57.'),
at('22.2',['1-22'],note='22.1 is treated in line 57; 22.4 opens line 61.'),
at('22.4',['1-23']),
at('24.3',['1-24'],note='24.1 and 24.2 are treated earlier in line 61.'),
at('25.1',['1-25']),
at('26.1',['1-26']),
at('27.1',['1-27']),
at('28.1',['1-28']),
at('29.1',['1-29'],note='Even split: 29.3-29.4 open line 69.'),
at('29.3',['1-30']),
at('31.1',['1-31']),
at('32.2',['1-32','1-33']),
at('34.2',['1-34','1-35']),
at('35.4',['1-36'],note='Even split: 36.3-36.4 are quoted later in line 73.'),
at('36.3',['1-37'],note='Even split: 37.3-37.4 are treated in line 75.'),
at('37.3',['1-38'],note='38.4 is treated in line 77.'),
at('39.1',['1-39','1-40']),
at('40.3',['1-41'],note='41.4 begins the next passage.'),
at('41.4',['1-42']),
at('43.1',['1-43']),
at('44.1',['1-44','1-45']),
at('45.3',['1-46'],note='46.4 begins the next passage.'),
at('46.4',['1-47'],note='47.4 begins the next passage.'),
at('47.4',['1-48']),
at('49.2',['1-49'],note='49.1 closes the previous passage.'),
at('50.2',['1-50','1-51']),
at('51.3',['1-52']),
at('53.1',['1-53','1-54']),
at('54.4',['1-55']),
at('56.1',['1-56','1-57']),
at('57.3',['1-58','1-59','1-60']),
at('60.4',['1-61']),
at('62.1',['1-62'],note='62.1 itself is glossed a little later in line 103.'),
at('63.1',['1-63'],note='One section (4.7) but several short passages: placed before the first; 63.2-63.4 are glossed further down line 103.'),
at('64.2',['1-64'],note='64.1 is treated at the end of line 103.'),
at('65.1',['1-65'],note='One section (4.7) but several short passages: placed before the first; 65.2-65.4 follow in line 105.'),
at('66.1',['1-66']),
at('67.1',['1-67'],note='67.4 opens line 111.'),
at('67.4',['1-68']),
at('69.1',['1-69'],note='69.4 begins the next passage.'),
at('69.4',['1-70'],note='70.4 is treated in line 113.'),
at('70.4',['1-71']),
at('72.1',['1-72']),
at('73.2',['1-73'],note='73.1 is treated at the end of line 115; 73.4 is only named.'),
at('74.2',['1-74'],note='74.1 is treated just before; 74.4 in line 119.'),
at('75.2',['1-75'],note='75.1 is treated in line 119, above this position.'),
(['2-1'],125,'ཆོས་དང་ཆོས་ཉིད་རྣམ་པར་འབྱེད་པའི་འགྲེལ་པ་སློབ་དཔོན','','སློབ་དཔོན་དབྱིག་གཉེན་གྱིས་མཛད་པ་རྫོགས་སོ',"Root colophon not quoted or explained: placed before the commentary's own author colophon. No TOC node."),
(['2-2'],127,N,'','ལོ་ཙཱ་བ་བློ་ལྡན་ཤེས་རབ་ཀྱིས་བསྒྱུར',"Root translators' colophon not quoted or explained: the commentary's own translator colophon names a different Tibetan translator. No TOC node."),
]
# per-block evidence and notes where several blocks share a position
own={'1-10':('མཚན་ཉིད་དང་། གྲུབ་པ་དང་',''),
'1-11':('གཟུང་བ་དང་འཛིན་པར་སྣང་བ་མེད་པ་ལ་འཇུག་པས་སོ','Even split: 11.3-11.4 are taken up again later in line 43.'),
'1-15':('སེམས་ཅན་གྱི་ཁམས་ཐུན་མོང་པ་ཞེས་བརྗོད་དོ','Even split: 15.3-15.4 are treated from line 49.'),
'1-19':('རང་གི་རྣམ་པར་རྟོག་པ་སྣང་བའི་ཕྱིར','Even split: 19.3-19.4 are treated later in line 55.'),
'1-32':(None,'32.1 closes the previous passage.'),
'1-33':('ཐུན་མོང་མ་ཡིན་པ་སེམས་ཅན་གྱི་ཁམས་ཀྱི',''),
'1-34':(None,'34.1 closes the previous passage.'),
'1-35':('ཕྱི་མ་ནི་ཉན་ཐོས་དང་རང་སངས་རྒྱས','35.4 opens line 73.'),
'1-40':('མཚན་ཉིད་དང་། རྗེས་སུ་བསྔགས་པ་དང་','Even split: 40.3-40.4 begin the next passage.'),
'1-45':('དམིགས་པ་མི་དམིགས་པའི་སྦྱོར་བས་ནི','Even split: 45.3-45.4 are treated in line 85.'),
'1-50':(None,'50.1 closes the previous passage.'),
'1-51':('འདོམས་པ་ལ་དབང་འབྱོར་བ་ཉིད','Even split: 51.3-51.4 are treated in line 91.'),
'1-54':('སྐུར་པ་འདེབས་པ་སྟེ','54.4 opens line 93.'),
'1-57':('བླ་ན་མེད་པ་ཉིད་དང་','Even split: 57.3-57.4 are treated in line 101.'),
'1-59':('སེམས་ཅན་ཡོངས་སུ་སྨིན་པར་བྱེད་པ',''),
'1-60':('རྣམ་པ་ཐམས་ཅད་མཁྱེན་པ་ཉིད་གཏོད་པར་བྱེད་པ','60.4 opens line 103.'),
}
blocks=[]
for ids,line,ph,toc,ev,note in B:
    for i in ids:
        e,n=own.get(i,(None,None))
        blocks.append({"blocks":[i],"line":line,"phrase":ph,"toc":toc,"evidence":e or ev,"note":note if n is None else n})
units=[{"first":u[0],"last":u[1],"line":u[2],"phrase":u[3],"toc":u[4],"gloss":u[5],"note":u[6]} for u in U]

# ---- verify
errs=[]
starts=[0]
for l in C: starts.append(starts[-1]+len(l)+1)
full='\n'.join(C)
def pos(e,tag):
    l=C[e['line']-1]
    if not l.strip(): errs.append((tag,'empty line'))
    p=e['phrase']
    if p is None: return starts[e['line']-1]
    n=len(re.findall('(?='+re.escape(p)+')',l))
    if n!=1 or l.find(p)<=0: errs.append((tag,'phrase',n,l.find(p),p))
    return starts[e['line']-1]+l.find(p)
def check(lst,key,strict,name):
    ident=lambda e:e.get('first') or e['blocks'][0]
    P=[pos(e,(name,ident(e))) for e in lst]
    for i in range(1,len(P)):
        if P[i]<P[i-1] or (strict and P[i]==P[i-1]): errs.append((name,'order',ident(lst[i])))
    for i,e in enumerate(lst):
        nxt=min([q for q in P if q>P[i]],default=len(full))
        if e[key] not in full[P[i]:nxt]: errs.append((name,key,ident(e),e[key]))
        if e['toc'] and e['toc'] not in tocs: errs.append((name,'toc',e['toc']))
check(blocks,'evidence',False,'B'); check(units,'gloss',True,'U')
order=[]; verse={}; buf=0
for l in R:
    s=l.strip()
    if not s or s.startswith('#'): continue
    buf+=1
    m=re.search(r'\^(\d+-\d+)$',s)
    if m:
        order.append(m.group(1)); verse[m.group(1)]=buf; buf=0
if [b['blocks'][0] for b in blocks]!=order: errs.append(('blocks coverage',set(order)^{b['blocks'][0] for b in blocks}))
lines=[f'{i}.{j}' for i in range(1,76) for j in range(1,verse[f'1-{i}']+1)]
cov=[]
for u in units: cov+=lines[lines.index(u['first']):lines.index(u['last'])+1]
if cov!=lines: errs.append(('unit coverage',len(cov),len(lines),[x for x in lines if cov.count(x)!=1]))
for name,obj in (('placements',blocks),('units',units)):
    json.dump(obj,open(D+name+'.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('blocks',len(blocks),'units',len(units),'verse lines',len(lines),'root ids',len(order))
print('unused toc',sorted(tocs-{u['toc'] for u in units}))
for e in errs: print(e)
print('errors',len(errs))
# consistency: each block position equals the position of a unit holding some of its lines
for b in blocks:
    i=b['blocks'][0]
    if i.startswith('1-'):
        n=i.split('-')[1]
        cnt=[]
        for u in units:
            c=sum(x.split('.')[0]==n for x in lines[lines.index(u['first']):lines.index(u['last'])+1])
            if c: cnt.append((c,u['first'],(u['line'],u['phrase'])==(b['line'],b['phrase'])))
        if not any(c[2] for c in cnt): print('mismatch',i,cnt)
        elif max(c[0] for c in cnt)>max(c[0] for c in cnt if c[2]): print('not majority unit',i,cnt)

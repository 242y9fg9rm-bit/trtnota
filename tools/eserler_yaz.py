import json
def dump(p):
    head={k:v for k,v in p.items() if k!='measures'}
    out=json.dumps(head,ensure_ascii=False)[:-1]+',\n "measures": [\n'+',\n'.join('  '+json.dumps(m,ensure_ascii=False) for m in p['measures'])+'\n ]\n}\n'
    json.loads(out); return out
A='A4/2 A4/2 A4/2 , A4/4 A4/4'
p1={"no":1,"baslik":"Yörü Bire Çiçek Dağı","yore":"Sivas / Şarkışla","kimden":"Aşık Ali İzzet Özkan","derleyen":"Nida Tüfekçi","derlemeTarihi":"1967","notayaAlan":"Nida Tüfekçi","inceleme":"7.6.1970","usul":"7/8",
"meter":"7/8","vurus":2,"tempo":116,"karar":"A4","donanim":["B{-2}"],
"lines":[[0,1],[2,3,4],[5,6],[7,8],[9,10],[11,12],[13,14],[15,16],[17,18],[19,20],[21,22],[23,24,25]],
"sozluk":[{"k":"Suna","a":"ördek"},{"k":"Firkat","a":"ayrılık"},{"k":"Figân","a":"inleme"},{"k":"Âhir","a":"son, sonuç"}],
"measures":[
 {"pre":"|:","n":"B4/1 C5/1 , D5/4 , C5/.5 D5/.5 B4/.5 C5/.5 A4/2 , C5/1 B4/1 C5/1 B4/1"},
 {"n":"B4/1 A4/1 , A4/4 A4/4 A4/4"},
 {"n":"G4/2 C5/1 A4/3 , C5/1 B4/1 C5/1 B4/1 , C5/.5 D5/.5 B4/3"},
 {"n":"B4/1 A4/1 , A4/4 A4/4 A4/4"},
 {"post":":|","n":A},
 {"n":"B5/1:YÖ;GÖL;DE C6/1 , C6/4:RÜ;LER;DE , B5/1:Bİ;DE;MOĞ C6/2 B5/1 , C6/1:RE;KÜ;LU B5/1 A5/2"},
 {"n":"B5/1:Çİ;ÇÜ;NE C6/1 , C6/3:ÇEK;CÜK;HA B5/1 , B5/3:DA;SU;LOL A5/1 , A5/4:ĞI;NA;DU"},
 {"n":"A5/2 A5/2 A5/2 , A5/4 A5/4"},
 {"n":"F#5/1:SEN;SE;DÜN G5/1 , A5/4:DE;Sİ;YA , B5/1:SU;HA;HAL A5/3 , A5/4:NA;YAT;DAN"},
 {"n":"B5/1:BOY;VE;HA C6/1 , C6/1:LUM;RİR;LA B5/2 A5/1 , A5/4:GAL;CA;GAL , G5/.5:DI;NA;DI F#5/.5 G5/1 , z/2"},
 {"n":"C6/1 B5/1 , C6/1 B5/2 A5/1 , A5/4 , G5/1 F#5/1 G5/2"},
 {"n":"B5/1:HEP;BE;TEZ C6/1 D6/1:GUŞ;NAĞ;SE B5/1 , C6/2 , C6/1:LA;LA;VİŞ B5/3 , B5/3:RIN;RIM;DİK A5/1"},
 {"n":"A5/2:DÖ;YA;TEZ A5/2:NÜM;NA;AY A5/2 , A5/4:ÇA;YA;RIL A5/4:ĞI;NA;DIK"},
 {"n":"A5/2 A5/2 A5/2 , A5/4 A5/4"},
 {"n":"F#5/1:BÜL;FİR;A G5/1 , A5/4:BÜ;KA;Hİ , G5/1:LÜN;Tİ;Rİ F5/3 , Eb5/1:GON;Fİ;PİŞ D5/1 C5/2"},
 {"n":"B4/1:CA;GA;MA C5/1 , D5/4:SI;NIM;NIM , C5/1:SOL;GEL;GEL B4/2 A4/1 , A4/4:DU;Dİ;Dİ"},
 {"n":A},
 {"n":"B4/1:BA C5/1 , D5/4:KA , C5/.5:RIM D5/.5 B4/.5 C5/.5 A4/2 , C5/.5:Kİ D5/.5 B4/.5 C5/.5 A4/2"},
 {"n":"B4/1:YÂR C5/1 , D5/4:GE , D5/1t:LE B4/1t C5/1t A4/2 , C5/.5:CEK D5/.5 B4/.5 C5/.5 A4/2"},
 {"n":"B4/1:YÂ C5/1 , D5/4:RE , C5/.5:ME D5/.5 B4/.5 C5/.5 A4/2 , C5/1:MEL B4/1 C5/1 B4/1"},
 {"post":"||","n":"B4/1:HE A4/1 , A4/4:MO A4/4:LA A4/4:CAK"},
 {"pre":"|:","n":"B4/1:MI C5/1 , D5/4:SI , C5/.5:RA D5/.5 B4/.5 C5/.5 A4/2 , C5/1:SUL B4/1 C5/1 B4/1"},
 {"n":"B4/1:TA A4/1 , A4/4:NO A4/4:LA A4/4:CAK"},
 {"n":"G4/2:YU C5/1:SU A4/3 , C5/1:FU B4/1 C5/1 B4/1 , C5/.5:KE D5/.5 B4/3"},
 {"n":"B4/1:NA A4/1 , A4/4:NIM A4/4:GEL A4/4:Dİ"},
 {"post":":|","n":A}
]}
T="D5/6:ĞI;RE z/2"
p2={"no":2,"baslik":"Şu Aydın'ın Uşağı","yore":"Isparta / Barla","kimden":"Yalçın Özsoy","derleyen":"Nida Tüfekçi","derlemeTarihi":"1963","notayaAlan":"Nida Tüfekçi","inceleme":"7.6.1970","usul":"9/4",
"meter":"9/4","vurus":4,"tempo":100,"karar":"G4","donanim":["F#","C#"],
"lines":[[i] for i in range(11)],"sira":[0,1,0,2,3,4,5,6,7,8,9,10,0,2],
"sozluk":[{"k":"Tabiat","a":"huy, ahlâk"}],
"measures":[
 {"n":"F4/2 G4/2 A4/2 Bb4/2 C5/2 D5/2 E5/2 D5/1 E5/1 D5/1 E5/1 C5/2 B4/1 C5/1 B4/1 A4/1 G4/1 F4/1 G4/2 D5/6 z/2"},
 {"pre":"[1","post":":|","volta":1,"n":"F4/2 G4/2 A4/2 Bb4/2 C5/2 D5/2 E5/2 D5/1 E5/1 D5/2 C5/2 B4/2 A4/2 G4/2 F4/2 G4/6 z/2"},
 {"pre":"[2","post":"||","volta":2,"n":"D5/2 G5/2 G5/2 Fn5/2 F5/1 E5/1 F5/2 E5/2 D5/1 E5/1 D5/2 C5/2 Bb4/2 A4/2 G4/2 F4/2 G4/6 z/2"},
 {"n":"D5/4:ŞU;İĞ G5/3:AY;NEM F5/1 A5/4 G5/2:DI;DÜŞ G5/4:NIN;DÜ E5/2 Fn5/3:U;YER E5/1 D5/2:ŞA;LE C5/2 "+T},
 {"n":"C5/2:ŞU;İĞ D5/2 E5/2:AY;NEM F5/2 G5/2 A5/2 G5/3:DI;DÜŞ G5/1:NIN;DÜ G5/1:A;A G5/1:MAN;MAN E5/2 Fn5/3:U;YER E5/1 D5/2:ŞA;LE C5/2 "+T},
 {"n":"F4/2:GEV;GA G4/2 A4/2:ŞEK;RIŞ Bb4/2 C5/2 D5/2 E5/3:BAĞ;DI D5/1:LAR D5/1:A;A D5/1:MAN;MAN C5/2 B4/2:GU;GA B4/1:ŞA;ZEL A4/1 G4/1:;LE F4/1 G4/2 "+T},
 {"post":"||","n":"F4/2:GEV;GA G4/2 A4/2:ŞEK;RIŞ Bb4/2 C5/2 D5/2 E5/3:BAĞ;DI D5/1:LAR D5/1:A;A D5/1:MAN;MAN C5/2 B4/2:GU;GA B4/1:ŞA;ZEL A4/1 G4/1:;LE A4/1 F4/1 A4/1 G4/6:ĞI;RE z/2"},
 {"n":"D5/4:ŞA;TA G5/3:KA;Bİ F5/1 A5/4 G5/2:MA;A G5/4:KA;TİM E5/2 Fn5/3:BİL;GU E5/1 D5/2:MEZ;RU C5/2 D5/6:LER;SUN z/2"},
 {"n":"C5/2:ŞA;TA D5/2 E5/2:KA;Bİ F5/2 G5/2 A5/2 G5/3:MA;A G5/1:KA;TİM G5/1:A;A G5/1:MAN;MAN E5/2 Fn5/3:BİL;GU E5/1 D5/2:MEZ;RU C5/2 D5/6:LER;SUN z/2"},
 {"n":"D5/2:ÇAT;BA G5/2 G5/2:LA;KA Fn5/2 F5/1 E5/1 F5/2 E5/3:DIR;RIM D5/1:LAR D5/1:A;A D5/1:MAN;MAN C5/2 Bb4/2:BI;GÜ B4/1:ÇA;ZEL A4/1 G4/1:;LE F4/1 G4/2 "+T},
 {"post":"|]","n":"F4/2:ÇAT;BA G4/2 A4/2:LA;KA Bb4/2 C5/2 D5/2 E5/3:DIR;RIM D5/1:LAR D5/1:A;A D5/1:MAN;MAN C5/2 B4/2:BI;GÜ B4/1:ÇA;ZEL A4/1 G4/1:;LE A4/1 F4/1 A4/1 G4/6:ĞI;RE z/2"}
]}

AP="A4/2 A4/1 A4/1 A4/1 A4/1 A4/2 A4/1 A4/1 A4/2 A4/4"
p3={"no":3,"baslik":"Kalk Gidelim Yâr Senin İle Nemse'ye","yore":"Kırklareli","kimden":"Aşık Ali Tanburacı","derleyen":"Nida Tüfekçi","derlemeTarihi":"6.6.1966","notayaAlan":"Nida Tüfekçi","inceleme":"7.6.1970","usul":"4/4 ve 6/4",
"meter":"4/4","vurus":4,"tempo":70,"karar":"A4","donanim":["B{-3}"],
"lines":[[i,i+1] for i in range(0,36,2)],
"sozluk":[{"k":"Nemse","a":"Osmanlı İmparatorluğu döneminde Almanya ve Avusturya'ya verilen ad"},{"k":"Mâil","a":"hevesli, istekli, tutkun"}],
"measures":[
 {"n":"D5/2 E5/1 E5/1 E5/1 E5/1 F5/2 G5/2 G5/1 F5/1 E5/1 E5/1 D5/2"},
 {"n":"G5/2 G5/1 F5/1 E5/1 E5/1 F5/1 E5/1 D5/2 D5/1 E5/1 C5/4"},
 {"n":"D5/2 D5/1 D5/1 E5/1 E5/1 D5/2 E5/2 F5/1 G5/1 F5/1 E5/1 D5/2"},
 {"n":"D5/2 D5/1 C5/1 B4/1 A4/1 C5/1 B4/1 A4/1 A4/1 A4/2 A4/4"},
 {"n":"E5/2 E5/1 D5/1 C5/1 C5/1 D5/2 C5/2 C5/1 B4/1 A4/4"},
 {"n":"B4/1 A4/1 B4/1 D5/1 C5/1 C5/1 B4/2 B4/2 B4/1 A4/1 A4/1 A4/1 A4/2"},
 {"n":AP},
 {"post":"||","n":"z/4 C5/2:KALK;KALK D5/2:Gİ;Gİ E5/4:DE;DE E5/4:LİM;LİM"},
 {"meter":"6/4","post":"||","n":"E5/3:YÂR;YÂR D5/1 E5/2:SE;SE F#5/2:Nİ;Nİ A5/4:Nİ;Nİ G5/4 Fn5/3:LE;LE E5/1 D5/4"},
 {"meter":"4/4","n":"G5/4:NEM;YO F#5/4 E5/2 F5/2 G5/2 Fn5/1:SE;KU E5/1"},
 {"n":"E5/2:YE;ŞA E5/1 E5/1 E5/1 E5/1 E5/2 E5/1 E5/1 E5/2 E5/4"},
 {"n":"E5/4:AH;AH G5/2:SA;SA G5/2:RI;RI G5/2:KÂ;KÂ F5/2 E5/2 D5/2"},
 {"n":"G5/2:KÜL;KÜL F5/2 E5/2 F5/1 E5/1 D5/2 D5/1 E5/1 C5/4"},
 {"n":"D5/4:YÂR;AL E5/2:DÖ;YA E5/2:KÜ;NA E5/2:VER;ĞI F5/1 G5/1 E5/2 D5/2"},
 {"n":"D5/3:MİŞ;NA C5/1 B4/2 C5/1 B4/1 A4/6 z/2"},
 {"n":"E5/3:EN;YA D5/1 C5/2 D5/2 C5/2 C5/1 B4/1 A4/4"},
 {"n":"B4/1 A4/1 B4/1 D5/1 C5/3 B4/1 B4/3:SE;KI A4/1 A4/4:YE;ŞA"},
 {"post":"||","n":AP},
 {"post":"||","n":"z/4 C5/2:SEN;MA D5/2:BE;İ E5/4:NİM;LOL E5/4:SİN;DUM"},
 {"meter":"6/4","post":"||","n":"E5/3:VER;O D5/1 E5/2:MEM;SEN F#5/2 A5/4:SE;DE G5/4 Fn5/3:Nİ;Kİ E5/1 D5/4"},
 {"meter":"4/4","n":"G5/4:KİM;BA F#5/4 E5/2 F5/2 G5/2 Fn5/1:SE;KI E5/1"},
 {"n":"E5/2:YE;ŞA E5/1 E5/1 E5/1 E5/1 E5/2 E5/1 E5/1 E5/2 E5/4"},
 {"n":"E5/4:GEL G5/2:GÜ G5/2:LÜM G5/2:GEL F5/2 E5/2 D5/2"},
 {"n":"G5/3:GÖR F5/1 E5/2 F5/1 E5/1 D5/2 D5/1 E5/1 C5/4"},
 {"n":"D5/4:NE E5/4:HÂ E5/2:LOL F5/1 G5/1 E5/2 D5/2"},
 {"n":"D5/3:DU C5/1 B4/2 C5/1 B4/1 A4/6 z/2"},
 {"n":"E5/3:YÂR D5/1 C5/2 D5/2 C5/2 C5/1 B4/1 A4/4"},
 {"n":"B4/1:YÂR A4/1 B4/1 D5/1 C5/3 B4/1 B4/3:BA A4/1 A4/4:NA"},
 {"n":AP},
 {"n":"E5/2:ŞİM E5/4:DEN E5/2:DE G5/2:SON F5/2 E5/2 D5/2"},
 {"n":"G5/3:RA F5/1 E5/2 F5/1 E5/1 D5/2 D5/1 E5/1 C5/4"},
 {"n":"D5/4:YÂR E5/2:HA E5/2:RA E5/2:MOL F5/1 G5/1 E5/2 D5/2"},
 {"n":"D5/3:SUN C5/1 B4/2 C5/1 B4/1 A4/6 z/2"},
 {"n":"E5/3:ŞU D5/1 C5/3 D5/1 C5/2:YER C5/1 B4/1 A4/4"},
 {"n":"B4/1:LER A4/1 B4/1 D5/1 C5/3 B4/1 B4/3:BA A4/1 A4/4:NA"},
 {"post":"|]","n":AP}
]}
p4={"no":4,"baslik":"Kalenin Başına Ekerler Darı","yore":"Sivas / İmranlı","kimden":"Bebek İsmail","derleyen":"Nida Tüfekçi","derlemeTarihi":"","notayaAlan":"Nida Tüfekçi","inceleme":"13.2.1970","usul":"2/4",
"meter":"2/4","vurus":4,"tempo":96,"karar":"A4","donanim":["B{-2}"],
"lines":[[0,1,2,3],[4,5,6,7],[8,9,10,11],[12,13,14,15],[16,17,18],[19,20,21],[22,23,24],[25,26,27],[28,29,30,31]],
"sozluk":[{"k":"Küncü","a":"susam tanesi"}],
"measures":[
 {"n":"A4/4 A4/2 B4/2"},{"n":"C5/4 C5/2 A4/2"},{"n":"B4/4 C5/1 D5/1 B4/1 C5/1"},{"n":"A4/4 A4/4"},
 {"n":"C5/1 D5/3 D5/2 D5/2"},{"n":"C5/3 D5/1 B4/1 A4/1 B4/2"},{"n":"C5/3 D5/1 B4/2 A4/2"},{"n":"A4/4 A4/4"},
 {"n":"A4/3 G4/1 A4/2 B4/2"},{"n":"C5/3 D5/1 C5/2 A4/2"},{"n":"B4/4 C5/1 D5/1 B4/1 C5/1"},{"n":"A4/4 A4/4"},
 {"pre":"|:","n":"D5/.5 C5/.5 D5/3 D5/2 D5/1 B4/1"},{"n":"C5/3 D5/1 B4/1 A4/1 B4/2"},{"n":"C5/3 D5/1 B4/2 A4/2"},{"post":":|","n":"A4/4 A4/4"},
 {"n":"A4/4:KA;KA;KA A4/2:LE;LE;LE B4/2:NİN;NİN;NİN"},
 {"n":"C5/4:BA;BA;BA C5/2:ŞIN;ŞIN;ŞIN A4/2:DA;DA;DA"},
 {"n":"B4/4:E;E;TAŞ C5/1:KER;KER;BEN D5/1 B4/1:LER;LER;O C5/1"},
 {"n":"A4/4:DA;KÜN;LAY A4/4:RI;CÜ;DIM"},
 {"n":"C5/1:E;E;E D5/3 D5/2:KER;KER;LÂ D5/2:LER;LER;GÖZ"},
 {"n":"C5/3:Bİ;Bİ;ÜS D5/1 B4/1:ÇER;ÇER;TÜ A4/1 B4/2:LER;LER;NE"},
 {"n":"C5/3:E;SE;KAŞ D5/1 B4/2:DER;VER;BEN A4/2:LER;LER;O"},
 {"n":"A4/4:KÂ;GEN;LAY A4/4:RI;Cİ;DIM"},
 {"n":"A4/3:YAR;YAR;BA G4/1 A4/2:BA;BA;CI B4/2:NA;NA;SI"},
 {"n":"C5/3:YOL;YOL;GÜ D5/1 C5/2:LA;LA;ZE A4/2:MIŞ;MIŞ;LE"},
 {"n":"B4/4:AY;AY;GAR C5/1:VAY;VA;DAŞ D5/1 B4/1:NAN;TU;O C5/1"},
 {"post":"||","n":"A4/4:NA;RUN;LAY A4/4:RI;CU;DIM"},
 {"pre":"|:","n":"D5/.5:OY;BİR C5/.5 D5/3 D5/2:TE;A D5/1:Mİ;YA B4/1"},
 {"n":"C5/3:RA;ĞÜS D5/1 B4/1:ĞA;TÜ A4/1 B4/2:YA;NE"},
 {"n":"C5/3:YAN;DÖN D5/1 B4/2:TE;TE A4/2:MİR;MİR"},
 {"post":":|","n":"A4/4:A;A A4/4:ĞA;ĞA"}
]}

def R(s,n): return ";".join([s]*n)
# ---- No 6
MID="A4/4:{1} G4/2 , B4/2:{2} C5/2 D5/1 B4/1 , C5/1:{3} D5/1 B4/2 , B4/2:{4} A4/2 , "
def m6(kind, syl):
    # syl: 9 hece grubu (A ve C kalıbı) ya da 7 (B kalıbı); her biri "v1;v2;v3" ya da boş
    s=lambda i: (":"+syl[i]) if syl and syl[i] else ""
    head = ("C5/2%s B4/2 , " % s(0)) if kind=='A' else ("C5/1%s B4/1 C5/2 , " % s(0))
    mid = "A4/4%s G4/2 , B4/2%s C5/2 D5/1 B4/1 , C5/1%s D5/1 B4/2 , B4/2%s A4/2 , " % (s(1),s(2),s(3),s(4))
    if kind=='B': end="A4/6%s A4/4~%s A4/6" % (s(5),s(6))
    else: end="A4/4%s G4/2 , C5/1%s B4/1 C5/2 , C5/2%s C5/1%s B4/1 C5/2" % (s(5),s(6),s(7),s(8))
    return {"n":head+mid+end}
G3=R("GIZ",3); L3=R("LAR",3)
k1=["KAR;KAR;KAR","YA;YA;YA","ĞAR;ĞAR;ĞAR","BAR;KAR;A","DAN;ÜS;YAZ","BAR;TÜ;LA","DAN;NE;NIR"]
k2=["YOL;ÇIK;GÜN","LAR;TIM;DO","KA;DU;ĞAR","PAN;VAR;BE","DI;ÜS;YAZ","KAR;TÜ;LA","DAN;NE;NIR"]
k3=["NE;ME;O","GE;ĞER;YÂR","LEN;Kİ;BA","VAR;KÖR;NA","NE;OL;GE","Gİ;MU;LİN","DEN;ŞUM;CE"]
k4=["HA;YÂR;HEM","BER;SE;SE","GEL;VEM;VER","ME;YÂR;HEM","Dİ;ÜS;NAZ","YAR;TÜ;LA","DAN;NE;NIR"]
p6={"no":6,"baslik":"Kar Yağar Bardan Bardan","yore":"Sivas","kimden":"Remziye Akkaplan","derleyen":"Nida Tüfekçi","derlemeTarihi":"6.2.1970","notayaAlan":"Nida Tüfekçi","inceleme":"7.6.1970","usul":"20/8 (8+12)",
"meter":"20/8","vurus":2,"tempo":184,"karar":"A4","donanim":["B{-2}"],
"lines":[[i] for i in range(10)],"sira":list(range(10))+[0,1],
"sozluk":[{"k":"Bardan bardan","a":"lâpa lâpa"},{"k":"Usul","a":"8 + 12 = 20; (2+3+3) + (2+2+3) + (2+3)"}],
"measures":[m6('A',None),m6('B',None),m6('A',k1+[G3,L3]),m6('B',k1),m6('A',k2+[G3,L3]),m6('B',k2),m6('A',k3+[G3,L3]),m6('B',k3),m6('C',k4+[G3,L3]),m6('B',k4)]}
p6["measures"][1]["post"]="||"; p6["measures"][9]["post"]="|]"
# ---- No 7
S1="A4/2 A4/2 G4/2 , A4/4 A4/4 , E5/2 E5/2"; S2="G4/2 A4/1 A4/1 A4/2 , A4/4 A4/4 , E5/2 E5/2"
p7={"no":7,"baslik":"Ağ Elime Mor Kınalar Yakdılar","yore":"Denizli / Acıpayam","kimden":"Süleyman Uğur","derleyen":"Nida Tüfekçi","derlemeTarihi":"1968","notayaAlan":"Nida Tüfekçi","inceleme":"7.6.1970","usul":"9/8",
"meter":"9/8","vurus":2,"tempo":220,"karar":"A4","donanim":["B{-3}"],
"lines":[[0,1,2],[3,4,5],[6,7,8],[9,10,11],[12,13,14],[15,16,17],[18,19,20],[21,22,23],[24]],
"sira":[0,1,2,3,0,1,2,3]+list(range(4,25))+[0,1,2,3],
"sozluk":[{"k":"Merdimen","a":"merdiven"},{"k":"Sendi","a":"sende"},{"k":"Tamahdım","a":"arzum"},{"k":"Başındı","a":"başında"},{"k":"Hurlar","a":"horlar"},{"k":"Galındı","a":"kal artık"}],
"measures":[
 {"pre":"|:","n":S1},{"n":S2},{"n":S2},{"post":":|","n":S1},
 {"n":"D5/2:A;MER;YÜ , E5/2:ĞE;Dİ;CE E5/2 , E5/4:Lİ;MEN;DAĞ E5/4:ME;DEN;BA , E5/2 E5/2"},
 {"n":"E5/2:MOR;EN;ŞIN E5/2 , D5/2:KI;Dİ;DI , E5/4:NA;MEN;NAS E5/4:LAR;DİM;MA , E5/2 G5/2"},
 {"n":"D5/2:YAK;YI;LI D5/2 , D5/2:DI;KIL;PI , C5/4:LAR;DIM;NAR B4/4 , B4/2:_ A4/2"},
 {"n":S2},{"n":S1},
 {"n":"D5/2:GA;MEV;AS , E5/2:DE;LÂ;MA E5/2 , E5/4:RİM;İ;SI E5/4:YOK;ZİN;YI , E5/2 E5/2"},
 {"n":"E5/2:GUR;VER;KIL E5/2 D5/2:BE;Dİ;MIŞ , E5/4:TE;Ğİ;SU E5/4:LE;NE;LA , E5/2 G5/2"},
 {"n":"D5/2:SAD;Dİ;RI D5/2 D5/2:DI;KİL;HUR , C5/4:LAR;DİM;LAR B4/4 , B4/2:_ A4/2"},
 {"n":S2},{"n":S1},
 {"n":"D5/2:O;HER;GA E5/2:Nİ;Çİ;LIN E5/2:;;DI , E5/4:Kİ;ÇEK;GAL E5/4:YA;TEN;GAL , E5/2 E5/2"},
 {"n":"E5/2:ŞIN;AL;SÜ E5/2:;;PÜR D5/2:DI;DI;GÜ , E5/4:GE;MAL;ÇAL E5/4:LİN;DIM;DI , E5/2 G5/2"},
 {"n":"D5/2:ET;TA;ĞIM D5/2 , D5/2:Dİ;KIN;EV , C5/4:LER;DIM;LER B4/4 , B4/2:_ A4/2"},
 {"n":S2},{"n":S1},
 {"n":"D5/2:AĞ;GIR;BA E5/2 E5/2:LA;MI;ŞI , E5/4:RAĞ;ZI;MA E5/4:LAR;GÜL;LIP , E5/2 E5/2"},
 {"n":"E5/2:GÖZ;SEN;GUR E5/2 D5/2:YA;Dİ;BE , D5/4:ŞI;GAL;TE C5/4:MI;DI;LE , C5/2 E5/2"},
 {"n":"D5/2:Sİ;TA;Gİ C5/2:LE;MAH;DE C5/2 , C5/4:RİM;DIM;RİM C5/4 , C5/2 C5/2"},
 {"n":"C5/2 C5/2 C5/2 , C5/4 C5/4 , C5/2 D5/2"},
 {"n":"B4/2:O;O;O B4/2:FOF;FOF;FOF B4/2 , B4/4 B4/4 , B4/2 B4/2"},
 {"post":"||","n":"B4/2 B4/2 B4/2 , B4/4 B4/4 , B4/2 D5/2"}
]}
# ---- No 8
p8={"no":8,"baslik":"Evlerine Ben Varamadım Tavşandan","yore":"Denizli / Acıpayam","kimden":"Hüseyin Aktekin / Süleyman Uğur","derleyen":"Nida Tüfekçi","derlemeTarihi":"1967","notayaAlan":"Nida Tüfekçi","inceleme":"7.6.1970","usul":"9/8",
"meter":"9/8","vurus":2,"tempo":216,"karar":"A4","donanim":["B{-2}"],
"lines":[[0,1,2],[3,4,5],[6,7,8],[9,10,11],[12,13,14],[15,16]],
"sira":[0,1,2,0,1,2,3,4,5,3,4,5,6,7,8,6,7,8]+list(range(9,17)),
"sozluk":[{"k":"Cavır","a":"gâvur"},{"k":"Guraz","a":"zayıflık, fizik güçsüzlüğü"},{"k":"Hârım","a":"bahçe, tarla çiti"},{"k":"Güççük","a":"küçük, ufak"},{"k":"Not","a":"Saz bölümü türkü bittikten sonra çalınır."}],
"measures":[
 {"pre":"|:","n":"B4/2 C5/2 , D5/2 Eb5/1 D5/1 , C5/2 C5/1 B4/1 , C5/6"},
 {"n":"B4/2 C5/2 , D5/2 Eb5/1 D5/1 , C5/1 B4/1 C5/2 , D5/2 B4/2 A4/2"},
 {"post":":|","n":"B4/2 A4/2 , A4/4 A4/4 A4/6"},
 {"pre":"|:","n":"G5/4:%s E5/4:%s E5/4:%s , E5/2:%s D5/2 C5/2:%s" % (R("EV",4),R("LE",4),R("Rİ",4),R("NE",4),R("DE",4))},
 {"n":"E5/3:%s D5/1 , D5/2:%s D5/2:%s , C5/1:%s B4/1 C5/2 , D5/2:%s B4/2 A4/2:%s" % (R("BEN",4),R("VA",4),R("RA",4),R("MA",4),R("DIM",4),R("DA",4))},
 {"post":":|","n":"B4/2:DAV;KÖ;HO;HÂ A4/2 , A4/4:ŞAN;PEK;ROZ;RIM A4/4~:DAN;TEN;DAN;DAN A4/6"},
 {"pre":"|:","n":"B4/2:OĞ;CA;CA;GÜÇ C5/2:LU;VI;VI; , D5/2:MUZ;RIN;RIN;CÜ Eb5/1 D5/1 , C5/2:GÜÇ;GI;GI;CÜ C5/1:CÜ;;;ĞÜ B4/1 , C5/6:CÜK;ZI;ZI;DÜM"},
 {"n":"B4/2:U;FİS;U;A C5/2:YU;;YU; , D5/2:MUŞ;TAN;MUŞ;YIR Eb5/1 D5/1:DA;DA;DA; , C5/1:GAL;GEY;GAL;DI B4/1 C5/2 , D5/2:MIŞ;MİŞ;MIŞ;LAR B4/2 A4/2:DA;DE;DA;DA"},
 {"post":":|","n":"B4/2:AK;İ;GU;YÂ A4/2 , A4/4:ŞAM;PEK;RAZ;RIM A4/4~:DAN;TEN;DAN;DAN A4/6"},
 {"n":"z/2 D5/1 C5/1 , D5/2 B4/2 , D5/1 C5/1 D5/1 B4/1 , D5/2 B4/2 A4/2"},
 {"n":"D5/2 D5/1 C5/1 , D5/2 B4/2 , D5/2 D5/2 , A4/2 A4/2 A4/2"},
 {"n":"z/2 D5/1 C5/1 , D5/2 B4/2 , z/2 D5/1 C5/1 , D5/2 B4/2 A4/2"},
 {"n":"D5/1 C5/1 D5/1 C5/1 , D5/2 B4/2 , D5/1 C5/1 D5/2 , A4/2 A4/2 A4/2"},
 {"n":"D5/2 C5/1 C5/1 , D5/2 B4/2 , D5/2 C5/1 C5/1 , D5/2 B4/2 A4/2"},
 {"n":"D5/2 C5/1 C5/1 , D5/2 B4/2 , D5/1 C5/1 D5/2 , A4/2 A4/2 A4/2"},
 {"n":"D5/1 C5/1 D5/1 D5/1 , C5/2 B4/2 , D5/1 C5/1 D5/1 D5/1 , D5/2 B4/2 A4/2"},
 {"post":"|]","n":"D5/1 C5/1 D5/1 D5/1 , D5/2 B4/2 , D5/1 C5/1 D5/2 , A4/2 A4/2 A4/2"}
]}
# ---- No 9
SA="C5/.5 D5/.5 C5/.5 D5/.5 B4/2 G4/2 , C5/1 C5/.5 C5/.5 C5/1 B4/1 , C5/2 B4/.5 A4/.5 G4/1 , A4/2 z/2"
SB="C5/1 D5/1 , E5/2 D5/2 , (E5)C5/2 D5/1 E5/1 , C5/2 B4/1 A4/1 , A4/2 z/2"
p9={"no":9,"baslik":"Endim Dere Beklerim Bi Denem","yore":"Kastamonu / İnebolu","kimden":"Sarı Recep","derleyen":"Nida Tüfekçi","derlemeTarihi":"1958","notayaAlan":"Nida Tüfekçi","inceleme":"7.6.1970","usul":"9/8",
"meter":"9/8","vurus":2,"tempo":126,"karar":"A4","donanim":["B{-2}"],
"lines":[[0,1],[2,3],[4,5],[6,7],[8,9],[10,11]],
"sira":[0,1,0,1,2,3,4,5,6,7,8,9,10,11,0,1,2,3,4,5],
"sozluk":[{"k":"Bi denem","a":"bir tanem"},{"k":"Gemüklerim","a":"kemiklerim"},{"k":"Çif","a":"çift"}],
"measures":[
 {"pre":"|:","n":"C5/2 B4/2 G4/2 , A4/2 z/1 D5/1 , C5/1 C5/1 B4/1 G4/1 , A4/2 z/2"},
 {"post":":|","n":SA},
 {"n":SB},{"n":SB},{"n":SA},{"n":SA},
 {"n":"E5/2 E5/2 E5/2 , D5/1:EN;EL;EN;GÜ D5/1:DİM;LER;DİM;VER E5/2 , E5/1:DE;YÂ;DE;Cİ E5/3:RE;RİM;RE;Nİ , E5/4:BEK;DE;DE;A"},
 {"n":"E5/6:LE;DİK;DUR;RAR , E5/3:RİM;ÇE;DUM;KEN D5/1 , D5/1:%s E5/1:%s C5/.5 D5/.5 C5/1 , D5/2:%s z/2" % (R("Bİ",4),R("DE",4),R("NEM",4))},
 {"n":"C5/1:VAY;SIZ;BİR;BİR D5/1 E5/2 F5/1:BE;LI;ÇİF;GÜ E5/1 , E5/1:NİM;YOR;GÜ;ZE D5/3 , C5/2:E;GE;VER;LE B4/1 A4/1 , A4/4:MEK;MÜK;CİN;VU"},
 {"n":"A4/6:LE;LE;VUR;RUL , A4/1.5:RİM;RİM;DUM;DUM B4/.5 A4/1 B4/1 , C5/2 D5/2 , E5/4"},
 {"n":"D5/1:VAY;SIZ;BİR;BİR E5/3 , C5/2:BE;LI;ÇİF;GÜ , D5/3:NİM;YOR;GÜ;ZE B4/1 , C5/1:E;GE;VER;LE B4/1 D5/2 , B4/1:MEK;MÜK;CİN;VU A4/3"},
 {"post":"||","n":"A4/6:LE;LE;VUR;RUL , A4/4:RİM;RİM;DUM;DUM , C5/2:_ B4/2 , A4/4"}
]}

# ---- No 5
RUN="D5/.5{0} E5/.5 D5/.5 E5/.5 C#5/1{1} B4/1"
p5={"no":5,"baslik":"Tek Kapıdan Çıktım Yüzüm Peçeli","yore":"Amasya","kimden":"Yöre Ekibi","derleyen":"TRT Ankara Radyosu THM Müdürlüğü","derlemeTarihi":"1965","notayaAlan":"Nida Tüfekçi","inceleme":"7.6.1970","usul":"2/4",
"meter":"2/4","vurus":4,"tempo":66,"karar":"A4","donanim":["Bb"],
"lines":[[0,1,2],[3,4,5],[6,7,8],[9,10,11],[12,13,14],[15,16,17],[18,19,20],[21]],
"sozluk":[{"k":"Geçeli","a":"sıralı"},{"k":"Doğrsaydı","a":"doğursa idi"},{"k":"Helvacı","a":"yer, belde adı"}],
"measures":[
 {"n":"A5/1 A5/.5 A5/.5 A5/1 F{+3}5/1 G5/1 G5/.5 G5/.5 G5/1 E5/1"},
 {"n":"F5/2 E5/1 D5/1 "+RUN.format("","")},
 {"n":"A4/1 B4/1 C#5/.5 D5/.5 C5/.5 D5/.5 C5/.5 D5/.5 C5/.5 D5/.5 C5/1 E5/1"},
 {"post":":|","n":RUN.format("","")+" A4/2 z/2"},
 {"n":"z/2 C5/1:TEK;DAĞ;ME D5/1:KA;DAN;ZA E5/1:PI;YU;RI E5/3:DAN;VAR;MI"},
 {"n":"E5/2:ÇIK;LAN;HEL E5/2:DIM;DI;VA E5/1:YÜ;KA;CI E5/3:ZÜM;YA;YA"},
 {"n":"E5/1:PE;LA;EŞ G5/1 F5/1:ÇE;RI;SİN E5/1 D5/4:Lİ;MIZ;LER"},
 {"pre":"|:","n":"A5/2:AH;GA;AL A5/1:BAP;Mİ;YE F{+3}5/1 G5/2:LA;LE;Şİ G5/1:RO;YOĞ;Lİ E5/1"},
 {"n":"F5/.5:TUR;RUL;Ü G5/.5 F5/1 E5/1:MUŞ;DU;ZE D5/1 "+RUN.format(":İ;MA;Rİ",":Kİ;YA;ME")},
 {"n":"A4/1:GE;LA;ÖRT B4/1 C#5/.5:ÇE;RI;SÜN D5/.5 C5/.5 D5/.5 C5/.5 D5/.5 C5/.5 D5/.5 C5/1:Lİ;MIZ;LER E5/1"},
 {"post":":|","n":RUN.format(":VAY;VAY;VAY","")+" A4/4:VAY;VAY;VAY"},
 {"n":"z/2 C#5/1:HU;NO;GE D5/1:LÛ;LA;LEN E5/1:SİM;TAŞ;GE E5/3:DE;DOĞR;ÇEN"},
 {"n":"E5/2:AL;SAY;YA E5/2:NI;DI;ZIK E5/1:SI;A;OL E5/3:RA;NA;MUŞ"},
 {"post":"||","n":"E5/1:PER;LA;DE G5/1 F5/1:ÇEM;RI;SİN E5/1 D5/4:Lİ;MIZ;LER"},
 {"pre":"|:","n":"A5/3:NEY F{+3}5/1:LE G5/2:YİM G5/1:DÜN E5/1"},
 {"n":"F5/.5:YA G5/.5 F5/1 E5/1:DA D5/1 "+RUN.format(":DÜN",":YA")},
 {"n":"A4/1:MA B4/1 C#5/.5:LI D5/.5 C5/.5 D5/.5 C5/.5 D5/.5 C5/.5 D5/.5 C5/1:NI E5/1"},
 {"n":RUN.format(":VAY","")+" A4/4:VAY"},
 {"n":"A5/1:GÖ A5/2:NÜL F{+3}5/1 G5/2:AR G5/1:ZU E5/1"},
 {"n":"F5/.5:EDİ G5/.5 F5/1 E5/1:YOR D5/1 "+RUN.format(":ES",":Kİ")},
 {"n":"A4/1:HA B4/1 C#5/.5:Lİ D5/.5 C5/.5 D5/.5 C5/.5 D5/.5 C5/.5 D5/.5 C5/1:Nİ E5/1"},
 {"post":":|","n":RUN.format(":VAY","")+" A4/4:VAY"}
]}

# ---- No 61 Halay (Ankara Postası)
H1="A4/1 A4/2 B4/1 C5/2 D5/1 E5/1"; H2="C5/1 D5/1 B4/1 C5/1 A4/1 B4/1 G4/2"; H3="B4/1 C5/1 D5/1 B4/1 D5/1 C5/2 A4/1"
H4="B4/2 C5/1 A4/1 C5/1 B4/2 A4/1"; H5="A4/4 A4/2 z/2"
p61={"no":61,"baslik":"Halay (Ankara Postası)","yore":"","kimden":"Binali Selman","derleyen":"Ahmet Yamacı","derlemeTarihi":"","notayaAlan":"Ahmet Yamacı","inceleme":"26.9.1977","usul":"2/4",
"meter":"2/4","vurus":4,"tempo":100,"karar":"A4","donanim":["B{-2}"],
"lines":[[0,1,2],[3,4,5,6],[7,8,9],[10,11],[12,13,14],[15,16]],
"measures":[
 {"n":H1},{"n":H2},{"n":H3},{"n":H4},{"post":":|","n":H5},
 {"n":"A4/3 A4/1 A4/2 E5/2"},{"n":"E5/1 E5/1 E5/2 E5/1 A4/1 A4/2"},{"n":"E5/2 E5/1 D5/1 G5/1 E5/2 C5/1"},
 {"n":"D5/2 E5/1 C5/1 E5/1 D5/2 B4/1"},{"n":"C5/2 D5/1 B4/1 D5/1 C5/2 A4/1"},{"n":H4},{"post":"||","n":H5},
 {"pre":"|:","n":H1},{"n":H2},{"n":H3},{"n":H4},{"post":":|","n":H5}
]}
# ---- No 98 Gayda
G1="D5/1 E5/2 E5/1 E5/2 E5/1 D5/1 E5/1 D5/1 C5/1 B4/1 A4/2 G4/2"; G2="G4/1 C5/1 B4/1 A4/1 B4/1 C5/1 D5/1 E5/1 "
G3="A5/4 E5/3 D5/1 E5/1 D5/1 C5/1 B4/1 A4/2 G4/2"
p98={"no":98,"baslik":"Gayda","yore":"Bergama","kimden":"","derleyen":"M. Sarısözen","derlemeTarihi":"","notayaAlan":"M. Sarısözen","inceleme":"27.9.1977","usul":"4/4",
"meter":"4/4","vurus":4,"tempo":100,"karar":"A4","donanim":["B{-2}"],
"lines":[[0,1],[2,3],[4,5],[6,7]],
"measures":[{"n":G1},{"n":G2+"D5/8"},{"n":G1},{"n":G2+"A4/8"},{"n":G3},{"n":G2+"D5/8"},{"n":G3},{"post":"|]","n":G2+"A4/8"}]}

# ---- No 10
def L(pat, *syl):
    """Kalıptaki {0},{1}... yerlerine heceleri koyar (boşsa hiçbir şey)."""
    return pat.format(*[(":"+s if s else "") for s in syl] + [""]*8)
P1="z/2 E5/1{0} E5/1{1} E5/1{2} E5/2{3} G5/1"
P2="D5/.5{0} E5/.5 D5/.5 C5/.5 D5/2 C5/.5{1} D5/.5 B4/.5 C5/.5 A4/2"
P3="C5/1{0} C5/1{1} B4/2 B4/1{2} A4/3{3}"
P4="A4/3{0} A4/1 A4/1 A4/1 A4/2"
Q1="z/2 F#5/1{0} G5/1{1} A5/1{2} A5/3{3}"
Q2="A5/1.5{0} C6/.5 Bn5/1 A5/1 G5/.5{1} F#5/.5 G5/1 F5/2"
Q4="E5/1{0} F5/1 E5/1 D5/1 E5/1 C5/1 D5/1 Bn4/1"
Q5="C5/1{0} C5/3{1} C5/1 C5/1 C5/2"
V1a="C5/1 B4/.5 B4/.5 B4/1 A4/1 B4/1 A4/1 A4/2"
V2a="E5/1 E5/.5 E5/.5 E5/.5 E5/.5 D5/1 E5/1.5 C5/.5 D5/1 Bn4/1"; V2b="C5/3 C5/1 C5/1 C5/1 C5/2"
p10={"no":10,"baslik":"Devrent Deresine Duman Bürüdü","yore":"Denizli","kimden":"Süleyman Uğur","derleyen":"TRT İstanbul Radyosu THM Müdürlüğü","derlemeTarihi":"1968","notayaAlan":"Nida Tüfekçi","inceleme":"7.6.1970","usul":"2/4",
"meter":"2/4","vurus":4,"tempo":46,"karar":"A4","donanim":["B{-3}"],
"lines":[[0,1,2,3],[4,5,6,7],[8,9,10,11,12],[13,14,15,16],[17,18,19,20],[21,22,23],[24,25,26,27],[28,29,30],[31,32,33]],
"sira":[0,1,2,3,0,1,2,3, 4,5,6,7,8,9,10, 4,5,6,7,8,11,12, 13,14,15,16,13,14,15,16, 17,18,19,20,21,22,23, 17,18,19,20,21,24,25, 26,27,28,29,30,31,32,33, 0,1,2,3],
"sozluk":[{"k":"Çıvgın","a":"rüzgâr ve karla karışık yağan yağmur"},{"k":"Tülü maya","a":"kızgın deve"}],
"measures":[
 {"pre":"|:","n":L(P1)},{"n":L(P2)},{"n":L(P3)},{"post":":|","n":L(P4)},
 {"pre":"|:","n":L(Q1,"DEV;DEV","RENT;RENT","DE;DE","RE;RE")},{"n":L(Q2,"Sİ;Sİ","NE;NE")},
 {"n":"A5/1:DU;ÇIV A5/3:MAN;GIN G5/1:BÜ;LA G5/1:RÜ;RES F#5/1 G5/1"},{"n":L(Q4,"DÜ;Tİ")},
 {"n":L(Q5,"O;O","FOF;FOF")},{"pre":"[1","n":V1a},{"post":":|","n":L(P4)},{"pre":"[2","n":V2a},{"post":"||","n":V2b},
 {"pre":"|:","n":L(P1,"YE;E","Dİ;Lİ","DE;Mİ","VE;KO")},{"n":L(P2,"Yİ;LU","LEN;MU")},{"n":L(P3,"MU;POY","SAM;RAZ","YÜ;LAR","RÜ;KES")},{"post":":|","n":L(P4,"DÜ;Tİ")},
 {"pre":"|:","n":L(Q1,"MU;FE","SA;LE","MIN;ĞİN","Cİ;BİZ")},{"n":L(Q2,"ĞE;LE","Rİ;RE")},
 {"n":"A5/1:MOS;BÖY A5/1:MO; A5/1:ROL;LE A5/1:DU; G5/1:ÇÜ;Mİ G5/1 F#5/1:RÜ;KAS G5/1"},{"n":L(Q4,"DÜ;TI")},
 {"n":L(Q5,"O;O","FOF;FOF")},{"pre":"[1","n":V1a},{"post":":|","n":L(P4)},{"pre":"[2","n":V2a},{"post":"||","n":V2b},
 {"n":L(P1,"AĞ;DEV","LA;RENT","SI;DE","NAĞ;RE")},{"n":L(P2,"LA;LE","SIN;Rİ")},
 {"n":L(P3,"A;DAR","NAM;GEL","AĞ;Dİ","LA;BA")},{"n":L(P4,"SIN;NA")},{"n":L(P1,"TÜ;VA","LÜ;DE","MA;Sİ","YA;ZÖ")},
 {"n":L(P2,"LA;LÜM","RI;LER")},{"n":L(P3,"DU;ZOR","DU;GEL","BAĞ;Dİ","LA;BA")},{"post":"||","n":L(P4,"SIN;NA")}
]}

# ---- No 13
A1="B4/1 C5/1 D5/1 C5/1 C5/2 C5/2"; A2="C5/2 C5/1 B4/1 B4/2 B4/2"; A3="B4/2 B4/1 A4/1 A4/2 A4/2"; A4g="A4/2 G4/1 G4/1 G4/2 G4/2"; A4a="A4/2 A4/1 A4/1 A4/2 A4/2"
def v13(s): return s
N1="B4/1{0} C5/1 D5/2{1} D5/1 B4/1 C5/1 A4/1"; N2="C5/1{0} D5/1 B4/4{1} A4/2"; N3="B4/2{0} A4/6{1}"; N4="A4/2{0} A4/1{1} G4/1 G4/1 G4/1 G4/2"
NB3=R("NE",3); BG3=R("BAĞ",3); DY3=R("DUY",3); DU3=R("DU",3); BN3=R("BAN",3); CI3=R("CI",3)
p13={"no":13,"baslik":"Seherde Bir Bağa Girdim","yore":"Erzincan / Tercan","kimden":"Aşık İsmail Daimi","derleyen":"Nida Tüfekçi","derlemeTarihi":"13.10.1969","notayaAlan":"Nida Tüfekçi","inceleme":"7.6.1970","usul":"2/4",
"meter":"2/4","vurus":4,"tempo":104,"karar":"A4","donanim":["B{-2}"],
"lines":[[i,i+1,i+2,i+3] for i in range(0,48,4)],
"sozluk":[{"k":"Bağbancı","a":"bağcı"},{"k":"Not","a":"Türkü boğmalı olarak tarama tezene ile özel bir biçimde çalınır."}],
"measures":[
 {"n":A1},{"n":A2},{"n":A3},{"n":A4g},{"n":A1},{"n":A2},{"n":A3},{"post":":|","n":A4a},
 {"pre":"|:","n":"C5/2 D5/1 C5/1 C5/2 E5/1 D5/1"},{"n":"D5/2 D5/1 C5/1 C5/2 C5/1 B4/1"},{"n":"B4/2 D5/1 C5/1 C5/2 E5/1 D5/1"},{"n":"D5/2 D5/1 C5/1 C5/2 C5/1 B4/1"},
 {"n":"B4/2 C5/1 B4/1 B4/2 D5/1 C5/1"},{"n":"C5/2 C5/1 B4/1 B4/2 B4/1 A4/1"},{"n":"A4/2 B4/1 A4/1 A4/2 C5/1 B4/1"},{"post":":|","n":"B4/2 B4/1 A4/1 A4/2 A4/2"},
 {"pre":"|:","n":A1},{"n":A2},{"n":A3},{"n":A4g},{"n":A1},{"n":A2},{"n":A3},{"post":":|","n":A4a},
 {"n":"A4/2:SE;BA;SE D5/6:HER;ĞIN;HE"},{"n":"D5/2:DE;KA;RİN D5/6:BİR;PU;BÜL"},{"n":"D5/2:BA;SU;BÜ D5/6:ĞA;NU;LÜ"},{"n":"D5/2:GİR;AÇ;ÖT A4/4:DİM;DIM;DÜ z/2"},
 {"n":"D5/2:SE;BA;SE E5/6:HER;ĞIN;HE"},{"n":"F5/1:DE;KA;RİN G5/1 E5/2:BİR;PU;BÜL D5/4"},{"n":"D5/2:BA;SU;BÜ D5/6:ĞA;NU;LÜ"},{"n":"D5/2:GİR;AÇ;ÖT A4/4:DİM;DIM;DÜ z/2"},
 {"n":L(N1,"NE;SA;ÖT","BAĞ;YIN;DÜ")},{"n":L(N2,"DUY;Kİ;DE","DU;CEN;MU")},{"n":L(N3,"NE;NE;RA","BAĞ;TE;DA")},{"n":L(N4,"BAN;DÜŞ;YET","CI;DÜM;Dİ")},
 {"n":L(N1,"EL;YÂ;TES","SUN;Rİ;LİM")},{"n":L(N2,"DUM;LE;AB","GÜL;TEN;DAL")},{"n":L(N3,"LE;HA;YÜ","RİN;BU;KÜN")},{"n":L(N4,"DER;LUŞ;TUT","DİM;TUM;DU")},
 {"n":"B4/1:%s C5/1 D5/1:%s C5/1 D5/1 B4/1 C5/1 A4/1" % (NB3,BG3)},{"n":L(N2,DY3,DU3)},{"n":L(N3,NB3,BG3)},{"n":L(N4,BN3,CI3)},
 {"n":"G4/2:%s C5/4:%s B4/2" % (NB3,BG3)},{"n":L(N2,DY3,DU3)},{"n":L(N3,NB3,BG3)},{"post":"|]","n":"A4/2:%s A4/6:%s" % (BN3,CI3)}
]}

# ---- No 14
S14="G4/4 G4/2 , C5/4 G4/4 C5/6"
p14={"no":14,"baslik":"Altun Hızmav Mülâyim","yore":"Kerkük","kimden":"Abdurrahman Kızılay","derleyen":"Nida Tüfekçi","derlemeTarihi":"11.2.1970","notayaAlan":"Nida Tüfekçi","inceleme":"7.6.1970","usul":"10/8",
"meter":"10/8","vurus":2,"tempo":190,"karar":"C5","metronom":{"10/8":[6,4,4,6]},
"lines":[[0,1,2],[3,4,5],[6,7,8],[9,10],[11,12],[13,14],[15,16],[17,18],[19,20],[21,22]],
"sozluk":[{"k":"Altun","a":"altın"},{"k":"Mülâyim","a":"yumuşak, uygun, yavaşça"},{"k":"Lâl","a":"konuşamayan, dilsiz, suskun"},{"k":"Irağ","a":"ırak, uzak"},{"k":"Hızmav (hızma)","a":"buruna takılan süs halkası"},{"k":"Tomak","a":"kazma, yer kazmaya yarayan aygıt"},{"k":"Şâd olmak","a":"mutlu olmak, sevinmek"}],
"measures":[
 {"n":S14},{"n":S14},{"n":"z/4 G5/2 G5/2 F5/2 , G5/2 F5/2 , G5/2 F5/2 E5/2"},
 {"n":"F5/2 E5/2 , F5/2 F5/2 E5/2 , F5/2 E5/2 , F5/2 E5/2 D5/2"},{"n":"D5/4 D5/2 , E5/4 D5/4 , E5/2 D5/2 C5/2"},{"n":"C5/4 , D5/2 C5/2 B4/2 , C5/4 C5/4 z/2"},
 {"n":S14},{"n":S14},
 {"n":"z/4 F5/2:AL;AL;AL G5/2:TUN;TUN;TUN F5/2 , G5/2:HIZ;HIZ;HIZ F5/2 , G5/1:MAV;MAV;MAV F5/1 F5/1 F5/1 F5/1 E5/1"},
 {"n":"F5/4 , F5/1:MÜ;İN;TO G5/1 F5/2:LÂ;Cİ;MA E5/2 , F5/2:YİM;Dİ;ĞA E5/2 F5/1 E5/1 D5/1 E5/1 D5/2"},
 {"n":"D5/2 , z/2 , D5/2:SE;GÖM;YA , E5/4:Nİ;LE;NA D5/4:HAK;YİN;ŞIP , D5/1:TAN;NA;AL E5/1 C5/1 D5/1 C5/1 D5/1"},
 {"post":"||","n":"C5/4 , D5/2:Dİ;RİN;YA C5/1:LE;Cİ;NA D5/1 B4/1 D5/1 , C5/4~:YİM;Dİ;ĞA C5/6"},
 {"pre":"|:","n":S14},
 {"n":"z/4 G5/2:YAZ;ME;GÜ G5/2:GÜ;NİM;ZEL F5/2 , G5/1:NÜ;LÂL;GEL F5/1 F5/1 E5/1 , F5/1 E5/1 F5/1 E5/1 , F5/1 E5/1"},
 {"n":"F5/2 , z/2 , F5/1:TEM;OL;GÖ G5/1 F5/2:MUZ;MUŞ;RÜ E5/2 , F5/2:DA;Dİ;ŞE E5/2 , F5/1:;LİM;LİM E5/1 D5/1 E5/1 D5/2"},
 {"n":"D5/2 , z/2 , D5/2:SEN;NE;MEN , E5/4:TER;DE;Gİ , D5/2:LE;Dİ;DE D5/1:MEN;YÂR;REM E5/1 , C5/1 D5/1 C5/1 D5/1 , C5/1 D5/1"},
 {"post":":|","n":"C5/2 , z/2 , D5/2:Sİ;İN;İ C5/1:LE;Cİ;RA D5/1 B4/1 D5/1 , C5/4~:YİM;Dİ;ĞA C5/6"},
 {"pre":"|:","n":S14},{"n":S14},
 {"n":"z/4 G5/2:GÜN G5/2:GÖR F5/2 , G5/1:DÜM F5/1 F5/1 E5/1 , F5/1 E5/1 F5/1 E5/1 , F5/1 E5/1"},
 {"n":"F5/2 , z/2 , G5/1:GÜN F5/1 G5/3:LER E5/1 , F5/2:GÖR E5/2 , F5/1:DÜM E5/1 D5/1 E5/1 D5/2"},
 {"n":"D5/2 , z/2 , D5/2:SE , E5/4:Nİ D5/4:GÖR , D5/1:DÜM E5/1 C5/1 E5/1 , C5/1 D5/1"},
 {"post":":|","n":"C5/2 , z/2 , D5/2:ŞÂ C5/1:DOL D5/1 B4/1 D5/1 , C5/4~:DUM C5/6"}
]}

# ---- No 15
X1="z/4 G4/2{0} C5/1{1} B4/1 C5/2 , B4/2{2} C5/2 , D5/4{3} C5/2"
X2="D5/4{0} C5/2 , D5/2{1} C5/2 , D5/4{2} , C5/1{3} B4/1 C5/2 z/2"
X3="D5/4{0} C5/2 , D5/2{1} C5/2 , D5/2{2} E5/2 , D5/2{3} C5/2 B4/2"
def H15(n,s=""): return L(n+"/6{0} "+n+"/4 "+n+"/4 "+n+"/6", s)
Y5="B4/2{0} C5/2 , D5/4{1} C5/2 , D5/4{2} , C5/1{3} B4/1 C5/2 B4/2"
Y7="A4/4{0} , C5/1{1} D5/1 C5/1 D5/1 B4/2 , C5/2{2} D5/2 , B4/4{3} A4/2"
Z9="z/4 C5/2{0} , C5/4{1} D5/4{2} E5/6{3}"
Z10="E5/4{0} D5/2 , E5/2{1} D5/2 , E5/4{2} , D5/2{3} C5/4"
Z11="Eb5/4{0} D5/2 , E5/2{1} D5/2 , E5/4{2} , E5/2{3} D5/1 E5/1 C5/2"
Z13="D5/4{0} C5/2 , D5/2{1} C5/2 , D5/2{2} E5/2 , D5/2{3} C5/1 C5/1 B4/2"
DDL="Dİ;DER;LER"; ANM=R("A",3); NAM3=R("NAM",3); VZ=R("VÜZ",3)
p15={"no":15,"baslik":"Düngürcüler Geldi Sıra Sıra Dizildi","yore":"Erzurum","kimden":"Muharrem Akkuş","derleyen":"Muharrem Akkuş","derlemeTarihi":"8.3.1970","notayaAlan":"Muharrem Akkuş","inceleme":"7.6.1970","usul":"10/8",
"meter":"10/8","vurus":2,"tempo":200,"karar":"A4","donanim":["B{-2}"],"metronom":{"10/8":[6,4,4,6]},
"lines":[[i,i+1,i+2] for i in range(0,36,3)],
"sozluk":[{"k":"Düngür","a":"dünür"},{"k":"Gen","a":"geniş"},{"k":"Çegil","a":"çakıl, taş yığını"},{"k":"Yitmek","a":"kaybolmak"},{"k":"Medek","a":"dişi manda, inek"},{"k":"Terek","a":"raf"}],
"measures":[
 {"pre":"|:","n":L(X1)},{"n":L(X2)},{"n":L(X3)},{"n":H15("C5")},{"n":L(Y5)},{"n":H15("B4")},{"n":L(Y7)},{"post":":|","n":H15("A4")},
 {"pre":"|:","n":L(Z9,"DÜN;ÇE;E","GÜR;Gİ;Lİ","CÜ;LE;Mİ","LER;TAŞ;AT")},{"n":L(Z10,"GEL;AT;TI","Dİ;MA;ĞIM","SI;A;A","RA;NAM;NAM")},
 {"n":L(Z11,"SI;BA;AS","RA;TAR;MA","Dİ;DA;TE","ZİL;Gİ;REK")},{"n":H15("D5",DDL)},{"n":L(Z13,"SI;BA;AS","RA;TAR;MA","Dİ;DA;TE","ZİL;Gİ;REK")},{"post":":|","n":H15("C5",DDL)},
 {"pre":"|:","n":L(X1,"AL;U;BE","TUN;ZA;LİM","TA;ĞA;YAS","Sİ;GIZ;LA")},{"n":L(X2,"ÇİN;VER;DI","DE;ME;ĞIM",ANM,NAM3)},{"n":L(X3,"Gİ;Yİ;YÜ","NA;TER;CE","ME;DE;Dİ","ZİL;Gİ;REK")},{"n":H15("C5",DDL)},
 {"n":L(Y5,"A;Yİ;YÜ","NAM;TER;CE","E;DE;Dİ","ZİL;Gİ;REK")},{"n":H15("B4",DDL)},{"n":L(Y7,"A;Yİ;A","NAM;TER;NAM","E;DE;Dİ","ZİL;Gİ;REK")},{"post":":|","n":H15("A4",DDL)},
 {"pre":"|:","n":L(Z9,"AL;A;A","NI;NA;HIR","MI;YI;DA","ZA;BA;İ")},{"n":L(Z10,"BÖY;BA;Nİ","LE;YI;LER",ANM,NAM3)},
 {"n":L(Z11,"YA;A;ÇİF","ZI;TAR;TE","YA;DA;ME","ZIL;Gİ;DEK")},{"n":H15("D5","DI;DER;LER")},{"n":L(Z13,"A;A;ÇİF","NAM;TAR;TE","YA;DA;ME","ZIL;Gİ;DEK")},{"post":":|","n":H15("C5","DI;DER;LER")},
 {"pre":"|:","n":L(X1,"İŞ;İŞ;BEN","TE;TE;GİT","BEN;BEN;TİK","Gİ;Gİ;TEN")},{"n":L(X2,"DE;DE;SON","RİM;RİM;RA",ANM,NAM3)},{"n":L(X3,"ŞEN;ŞEN;GEN",R("OL",3),R("SUN",3),R("E",3))},{"n":H15("C5",VZ)},
 {"n":L(Y5,"ŞEN;ŞEN;GEN",R("OL",3),R("SUN",3),R("E",3))},{"n":H15("B4",VZ)},{"n":L(Y7,"ŞEN;ŞEN;GEN",R("OL",3),R("SU",3),R("NE",3))},{"post":":|","n":H15("A4",VZ)}
]}
# ---- No 11
SZ11="A4/2 A4/1 A4/1~ A4/1 A4/1 A4/2 A4/2 A4/1 A4/1~ A4/1 A4/1 A4/2"
G1_11="A4/2 E5/1 E5/1 E5/2 E5/2 E5/2 E5/1 D5/1~ D5/1 D5/1 D5/2"
G2_11="C5/.5 B4/.5 C5/.5 D5/.5 D5/2 D5/1 C5/1 D5/1 C5/1 D5/2 D5/1 D5/1 C5/1 B4/1 A4/2"
G4_11="A4/2 A4/1 A4/1 C5/1 B4/1 C5/1 B4/1 B4/2 B4/1 A4/1~ A4/1 A4/1 A4/2"
p11={"no":11,"baslik":"El Vurup Yâremi İncitme Tabip","yore":"Tokat / Zile","kimden":"Sadık Doğanay","derleyen":"Ali Ekber Çiçek","derlemeTarihi":"16.1.1970","notayaAlan":"Nida Tüfekçi","inceleme":"7.6.1970","usul":"4/4",
"meter":"4/4","vurus":4,"tempo":104,"karar":"A4","donanim":["B{-2}"],
"lines":[[i,i+1] for i in range(0,42,2)]+[[42]],
"sozluk":[{"k":"Fâni","a":"ölümlü"},{"k":"Hicrân","a":"keder, acı"},{"k":"Virâne","a":"yıkılmış, terkedilmiş yer"},{"k":"Tahmül (tahammül)","a":"dayanma, direnme gücü"},{"k":"Geşt ü güzâr etmek","a":"gezmek, dolaşmak"},{"k":"Pervane","a":"fırıldak, çark, döngü"}],
"measures":[
 {"n":G1_11},{"post":":|","n":G2_11},
 {"pre":"|:","n":"A4/2 A4/2 C5/1 B4/1 C5/1 B4/1 C5/2 C5/1 B4/1 B4/2 B4/1 A4/1"},{"n":G4_11},
 {"n":"A4/2 A4/1 A4/1 D5/2 C5/2 B4/2 B4/1 A4/1~ A4/1 A4/1 A4/2"},{"post":":|","n":SZ11},
 {"n":"G5/2:EL;DERT A5/2:VU;EH A5/2:RUP;Lİ A5/2:YÂ;O A5/4:RE;LAN A5/1:Mİ;LAR F#5/1 G5/1 F5/1"},
 {"n":"G5/2:İN;DER A5/3:CİT;MA G5/1 Bn5/1:ME;NA A5/1 A5/4:TA;GE A5/3:BİP;LİR z/1"},
 {"n":"F#5/1:İN;DER G5/1 A5/3:CİT;MA G5/1 Bn5/1:ME;NA A5/1 A5/4:TA;GE A5/1:BİP;LİR F5/1 G5/2"},
 {"n":"G5/1 F#5/1 G5/1 F5/1 G5/1 F5/1 G5/1 F5/1 G5/1 F5/1 G5/1 F5/1 G5/1 F5/1 G5/2"},
 {"n":"F#5/1.5 G5/.5 A5/1 A5/1 A5/1 G5/1 A5/2 A5/1 G5/1 A5/2 A5/1 G5/1 A5/2"},
 {"n":"G5/1 F#5/1 G5/1 A4/1 G5/1 F5/1 G5/1 A4/1 G5/1 F5/1 G5/1 A4/1 G5/1 F5/1 G5/1 A4/1"},
 {"n":"F#5/1.5 G5/.5 A5/1 A5/1 A5/1 G5/1 A5/1 A4/1 A5/1 G5/1 A5/1 A4/1 A5/1 G5/1 A5/1 A4/1"},
 {"n":"A4/4 z/2 A4/2 A4/4 z/2 A4/2"},
 {"n":"F#5/1:BİL;EL G5/1 A5/2:MEM;BET A5/1:SI;DE A5/3:HAT;A A5/3:BUL;RA F5/1 G5/2~:MAZ;YAN G5/2"},
 {"n":"G5/2:HİC;DER G5/3:RÂ;MA F#5/1 G5/1:NE;NIN F5/1 G5/2:LER;BU G5/.5 A5/.5 F5/1 G5/3:VAR;LUR z/1"},
 {"n":"F#5/2:DERT;SA F5/1:VU;DIK F5/1~:RUP;DER F5/2 F5/1:DA;Kİ E5/1 F5/3:YÂ;KİM E5/1 E5/3:REM;DE z/1"},
 {"n":"E5/2:EY;NE E5/4:LER;VAR E5/.5:SİN;KİM Fn5/.5 D5/1 E5/3:DER;Bİ D5/1 D5/3:MAN;LİR z/1"},
 {"n":"C5/2:HER;GEŞ D5/2:CAN;TÜ D5/1:KA;GÜ C5/1 D5/1:BÛL;ZÂR C5/1 D5/4:ET;ET C5/1:MEZ;DİM B4/1 A4/2"},
 {"n":"A4/2:Vİ;EL C5/2:RÂ;DE C5/1 B4/1 C5/1:NE;NE B4/1 C5/3:LER;LER B4/1 B4/3:VAR;VAR z/1"},
 {"n":"B4/2:Vİ;EL B4/2~:RÂ;DE B4/1 A4/1 A4/2:NE;NE B4/3:LER;LER A4/1 A4/3:VAR;VAR z/1"},
 {"n":"A4/2:Vİ;EL A4/2:RÂ;DE D5/1 B4/1 C5/2:NE;NE B4/3:LER;LER A4/1 A4/4:VAR;VAR"},
 {"n":SZ11},
 {"n":"D5/2:DERT;SA E5/1:VU;DIK E5/1~:RUP;DER E5/2 E5/1:DA;Kİ D5/1 E5/3:YÂ;KİM D5/1 D5/3:REM;DE z/1"},
 {"n":"C5/2:EY;NE D5/2:LER;VAR D5/1 C5/1 D5/1:SİN;KİM C5/1 D5/3:DER;Bİ B4/1 C5/3:MAN;LİR z/1"},
 {"n":"C5/2:HER;GEŞ C5/2:CAN;TÜ C5/2:TAH;GÜ C5/1:MÜL;ZAR B4/1 C5/3:ET;ET B4/1 B4/3:MEZ;DİM z/1"},
 {"n":"B4/2:Vİ;EL B4/4:RÂ;DE B4/1:NE;NE A4/1 B4/3:LER;LER A4/1 A4/4:VAR;VAR"},
 {"n":"A4/2:Vİ;EL A4/2:RÂ;DE D5/1 B4/1 C5/1:NE;NE B4/1 B4/3:LER;LER A4/1 A4/3:VAR;VAR z/1"},
 {"n":SZ11},
 {"pre":"|:","n":G1_11},{"post":":|","n":G2_11},
 {"n":"A4/2 A4/2 C5/1 B4/1 C5/1 B4/1 C5/2 C5/1 B4/1~ B4/2 B4/1 A4/1"},{"n":G4_11},
 {"n":"A4/2 A4/2 D5/2 C5/2 B4/2 B4/1 A4/1~ A4/1 A4/1 A4/2"},{"n":SZ11},
 {"n":"D5/2:VAY;VAY E5/4:DÜN;DÜN E5/2:YA;YA E5/3:DÜN;DÜN D5/1 D5/3:YA;YA z/1"},
 {"n":"E5/.5:FÂ;FÂ D5/1.5 D5/2~:Nİ;Nİ D5/2 D5/1:SİN;SİN C5/1 D5/4:DÜN;DÜN C5/1:YA;YA B4/1 A4/2"},
 {"n":"A4/2:VAY;VAY E5/4:DÜN;DÜN E5/1:YA;YA D5/1 E5/3:DÜN;DÜN D5/1 D5/3:YA;YA z/1"},
 {"n":"E5/.5:YA;YA D5/1.5 D5/2~:LAN;LAN D5/2 D5/1:SIN;SIN C5/1 D5/3:DÜN;DÜN B4/1 C5/3:YA;YA z/1"},
 {"n":"C5/2:CA;AŞK C5/1:Nİ;İ C5/1~:LE;LE C5/1 B4/1 C5/1:CÂ;PER B4/1 C5/3:NA;VA B4/1 B4/4:NI;NE"},
 {"n":"B4/2:A;DÖ B4/2~:LAN;NER B4/1 A4/1 B4/1:SIN;SİN A4/1 B4/3:DÜN;DÜN A4/1 A4/4:YA;YA"},
 {"n":"A4/2:A;YA A4/2:LAN;LAN D5/1 B4/1 C5/1:SIN;SIN B4/1 B4/3:DÜN;DÜN A4/1 A4/4:YA;YA"},
 {"post":"|]","n":SZ11}
]}

# ---- No 12
K1="D5/1{0} En5/1 , F5/4{1} , E5/2 , Eb5/2{2} D5/2 , E5/2{3} D5/2 C5/2"
K2="D5/6{0} , E5/2{1} , G5/3{2} F#5/1 , E5/1 D5/1 C5/1 B4/1 D5/2"
K3="C5/4{0} , C5/4 , B4/2 C5/2 , D5/2 z/4"
K4="B4/3{0} A4/1 , B4/2 C5/2{1} , B4/2{2} A4/2 , C5/2 A4/2 A4/2{3}"
K5="A4/4{0} , A4/4 , A4/4 , A4/2 A4/2 A4/2"
VB="D5/3:VAY A5/1 , G5/1:BE F#5/1 G5/1:Yİ F5/1 , E5/1:ME D5/1 C5/.5 B4/.5 C5/1 , D5/1:DA En5/1 C5/2 C5/1:LIM B4/1"
YA="B4/2:YÂ , A4/4 , A4/2:RA , A4/4:MAN , C5/2 B4/2 A4/2"
YB="B4/2:YÂ , A4/4 , A4/2:RA , A4/4:MAN , A4/2 A4/2 A4/2"
def D12(a,b,c,d,son): return "A4/3:%s G4/1 , F#4/2 G4/2:%s , A4/4:%s , %s"%(a,b,c,son%d)
INIS=" , G5/1:%s F#5/1 G5/1 A5/1 , F5/2%s E5/2 D5/2"
NAK=[{"pre":"|:","n":L(K1,"KA;GER","ÇA;DAN","LIM;DA","ZÜL;BEN")},{"n":L(K2,"FÜ;LER","Sİ;Sİ","YA;YA")},{"n":L(K3,"HIM;HIM")},
     {"n":L(K4,"YÂ;YÂ","RA;RA","MA;MA","NA;NA")},{"post":":|","n":L(K5,"MAN;MAN")}]
p12={"no":12,"baslik":"Merdivenden İnerken","yore":"Bursa / Söğüt","kimden":"","derleyen":"Osman Özdenkçi","derlemeTarihi":"1955","notayaAlan":"Osman Özdenkçi","inceleme":"7.6.1970","usul":"9/8",
"meter":"9/8","vurus":2,"tempo":160,"karar":"A4","donanim":["B{-2}","Eb"],"metronom":{"9/8":[4,4,4,6]},
"lines":[[i,i+1] for i in range(0,56,2)]+[[56]],
"sira":list(range(5))*2+list(range(5,26))+list(range(26,31))*2+list(range(5))*2+list(range(31,39))+list(range(39,44))*2+list(range(44,52))+list(range(52,57))*2,
"sozluk":[{"k":"Not","a":"İkinci kıtaya geçerken baştaki saz bölümü yeniden çalınır."}],
"measures":[
 {"pre":"|:","n":L(K1)},{"n":L(K2)},{"n":L(K3)},{"n":L(K4)},{"post":":|","n":L(K5)},
 {"n":"z/2 C5/4:MER , C5/1:Dİ B4/1 , B4/3:VEN A4/1 , A4/2:DEN z/4"},
 {"n":"G5/2:İ , G5/4~:NER , G5/2"+INIS%("KEN","")},{"n":VB},{"n":YA},
 {"n":D12("MER","Dİ","VEN","DEN","A4/4:%s z/2")},
 {"n":"G5/2:İ , G5/4~:NER , G5/2"+INIS%("KEN","")},{"n":VB},{"n":YB},
 {"n":L(K1,"A","YA","ĞI","MA")},{"n":L(K2,"DOL","DU","Dİ")},{"n":L(K3,"KEN")},
 {"n":L(K4,"YÂ","RA","MA","NA")},{"n":L(K5,"MAN")},
 {"n":"z/2 C5/4:AY , C5/1:RI B4/1 , B4/3:LIK A4/1 , A4/2:TIR z/4"},
 {"n":"G5/2:BE , G5/4~:LİM , G5/2"+INIS%("BÜ",":KEN")},{"n":VB},{"n":YA},
 {"n":D12("AY","RI","LIK","TIR","A4/4:%s z/2")},
 {"n":"G5/2:BE , G5/4~:LİM , G5/2"+INIS%("BÜ",":KEN")},{"n":VB},{"n":YB}]+NAK+[
 {"n":"z/2 C5/4:MER , C5/1:Dİ B4/1 , B4/2:VEN A4/2 , A4/6:YÜK"},
 {"n":"G5/4:SEK , G5/4:ÇI"+INIS%("KIL",":MAZ")},{"n":VB},{"n":YA},
 {"n":D12("MER","Dİ","VEN","YÜK","A4/6:%s")},
 {"n":"G5/4:SEK , G5/4:ÇI"+INIS%("KIL",":MAZ")},{"n":VB},{"n":YB},
 {"pre":"|:","n":L(K1,"AL","ÇAK","TAN","YE")},{"n":L(K2,"RE","BA","KIL")},{"n":L(K3,"MAZ")},
 {"n":L(K4,"YÂ","RA","MA","NA")},{"post":":|","n":L(K5,"MAN")},
 {"n":"z/2 C5/4:GÜC , C5/1:ÇÜ B4/1 , B4/2:CÜK A4/2 , A4/2:SÜN z/4"},
 {"n":"G5/2:KAH , G5/4:RIN , G5/2:ÇE"+INIS%("KİL",":MEZ")},{"n":VB},{"n":YA},
 {"n":D12("GÜC","ÇÜ","CÜK","SÜN","A4/4:%s z/2")},
 {"n":"G5/2:KAH , G5/4:RIN , G5/2:ÇE"+INIS%("KİL",":MEZ")},{"n":VB},{"n":YB}]+[dict(m) for m in NAK]}
# ---- No 106 Fidayda (Hüdayda): türkü, ardından oyun kısmı. "%" ile yazılmış ölçüler açık yazıldı.
F_A1="G4/3 A4/1 B{-2}4/1 C5/1 D5/2 C5/4 Bb4/1 A4/1 G4/2"
F_A2="A4/3 B{-2}4/1 C5/2 D5/2 C5/4 Bb4/1 A4/1 G4/1 A4/1"
F_A3="F4/4 E4/1.5 D4/.5 E4/2 F4/4 E4/1.5 D4/.5 E4/1.5 D4/.5"
F_A4="D4/6 D4/2 z/2 D4/2 z/2 D4/2"
F_A6="A4/2 A4/1 B{-2}4/1 C5/2 D5/2 C5/1 E5/1 D5/1 C5/1 Bb4/1 A4/1 G4/1 A4/1"
F_B1="z/2 G4/1 F4/1 G4/1 F4/1 G4/2 z/2 F4/2 z/2 E4/2"
F_B3="z/2 F4/2 z/2 E4/2 z/2 D4/2 z/2 D4/2"
F_B4="z/2 E4/2 z/2 F4/2 z/2 E4/2 z/2 E4/2"
F_G="G4/3 A4/1 B4/1 C5/1 D5/2 D5/4 D5/2 D5/2"
F_S1="z/2 A4/2 z/2 A4/2 z/2 A4/2 z/2 A4/2"
F_S3="z/2 A4/2 z/2 A4/2 A4/2 B4/1 C5/1 A4/2 G4/2"
F_S4="G4/1 F4/1 G4/2 A4/2 G4/2 A4/2 B4/1 C5/1 A4/2 G4/2"
F_S7="G4/1 F4/1 G4/2 A4/2 G4/2 G4/1 F4/1 G4/2 F4/2 E4/2"
F_S9="F4/4 E4/1 D4/1 E4/2 D4/6 D4/2"
F_H="z/2 F5/1 F5/1 z/2 E5/1 E5/1 z/2 D5/1 D5/1 z/2 D5/1 D5/1"
F_IN="E4/.5 F4/.5 E4/.5 F4/.5 E4/1 "
def _bolum(): return [{"pre":"|:","n":F_B1},{"n":F_B1},{"n":F_B3},{"n":F_B4},{"n":F_B3},{"n":F_B4},{"post":":|","n":F_B3}]
_r=lambda a,b: list(range(a-1,b))   # 1'den sayan ölçü numaraları
p106={"no":106,"baslik":"Fidayda (Hüdayda)","yore":"Ankara","kimden":"Sadık Ergun, Bayram Aracı","derleyen":"Nida Tüfekçi","derlemeTarihi":"1964","notayaAlan":"Nida Tüfekçi","inceleme":"28.1.1973","usul":"4/4",
"meter":"4/4","vurus":4,"tempo":100,"karar":"D4","donanim":["Bb","E{-4}"],
"lines":[[i-1 for i in l] for l in [[1,2],[3,4,5],[6,7,8],[9,10,11,12],[13,14,15],[16,17,18],[19,20,21],[22,23],[24,25],[26,27,28],
  [29,30,31],[32,33,34],[35,36,37],[38,39],[40,41],[42,43],[44,45],[46,47],[48,49,50],[51,52,53,54],[55,56,57],
  [58,59,60],[61,62,63],[64,65],[66,67,68,69],[70,71,72],[73,74,75],[76,77,78,79],[80,81,82],[83,84,85],[86,87],[88,89],[90,91]]],
# türkü: giriş, röprizle iki kıta; sonra oyun kısmı, röprizle "Son"a kadar
"sira":_r(1,8)+(_r(9,15)*2+_r(16,28)+_r(29,30)*2+_r(31,57))*2
      +_r(58,65)+_r(66,72)*2+_r(73,82)+_r(83,85)*2+_r(86,87)*2+_r(88,91)+_r(58,65),
"sozluk":[{"k":"2. kıta","a":"Aman dama çıkma başaçık / Haydi dama çıkma başaçık / Arpalar gara gılçık / Aman arpalar gara gılçık / Eğer gönlün var ise / Aman eğer gönlün var ise / Gey galuçu yola çık / Aman gey galuçu yola çık"},
          {"k":"Oyun kısmı","a":"Türküden sonra 58. ölçüden başlar; kağıtta \"bir kaç defa\" yazan bölüm burada iki kez çalınır."}],
"measures":[
 {"n":F_A1},{"n":F_A2},{"n":F_A3},{"n":F_A4},{"n":F_A1},{"n":F_A6},{"n":F_A3},{"post":"||","n":F_A4}]+_bolum()+[
 {"n":F_G},
 {"n":"C5/1:A C5/1:MAN D5/2 D5/2:BUL D5/2:GU D5/4:RU (F#5)G5/4:KAY"},
 {"n":"G5/1:NA F#5/1 E5/2 E5/1:DIR D5/3 D5/6:LAR z/2"},
 {"n":"C5/1:HAY D5/1 D5/2:Dİ D5/2:BUL D5/2:GU D5/4:RU (F#5)G5/4:KAY"},
 {"n":"G5/1:NA F#5/1 E5/2 E5/1:DIR D5/3 D5/4:LAR G4/1:_ A4/1:_ B4/1:_ C5/1:_"},
 {"n":"D5/4:_ C5/2:SE D5/2:Rİ D5/2:NE D5/4:YA A4/2:YI"},
 {"n":"A4/2:LA B4/2:DIR C5/2 D5/2 C5/1:LA E5/1 D5/1 C5/1 B4/1 A4/1 G4/1 F4/1:RI"},
 {"n":"A4/1:A B4/2:MAN A4/1 A4/2:SE G4/2:Rİ G4/2:NE G4/1:YA F4/1 F4/.5 G4/.5 F4/.5 G4/.5 E4/2:YI"},
 {"n":"F4/2:LA G4/1:DI F4/1 "+F_IN+"D4/1:RI D4/6:LAR z/2"},
 {"n":"F4/1 G4/1 A4/1 G4/1 A4/2 G4/2 z/2 F4/2 z/2 E4/2"},
 {"n":"F4/1 G4/1 A4/1 G4/1 A4/2 G4/2 z/2 F4/2 z/2 E4/2"},
 {"n":"F4/1 G4/1 A4/1 G4/1 A4/2 G4/2 z/2 F4/2 z/2 E4/2"},
 {"n":"z/2 B4/2 A4/2 G4/2 z/2 B4/2 A4/2 G4/2"},
 {"pre":"|:","n":"z/2 B4/2 A4/2 G4/2 z/2 F4/2 z/2 E4/2"},{"post":":|","n":F_B3},
 {"n":F_G},
 {"n":"z/4 C5/2:BİZ D5/2:DE D5/4:A (F#5)G5/4:DET"},
 {"n":"G5/1:BÖY F#5/1 E5/2 E5/.5:LE F5/.5 E5/.5 F5/.5 E5/1 D5/1 D5/6:DİR z/2"},
 {"n":"G5/1:A G5/3:MAN G5/2:BİZ G5/2:DE G5/2:A G5/1:DET F#5/1 E5/1 D5/1 E5/2"},
 {"n":"F5/3:BÖ E5/1:YÜ E5/.5:LE F5/.5 E5/.5 F5/.5 E5/1 D5/1 D5/4:DİR G4/1:_ A4/1:_ B4/1:_ C5/1:_"},
 {"n":"D5/4:_ C5/2:GÜ D5/2:ZE D5/2:Lİ D5/4:AĞ A4/2"},
 {"n":"A4/2:LA B4/2:DIR C5/2 D5/2 C5/1:LA E5/1 D5/1 C5/1 B4/1 A4/1 G4/1 F4/1:RI"},
 {"n":"A4/1:A B4/2:MA A4/1:NI A4/2:ÇİR G4/2:Kİ G4/2:Nİ G4/1:SÖY F4/1 F4/.5 G4/.5 F4/.5 G4/.5 E4/2"},
 {"n":"F4/2:LE G4/1:DİR F4/1 "+F_IN+"D4/1 D4/6:LER z/2"},
 {"n":"A4/1:Fİ A4/3:DAY A4/2:DA A4/1:DA G4/1 G4/1:AN F4/2 G4/1:KA F4/2:RA E4/2:LIM"},
 {"n":"F4/2:Fİ G4/1:DAY F4/1 "+F_IN+"D4/1:YI D4/6:DA z/2"},
 {"n":"A4/2:BEŞ A4/2:YÜZ A4/2:AL A4/1:TIN G4/1 G4/1:YE G4/1:Dİ F4/1 G4/1:Rİ F4/2:DİM E4/2"},
 {"n":"F4/2:Bİ G4/1:RA F4/1 "+F_IN+"D4/1:YI D4/6:DA z/2"},
 {"n":"A4/4:GİT A4/2:Tİ G4/2:DE G4/1:GEL F4/2 G4/1 F4/2:ME E4/2:Dİ"},
 {"n":"F4/2:NE G4/1:FAY F4/1 "+F_IN+"D4/1:YI D4/2:DA E4/2 F4/2 G4/2"},
 {"n":"A4/2:BA A4/2:ŞI A4/2:NI G4/2:DA G4/2:YE F4/1:SİN G4/1 F4/.5 G4/.5 F4/.5 G4/.5 E4/2"},
 {"n":"F4/2:BU G4/1:SEV F4/1 "+F_IN+"D4/1 D4/6:DA z/2"},
 {"n":F_S1},{"n":F_S1},{"n":F_S3},
 {"n":F_S4},{"n":F_S4},{"n":"A4/2 B4/2 C5/2 D5/2 C5/2 B4/1 C5/1 A4/2 G4/2"},{"n":"A4/2 B4/2 C5/2 D5/2 C5/2 B4/1 C5/1 A4/2 G4/2"},
 {"n":F_S7},{"n":F_S7},{"post":"||","n":F_S9},
 # oyun kısmı
 {"n":F_A1},{"n":F_A2},{"n":F_A3},{"n":F_A4},{"n":F_A1},{"n":F_A6},{"n":F_A3},{"post":"||","n":F_A4}]+_bolum()+[
 {"n":F_S1},{"n":F_S1},{"n":F_S3},
 {"n":F_S4},{"n":F_S4},{"n":"A4/2 B{-2}4/2 C5/2 D5/2 C5/2 B4/1 C5/1 A4/2 G4/2"},{"n":"A4/2 B{-2}4/2 C5/2 D5/2 C5/2 B4/1 C5/1 A4/2 G4/2"},
 {"n":F_S7},{"n":F_S7},{"n":F_S9},
 {"pre":"|:","n":"z/2 G5/1 F5/1 G5/1 F5/1 G5/2 z/2 F5/1 F5/1 z/2 E5/1 E5/1"},{"n":"z/2 G5/1 F5/1 G5/1 F5/1 G5/2 z/2 F5/1 F5/1 z/2 E5/1 E5/1"},{"post":":|","n":F_H},
 {"pre":"|:","n":"z/2 A5/1 A5/1 z/2 G5/1 G5/1 z/2 F5/1 F5/1 z/2 E5/1 E5/1"},{"post":":|","n":F_H},
 {"n":"C6/2 D6/1 C6/1 Bb5/1 A5/1 G5/2 z/2 F5/1 F5/1 z/2 E5/1 E5/1"},{"n":F_H},
 {"n":"C5/1 E5/1 D5/1 C5/1 B4/1 A4/1 G4/2 z/2 F4/1 F4/1 z/2 E4/2"},{"post":"|]","n":F_B3}
]}
YENI=[p10,p11,p12,p13,p14,p15,p106]



p1["metronom"]={"7/8":[6,4,4]}; p7["metronom"]={"9/8":[6,4,4,4]}; p9["metronom"]={"9/8":[6,4,4,4]}; p6["metronom"]={"20/8":[4,6,6,4,4,6,4,6]}
# ölçü toplamı denetimi
import re
MAKAM=json.load(open('tools/makam.json',encoding='utf-8'))  # makamsal dizi, kaynak: Repertükül
for p in [p1,p2,p3,p4,p5,p6,p7,p8,p9,p61,p98]+YENI:
    if str(p['no']) in MAKAM: p['makam']=MAKAM[str(p['no'])]
    a,b=map(int,p['meter'].split('/')); want=a*16/b
    for i,m in enumerate(p['measures']):
        if 'meter' in m:
            a,b=map(int,m['meter'].split('/')); want=a*16/b
        tot=0
        for t in m['n'].split():
            if t==',': continue
            x=re.match(r'^(?:\([^)]+\))?(?:z|[A-G](?:#|b|n|\{[+-]?\d+\})?\d)/([\d.]+)(t)?',t); assert x,t
            tot+=float(x.group(1))*(2/3 if x.group(2) else 1)
        if abs(tot-want)>1e-6: print('HATA',p['no'],'ölçü',i+1,tot,want)
    open(f"eserler/{p['no']}.json",'w',encoding='utf-8').write(dump(p))
print('ok')

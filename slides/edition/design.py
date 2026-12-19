"""Édition illustrée du fichier PowerPoint validé. Source conservée."""
from pathlib import Path
import json,re,io,sys,zipfile,xml.etree.ElementTree as ET
from html import escape as esc
D=Path(__file__).resolve().parent
P=D.parents[1]
B=P/'slides/build/edition'
B.mkdir(exist_ok=True,parents=True)
Z=zipfile.ZipFile(P/'deliverables/soumission_finale/Kawkab_Assurances_Soumission_Final.pptx')
spec=json.loads((P/'slides/deck_content.json').read_text(encoding='utf-8-sig'))['slides']
sys.path.insert(0,str(P/'slides'))
from link_chart_workbooks import cache,cell_values
def get(k):return Z.read(k).decode('utf8')
changes={}
navy='102B53';blue='124CC2';teal='00786F';slate='435B74';red='B43133';orange='AE500E';white='FFFFFF';purple='6143AB';ink='172F4C'
mint='D9F4EC';ice='EAF2FF';gold='FFE89D';peach='FFD3A0';pink='FFB6AE';cloud='F2F6FC'
def u(x):return round(x*12700)
def fill(c):return f'<a:solidFill><a:srgbClr val="{c}"/></a:solidFill>'
def xy(x,y,w,h):return f'<a:off x="{u(x)}" y="{u(y)}"/><a:ext cx="{u(w)}" cy="{u(h)}"/>'
def run(t,size,col,b=False,italic=False):
 return f'<a:r><a:rPr lang="fr-FR" sz="{round(size*100)}" b="{int(b)}" i="{int(italic)}">{fill(col)}<a:latin typeface="Arial"/></a:rPr><a:t>{esc(str(t))}</a:t></a:r>'
def body(t,sz,c,b,al,anchor='ctr',i=False):
 p=''.join(f'<a:p><a:pPr algn="{al}"><a:spcBef><a:spcPts val="0"/></a:spcBef><a:spcAft><a:spcPts val="0"/></a:spcAft><a:buNone/></a:pPr>'+run(j,sz,c,b,i)+'</a:p>' for j in str(t).split('\n'))
 return f'<a:bodyPr wrap="square" lIns="0" tIns="0" rIns="0" bIns="0" anchor="{anchor}"><a:noAutofit/></a:bodyPr><a:lstStyle/>'+p
def text(x,y,w,h,t,sz=18,c=ink,b=False,al='l',name='Texte',i=False,anchor='ctr'):
 id=len(parts)+10
 ph={'Titre':'<p:ph type="title" idx="10"/>','Sous-titre':'<p:ph type="subTitle" idx="11"/>'}.get(name,'') if n>1 else ''
 content=body(t,sz,c,b,al,anchor,i)
 if name=='Numéro':
  content=content.replace('<a:r>','<a:fld id="{970430FA-6046-4326-99B0-A4F16B86F0D9}" type="slidenum">').replace('</a:r>','</a:fld>')
 parts.append(f'<p:sp><p:nvSpPr><p:cNvPr id="{id}" name="{name} {id}"/><p:cNvSpPr txBox="1"/><p:nvPr>{ph}</p:nvPr></p:nvSpPr><p:spPr><a:xfrm>{xy(x,y,w,h)}</a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/><a:ln><a:noFill/></a:ln></p:spPr><p:txBody>{content}</p:txBody></p:sp>')
def link(target,kind):
 rid='rId'+str(90+len(rels))
 rels.append(f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/{kind}" Target="{target}"/>')
 return rid
def pic(name,x,y,w,h,filename,crop=(0,0,0,0)):
 id=len(parts)+10;rid=link('../media/'+filename,'image');l,t,r,b=crop
 parts.append(f'<p:pic><p:nvPicPr><p:cNvPr id="{id}" name="{name}" descr="{name}"/><p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr/></p:nvPicPr><p:blipFill><a:blip r:embed="{rid}"/><a:srcRect l="{l}" t="{t}" r="{r}" b="{b}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill><p:spPr><a:xfrm>{xy(x,y,w,h)}</a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:ln><a:noFill/></a:ln></p:spPr></p:pic>')
def art(q,x,y,s):
 pic(['Casablanca et protection des données','Déclaration d’un sinistre automobile','Contrôle d’un paiement','Vérification des sauvegardes'][q],x,y,s,s,'illustrations.png',[(0,0,50000,50000),(50000,0,0,50000),(0,50000,50000,0),(50000,50000,0,0)][q])
def frame(x,y,w,h,name,typ,content):
 id=len(parts)+10
 parts.append(f'<p:graphicFrame><p:nvGraphicFramePr><p:cNvPr id="{id}" name="{name}"/><p:cNvGraphicFramePr/><p:nvPr/></p:nvGraphicFramePr><p:xfrm>{xy(x,y,w,h)}</p:xfrm><a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/{typ}">{content}</a:graphicData></a:graphic></p:graphicFrame>')
def table(x,y,widths,heights,rows,sz=16,center=(),style=None,head=navy,hs=None):
 grid=''.join(f'<a:gridCol w="{u(a)}"/>' for a in widths)
 if isinstance(heights,(int,float)):heights=[heights]*len(rows)
 assert len(rows)==len(heights)
 trs=''
 for r,row in enumerate(rows):
  assert len(row)==len(widths),(n,row)
  cells=''
  for j,t in enumerate(row):
   bg,fg,b,s,align=(head,white,True,hs or sz,'ctr' if j in center else 'l') if r==0 else (cloud if r%2 else 'FFFFFF',ink,j==0,sz,'ctr' if j in center else 'l')
   if style:bg,fg,b,s,align=style(r,j,t,bg,fg,b,s,align)
   margin=2 if align=='ctr' else 9
   lines=''.join(f'<a:ln{side} w="12700">{fill(white)}<a:prstDash val="solid"/></a:ln{side}>' for side in ['L','R','T','B'])
   cells+=f'<a:tc><a:txBody>{body(t,s,fg,b,align)}</a:txBody><a:tcPr marL="{u(margin)}" marR="{u(margin)}" marT="0" marB="0" anchor="ctr">{lines}{fill(bg)}</a:tcPr></a:tc>'
  trs+=f'<a:tr h="{u(heights[r])}">{cells}</a:tr>'
 frame(x,y,sum(widths),sum(heights),'Tableau '+str(n),'table',f'<a:tbl><a:tblPr firstRow="0" bandRow="0"/><a:tblGrid>{grid}</a:tblGrid>{trs}</a:tbl>')
def intro(topic,title,sub,sz=29):
 global accent
 accent=blue if n<=5 else teal if n<=10 else purple if n<=13 else blue if n<=17 else teal
 text(44,19,870,18,topic.upper(),12,accent,True,name='Section')
 text(43,42,880,42,title,sz,navy,True,name='Titre')
 text(44,87,877,42,sub,16.5,slate,name='Sous-titre',anchor='t')
def point(x,y,w,title,desc,color=blue,sz=19,fs=16):
 text(x,y,w,29,title,sz,color,True)
 text(x,y+34,w,62,desc,fs,ink,anchor='t')
def endline(t,c=teal,s=16):text(44,445,874,43,t,s,c,True)
def save():
 if n!=1:
  text(44,498,830,29,foot,10,slate if n!=22 else 'C8D8F3',i=True,name='Source')
  text(878,498,38,29,str(n),11,navy if n!=22 else white,True,'r','Numéro')
 key=f'ppt/slides/slide{n}.xml';orig=get(key)
 start=orig[:orig.index('</p:grpSpPr>')+len('</p:grpSpPr>')]
 start=re.sub(r'<p:bg>.*?</p:bg>','',start)
 start=start.replace(' showMasterSp="0"','').replace('<p:sld ','<p:sld showMasterSp="0" ').replace('<p:spTree>',f'<p:bg><p:bgPr>{fill(navy if n==22 else white)}<a:effectLst/></p:bgPr></p:bg><p:spTree>')
 changes[key]=start+''.join(parts)+orig[orig.index('</p:spTree>'):]
 rk=f'ppt/slides/_rels/slide{n}.xml.rels'
 changes[rk]=get(rk).replace('</Relationships>',''.join(rels)+'</Relationships>')
def start(num):
 global n,parts,rels,foot
 n=num;parts=[];rels=[];foot=spec[n-1]['source_footer']
def book(vals,source):
 base=zipfile.ZipFile(io.BytesIO(Z.read('ppt/embeddings/Microsoft_Excel_Worksheet.xlsx')))
 data=io.BytesIO();strings=[];rr=''
 for r,row in enumerate(vals+[[],['Source',source]],1):
  cc=''
  for col,v in enumerate(row):
   addr=chr(65+col)+str(r)
   if isinstance(v,str):
    strings.append(v);cc+=f'<c r="{addr}" s="1" t="s"><v>{len(strings)-1}</v></c>'
   else:cc+=f'<c r="{addr}" s="1"><v>{v}</v></c>'
  rr+=f'<row r="{r}">{cc}</row>'
 ss='<sst xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" count="%d" uniqueCount="%d">'%(len(strings),len(strings))+''.join('<si><t>'+esc(v)+'</t></si>' for v in strings)+'</sst>'
 sheet=f'<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><dimension ref="A1:{chr(64+len(vals[0]))}{len(vals)+2}"/><sheetViews><sheetView workbookViewId="0"/></sheetViews><cols><col min="1" max="1" width="36" customWidth="1"/><col min="2" max="4" width="32" customWidth="1"/></cols><sheetData>{rr}</sheetData></worksheet>'
 with zipfile.ZipFile(data,'w',zipfile.ZIP_DEFLATED) as out:
  for k in base.namelist():out.writestr(k,{'xl/worksheets/sheet1.xml':sheet,'xl/sharedStrings.xml':ss}.get(k,base.read(k)))
 name,cells=cell_values(data.getvalue());assert name=='Sheet1'
 for r,row in enumerate(vals,1):
  for j,v in enumerate(row):assert cells[chr(65+j)+str(r)]==v
 return data.getvalue()
def chartframe(rid,x,y,w,h):
 frame(x,y,w,h,'Graphique '+str(n),'chart',f'<c:chart xmlns:c="http://schemas.openxmlformats.org/drawingml/2006/chart" r:id="{rid}"/>')
def cfont(size,col=ink,b=False):
 return f'<c:txPr><a:bodyPr/><a:lstStyle/><a:p><a:pPr><a:defRPr sz="{int(size*100)}" b="{int(b)}">{fill(col)}<a:latin typeface="Arial"/></a:defRPr></a:pPr><a:endParaRPr lang="fr-FR"/></a:p></c:txPr>'
def csp(color):return f'<c:spPr>{fill(color) if color else "<a:noFill/>"}<a:ln><a:noFill/></a:ln></c:spPr>'
def graph(idx,x,y,w,h,vals,colors,kind='bar',fmt='0',mx=None,size=14):
 global types
 cats=[r[0] for r in vals[1:]];count=len(cats)
 ring=kind=='ring';vertical=kind=='col';multi=len(vals[0])>2;series=''
 for k in range(len(vals[0])-1):
  col=chr(66+k);v=[r[k+1] for r in vals[1:]]
  s=f'<c:ser><c:idx val="{k}"/><c:order val="{k}"/>'+cache('tx',"'Sheet1'!$%s$1"%col,[vals[0][k+1]],False)+csp(colors[k])
  if not ring:s+='<c:invertIfNegative val="0"/>'
  if not multi:
   for j,color in enumerate(colors):s+=f'<c:dPt><c:idx val="{j}"/>{csp(color)}</c:dPt>'
  s+=cache('cat',"'Sheet1'!$A$2:$A$%d"%(count+1),cats,False)+cache('val',"'Sheet1'!$%s$2:$%s$%d"%(col,col,count+1),v)+'</c:ser>';series+=s
 labels=f'<c:dLbls><c:numFmt formatCode="{fmt}" sourceLinked="0"/>{cfont(size,ink,True)}<c:dLblPos val="outEnd"/><c:showLegendKey val="0"/><c:showVal val="1"/><c:showCatName val="0"/><c:showSerName val="0"/><c:showPercent val="0"/></c:dLbls>'
 if ring:plot=f'<c:doughnutChart><c:varyColors val="1"/>{series}<c:firstSliceAng val="270"/><c:holeSize val="67"/></c:doughnutChart>'
 else:
  plot=f'<c:barChart><c:barDir val="{kind}"/><c:grouping val="clustered"/><c:varyColors val="0"/>{series}{labels}<c:gapWidth val="{75 if multi else 58}"/><c:overlap val="0"/><c:axId val="101"/><c:axId val="102"/></c:barChart>'
  ori='minMax' if vertical else 'maxMin'
  plot+=f'<c:catAx><c:axId val="101"/><c:scaling><c:orientation val="{ori}"/></c:scaling><c:delete val="0"/><c:axPos val="{"b" if vertical else "l"}"/><c:majorTickMark val="none"/><c:minorTickMark val="none"/><c:tickLblPos val="low"/>{csp(None)}{cfont(size,navy)}<c:crossAx val="102"/><c:crosses val="autoZero"/><c:auto val="1"/><c:lblAlgn val="ctr"/><c:lblOffset val="100"/><c:tickLblSkip val="1"/></c:catAx>'
  plot+=f'<c:valAx><c:axId val="102"/><c:scaling><c:orientation val="minMax"/><c:max val="{mx}"/><c:min val="0"/></c:scaling><c:delete val="1"/><c:axPos val="{"l" if vertical else "b"}"/><c:tickLblPos val="none"/>{csp(None)}<c:crossAx val="101"/><c:crosses val="autoZero"/><c:crossBetween val="between"/></c:valAx>'
 legend=f'<c:legend><c:legendPos val="b"/><c:overlay val="0"/>{cfont(14)}</c:legend>' if multi else ''
 xml=f'<c:chartSpace xmlns:c="http://schemas.openxmlformats.org/drawingml/2006/chart" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><c:lang val="fr-FR"/><c:chart><c:autoTitleDeleted val="1"/><c:plotArea><c:layout/>{plot}{csp(None)}</c:plotArea>{legend}<c:plotVisOnly val="1"/></c:chart>{csp(None)}<c:externalData r:id="rId3"><c:autoUpdate val="0"/></c:externalData></c:chartSpace>'
 changes[f'ppt/charts/chart{idx}.xml']=xml
 if idx!=1:
  changes[f'ppt/charts/_rels/chart{idx}.xml.rels']=re.sub('<Relationship Id="rId[12]" [^>]+/>','',get('ppt/charts/_rels/chart1.xml.rels')).replace('Microsoft_Excel_Worksheet.xlsx',f'Donnees{idx}.xlsx')
  changes[f'ppt/embeddings/Donnees{idx}.xlsx']=book(vals,foot)
  types=types.replace('</Types>',f'<Override PartName="/ppt/charts/chart{idx}.xml" ContentType="application/vnd.openxmlformats-officedocument.drawingml.chart+xml"/></Types>')
  rid=link(f'../charts/chart{idx}.xml','chart')
 else:rid='rId3'
 chartframe(rid,x,y,w,h)
types=get('[Content_Types].xml').replace('<Default Extension="jpeg"','<Default Extension="png" ContentType="image/png"/><Default Extension="jpeg"')
for fn,src in [('emsi.png','emsi logo.png'),('honoris.png','Honoris logo.png'),('illustrations.png','illustrations.png')]:changes['ppt/media/'+fn]=(D/src).read_bytes()

start(1)
pic('EMSI',41,35,224,61.5,'emsi.png')
pic('Honoris Educational Network',311,35,142,58,'honoris.png',(15400,26300,15400,25100))
art(0,485,38,453)
text(45,146,441,26,'COMITÉ DES RISQUES',15,teal,True)
text(43,182,451,64,'Kawkab Assurances',42,navy,True)
text(44,251,445,98,'Quels risques cyber\ntraiter en priorité ?',35,blue,True)
text(45,402,444,54,'Analyse du 1ᵉʳ décembre 2026\nau 30 novembre 2027',18,ink)
text(45,486,640,24,'Cas pédagogique EMSI  •  Données au 30 novembre 2026  •  19 décembre 2026',12,slate)
save()
start(2)
intro('Synthèse','Cinq des douze risques sont critiques','Le comité doit se prononcer sur sept mesures et sur les moyens qui restent à financer.')
cur=spec[9]['elements'][0]['rows'];tar=spec[17]['elements'][0]['rows']
bands=['Critique','Élevé','Modéré']
counts=lambda rows:[sum(r[-1]==c for r in rows) for c in bands]
assert counts(cur)==[5,7,0] and counts(tar)==[3,8,1]
graph(5,38,134,285,285,[['Niveau actuel','Nombre de scénarios'],['Critique',5],['Élevé',7]],['E95649','FFAC42'],'ring')
text(114,231,134,52,'12',40,navy,True,'ctr')
text(114,284,134,26,'scénarios',16,slate,False,'ctr')
text(337,202,199,43,'5 critiques',24,red,True)
text(337,272,199,43,'7 élevés',24,orange,True)
text(550,148,363,64,'2 120 kMAD',43,blue,True)
text(552,217,364,79,'Sur les 2 200 kMAD disponibles, il resterait 80 kMAD. Un kMAD vaut 1 000 dirhams.',18,ink,anchor='t')
point(552,315,356,'Après les tests', 'Si les mesures fonctionnent, trois risques resteraient critiques.',teal,20,17)
endline('Le comité peut recommander le programme sous conditions. Aucun risque ne peut encore être accepté en procédure ordinaire.',navy)
save()
start(3)
intro('Périmètre','Kawkab doit protéger les dossiers de 1,1 million d’assurés','Au Maroc, 420 intermédiaires et 300 000 utilisateurs de l’application dépendent de ses services.',27)
art(1,575,120,334)
point(44,141,507,'Environ 1 200 déclarations par jour','Les équipes Sinistres gèrent les dossiers et les paiements. L’équipe Antifraude vérifie les pièces.',blue,21,17)
point(44,243,507,'Des canaux liés entre eux','La Distribution gère les contrats et les accès par le portail, l’application et les banques partenaires.',teal,21,17)
point(44,345,507,'Des responsabilités à confirmer','La direction et le Conseil arbitrent. Les équipes techniques, Risques et Conformité instruisent les dossiers.',purple,21,16)
endline('L’étude inclut la fraude informatique. Elle exclut les risques de souscription et de placement.',slate,15)
save()
start(4)
intro('Cadre juridique','Quelles obligations Kawkab doit-elle respecter ?','Les textes sur les données personnelles et les assurances encadrent la sécurité et la reprise.')
table(44,135,[215,427,230],[39,47,47,47,47,47],[['Texte','Ce que Kawkab doit faire','Articles'],['Loi 09-08','Adapter la sécurité aux risques et encadrer les sous-traitants par écrit.','Art. 23, § 1 à 4'],['Loi 09-08','Accomplir les formalités requises et les tenir à jour.','Art. 12, 14–15 et 21–22'],['Loi 09-08','Vérifier les conditions de chaque transfert de données à l’étranger.','Art. 43 et 44'],['Code des assurances','Organiser le contrôle interne et l’audit.','Loi 17-99, art. 239-2'],['Instruction ACAPS','Préparer une reprise sûre et la tester chaque année.','P.IN.05/2023, art. 16']],15.5,head=blue)
endline('Pour la loi 05-20, la directive nationale et le cloud, vérifier d’abord le statut de Kawkab, son rôle et les données concernées.',teal)
save()
start(5)
intro('Méthode de notation','Un impact maximal suffit à rendre un risque critique','La notation proposée combine la probabilité annuelle et le plus grave des six impacts possibles.',28)
table(44,139,[70,176,248],[39]+[39]*5,[['Note','Probabilité sur un an','Perte par événement']]+spec[4]['elements'][0]['rows'],15,(0,1,2),head=blue,hs=14)
text(567,137,350,44,'Score = V × I',28,blue,True)
text(567,193,350,98,'V mesure la vraisemblance. I retient l’impact le plus fort sur les opérations, les finances, la vie privée, l’intégrité, le droit ou la réputation.',15.5,ink,anchor='t')
text(567,303,350,65,'Impact 4  →  au moins élevé\nImpact 5  →  critique',17,red,True)
def legend(r,j,t,bg,fg,b,s,al):return [mint,gold,peach,pink][j],navy,True,s,'ctr'
table(44,398,[218]*4,37,[['1 à 4   Faible','5 à 9   Modéré','10 à 15   Élevé','16 à 25   Critique']],15,style=legend)
endline('Les seuils de score s’appliquent avant les règles d’impact. La confiance dans les preuves se note à part.',slate,15)
save()
start(6)
intro('Services essentiels','Trois services dépendent du même logiciel central','Une panne peut bloquer les déclarations, les paiements et l’émission de contrats en même temps.',28)
table(44,136,[186,247,295,144],[43,61,61,61,61],[['Service','Données à protéger','Autres dépendances','Besoins C / I / D'],['Déclaration','Dossier et justificatifs','Documents, comptes et accès en ligne','3 / 3 / 3'],['Paiement','Bénéficiaire, coordonnées bancaires et ordre de paiement','Droits d’accès et banques qui exécutent le paiement','2 / 3 / 3'],['Émission de contrats','Contrat et garanties','Portail, interfaces bancaires, comptes et éditeur','2 / 3 / 2'],['Consultation','Identité et documents','Application, portail, centre d’appels et cloud','Selon les données']],15.5,(3,),head=teal,hs=15)
endline('C, I et D désignent la confidentialité, l’intégrité et la disponibilité. Les métiers doivent valider ces notes de 1 à 3, où 3 correspond au besoin le plus fort.',slate,15)
save()
start(7)
intro('Contrôles existants','La protection couvre moins bien les serveurs','L’outil de détection couvre 23 points de moins sur les serveurs que sur les postes de travail.')
text(44,149,452,33,'Équipements couverts par l’outil EDR',19,navy,True)
graph(6,38,196,457,180,[['Équipement','Part équipée'],['Postes',0.88],['Serveurs',0.65]],[blue,teal],fmt='0%',mx=1.10,size=17)
text(44,384,450,46,'La présence de l’agent ne suffit pas à prouver son efficacité.',16,slate)
point(536,137,380,'Accès à distance','Le VPN exige une double authentification. La couverture du portail reste à vérifier.',blue,19,16)
point(536,245,380,'Surveillance continue','Le centre de sécurité met 4 h en moyenne à qualifier une alerte. Les journaux du portail et du cloud lui manquent.',teal,19,15.5)
point(536,361,380,'Site de secours à Rabat','La bascule a pris 12 h, avec 1 h de données perdues. Le test excluait le mobile.',purple,19,15.5)
endline('Ces constats ne permettent pas de chiffrer une baisse du risque annuel.',navy)
save()
start(8)
intro('Identification','Douze scénarios peuvent perturber l’assurance','Chaque scénario décrit un événement précis et sa conséquence pour Kawkab ou ses assurés.',28)
names=['Usurpation du compte d’un intermédiaire','Rançongiciel sur le système central','Altération de données via l’accès de l’éditeur','Panne liée à un correctif en retard','Paiement détourné après un changement de RIB','Accès aux données d’une autre banque','Publication accidentelle de dossiers en ligne','Réutilisation de données par un tiers étranger','Saturation de l’application mobile','Fraude au sinistre avec des images truquées','Panne du cloud ou d’un service associé','Compromission des sauvegardes et des accès']
for j,(label,ids,color) in enumerate([('Accès et confidentialité',[1,6,7,8],blue),('Continuité de service',[2,4,9,11,12],teal),('Intégrité et fraude',[3,5,10],purple)]):
 x=44+j*297;text(x,129,285,32,label,18,color,True)
 for k,v in enumerate(ids):
  y=173+53*k;text(x,y,41,43,'R%02d'%v,15,color,True,anchor='t');text(x+43,y,240,49,names[v-1],15.5,ink,anchor='t')
endline('Si la compromission des sauvegardes (R12) prolonge le rançongiciel (R02), la perte ne compte qu’une fois.',navy,15.5)
save()
start(9)
intro('Risque inhérent','Deux mécanismes expliquent les cinq cas critiques','Le risque inhérent décrit ce qui pourrait arriver sans tenir compte des protections en place.',28)
text(44,147,355,56,'3 scénarios',36,red,True)
text(44,207,379,35,'Un impact maximal',21,navy,True)
text(44,254,395,121,'Un rançongiciel (R02), une panne liée aux correctifs (R04) et des copies compromises (R12) peuvent arrêter les services essentiels.',18,ink,anchor='t')
text(44,377,400,35,'3 × 5 = 15, classé critique',19,red,True)
text(495,147,395,56,'2 scénarios',36,red,True)
text(495,207,429,35,'Un score de 16 sur 25',21,navy,True)
text(495,254,412,121,'Les accès entre banques (R06) et l’exposition publique de documents (R07) associent une forte probabilité à un impact grave.',18,ink,anchor='t')
text(495,377,424,35,'4 × 4 = 16, classé critique',19,red,True)
endline('Les sept autres risques sont élevés. Ces estimations restent incertaines, avec un niveau de confiance C.',slate,15.5)
save()
start(10)
intro('Risque actuel','Les accès bancaires et les documents passent en tête','Les contrôles existent, mais les preuves disponibles ne suffisent pas à réduire les notes initiales.',27)
table(44,132,[75,290,105,402],[40,50,50,50,50,50],[['Rang','Risque critique','Score','Preuve attendue'],['1','R06   Accès entre banques','16 / 25','Vérifier qu’une banque ne peut pas lire les dossiers d’une autre.'],['2','R07   Documents exposés','16 / 25','Recenser les espaces de stockage et contrôler les droits de publication.'],['3','R12   Sauvegardes compromises','15 / 25','Restaurer une copie saine avec des comptes indépendants.'],['4','R02   Rançongiciel','15 / 25','Chronométrer la reprise et vérifier les opérations restaurées.'],['5','R04   Correctifs en retard','15 / 25','Confirmer la correction des huit retards sur le système central.']],15,(0,2),head=teal)
endline('Par ordre de priorité, les sept risques élevés sont R01, R05, R08, R03, R11, R09 et R10.',slate,15)
save()
start(11)
intro('Pertes financières','Le modèle prévoit une perte plus forte pour le rançongiciel','Le modèle estime la perte annuelle moyenne de chaque scénario. Un kMAD vaut 1 000 dirhams.',26)
text(44,142,407,50,'Perte moyenne estimée en kMAD par an',17,navy,True)
e=spec[10]['elements'][0]
graph(1,42,189,404,232,[['Catégorie',e['series'][0]['name']]]+[[k,v] for k,v in zip(e['categories'],e['series'][0]['values'])],[blue,teal],'col','0',3200,15)
table(474,150,[218,108,116],[54,65,65,65],[['Hypothèses et calcul','R02\nRançongiciel','R05\nFraude au RIB'],['Perte par événement\n(kMAD)','5 640','42,4'],['Nombre moyen de cas par an','0,455','12,8'],['Perte annuelle moyenne (kMAD)','2 565,3','542,5']],15,(1,2),head=purple,hs=13.5)
endline('Le calcul multiplie la perte par événement par la fréquence annuelle. Les hypothèses restent fragiles et les deux estimations ne se cumulent pas.',slate,15.5)
save()
start(12)
intro('Simulation de Monte-Carlo','Dans 5 % des simulations, la perte dépasse 14 116 kMAD','Ce résultat concerne le rançongiciel. Le modèle simule 200 000 années pour chaque risque.',27)
chartframe('rId3',38,132,479,289)
changes['ppt/charts/chart2.xml']=get('ppt/charts/chart2.xml').replace('P(perte annuelle &gt; x), R02','R02 · Probabilité de dépasser le seuil').replace('007F86',blue).replace('sz="1850"','sz="1500"')
table(533,142,[153,116,114],[50,45,45,45,45],[['Perte annuelle\n(kMAD)','R02\nRançongiciel','R05\nFraude au RIB']]+spec[11]['elements'][1]['rows'],15,(1,2),head=purple,hs=13.5)
text(533,382,385,55,'Pour R02, la perte est nulle dans environ 65 % des années simulées.',15.5,teal,True)
endline('Le 95ᵉ percentile (P95) laisse 5 % des pertes annuelles au-dessus du seuil. Les pertes extrêmes peuvent donc être bien plus élevées.',navy,15.5)
save()

start(13)
intro('Matrice des risques','À score égal, l’impact peut changer la décision','Les notes actuelles et les notes sans protection coïncident. La même matrice représente les deux états.',28)
m=spec[12]['elements'][0]['risks']
rows=[['V / I','1','2','3','4','5']]
for v in range(5,0,-1):
 row=[str(v)]
 for j in range(1,6):
  ids=[k for k,r in m.items() if r['current'][:2]==[v,j]]
  row+=[' '.join(ids[:2])+('\n'+ids[2] if len(ids)>2 else '')]
 rows+=[row]
def matrix(r,j,t,bg,fg,b,s,al):
 if r*j==0:return navy,white,True,15,'ctr'
 a=(6-r)*j
 return pink if j==5 or a>=16 else peach if j==4 or a>=10 else gold if a>=5 else mint,navy,True,13.5,'ctr'
text(44,124,512,26,'Vraisemblance en ligne, impact en colonne',16,navy,True)
table(44,159,[56]+[90]*5,[34]+[44]*5,rows,14,style=matrix)
table(44,426,[126.5]*4,32,[['Faible','Modéré','Élevé','Critique']],14,style=legend)
point(588,146,327,'R02  •  Rançongiciel','Vraisemblance 3 et impact 5 donnent un score de 15. L’impact maximal impose le niveau critique.',red,19,16)
point(588,277,327,'R05  •  Fraude au RIB','Vraisemblance 5 et impact 3 donnent aussi 15. Le risque reste au niveau élevé.',orange,19,16)
text(588,410,327,62,'Pour choisir qui décide, on retient le niveau le plus élevé jugé crédible.',16,navy,True)
save()
start(14)
intro('Priorités de traitement','Que peut-on préparer dès maintenant ?','Le comité peut recommander les premières actions sous conditions (DP1). Le lancement reste à autoriser.')
art(2,604,126,305)
point(44,138,545,'Vérifier les accès aux données','Tester les accès entre banques (R06) et vérifier qui peut publier des dossiers dans le cloud (R07).',blue,19,17)
point(44,239,545,'Protéger la reprise des services','Séparer les comptes, corriger les systèmes et tester les sauvegardes pour R12, R02 et R04.',teal,19,17)
point(44,340,545,'Bloquer les détournements de paiement','Pour R05, rappeler le bénéficiaire et faire valider le changement de RIB par deux personnes distinctes.',purple,19,17)
endline('Avant de lancer les travaux, vérifier la légalité, le périmètre, les ressources et le coût complet.',navy,15.5)
save()
start(15)
intro('Choix du programme','Le plan recommandé privilégie les copies et les accès','Les sept mesures du programme A coûtent 2 120 kMAD la première année. Chaque mesure compte une seule fois.',27)
acts=spec[15]['elements'][0]['actions']
assert sum(a['cost_year_one_kmad'] for a in acts)==2120
names=['Accès et privilèges','Validation des RIB','Correctifs','Accès bancaires','Sécurité du cloud','Sauvegardes','Contrats et tiers']
costs=sorted([(a['id']+'  '+k,a['cost_year_one_kmad']) for a,k in zip(acts,names)],key=lambda z:-z[1])
text(44,131,511,31,'Programme A (PA) en kMAD',18,navy,True)
graph(7,36,168,501,267,[['Mesure','Coût en kMAD']]+[list(a) for a in costs],[blue,blue,teal,teal,teal,teal,teal],mx=645,size=14)
point(566,149,345,'Option B  •  2 020 kMAD','Elle finance l’exercice de crise (M10) en retirant la mesure de sécurité du cloud (M07).',purple,19,16)
point(566,285,345,'Option C  •  2 140 kMAD','Elle renforce la détection et finance l’exercice, mais écarte les correctifs (M04) et la sécurité du cloud (M07).',purple,19,16)
endline('Le programme A conserve les deux mesures. L’exercice complet reste à financer séparément.',navy,15.5)
save()
start(16)
intro('Budget et calendrier','La marge de 80 kMAD ne couvre pas l’exercice complet','Le calendrier démarre après autorisation. Les tests perturbateurs doivent avoir lieu hors des heures d’ouverture.',27)
rows=[['Mesure']+[str(i) for i in range(1,13)]+['kMAD']]
for i,a in enumerate(acts):rows.append([a['id']+'   '+names[i]]+['']*12+[str(a['cost_year_one_kmad'])])
def gantt(r,j,t,bg,fg,b,s,al):
 if not r or j in [0,13]:return bg,fg,b,s,al
 a=acts[r-1];on=a['start_month']<=j<=a['end_month']
 return ([blue,teal,purple,teal,blue,purple,teal][r-1] if on else 'EDF2F9'),ink,False,14,'ctr'
text(44,122,820,28,'Mois de mise en œuvre après le lancement',16,navy,True)
table(44,159,[230]+[47]*12+[78],32,rows,14,range(1,14),gantt,navy)
text(44,422,872,29,'Programme A     2 120 kMAD                 Plafond     2 200 kMAD                 Marge     80 kMAD',16,blue,True)
text(44,457,875,38,'Avec l’exercice M10 à 150 kMAD, le total atteint 2 270 kMAD. Il manque au moins 70 kMAD, hors coûts encore inconnus.',15.5,red,True)
save()
start(17)
intro('Plan de reprise après un rançongiciel','Le dernier test dépasse de 4 h la limite des déclarations','La bascule a pris 12 h pour une limite de 8 h. La perte de données a atteint 1 h pour 30 min tolérées.',26.5)
art(3,624,135,284)
table(44,144,[171,196,191],[54,44,44,44],[['Service','Limites métier\n(arrêt / perte)','Objectifs proposés\n(reprise / perte)'],['Déclarations','8 h / 30 min','6 h / 15 min'],['Paiements','24 h / 1 h','18 h / 30 min'],['Émission','48 h / 4 h','36 h / 2 h']],16,(1,2),head=blue,hs=15)
text(44,347,561,35,'Quand peut-on rouvrir le service ?',19,teal,True)
text(44,387,558,56,'Isoler le système, vérifier les comptes et les sauvegardes, puis rapprocher les opérations avant la reprise progressive.',15.5,ink,anchor='t')
endline('Si l’intégrité des copies ou des comptes reste incertaine, suspendre la reconnexion et alerter la direction, même si le délai est dépassé.',red,15.5)
save()
start(18)
intro('Risque résiduel','Trois risques resteraient critiques après traitement','Cette projection suppose que les sept mesures réussissent les tests à la fin du douzième mois.',28)
text(44,132,468,29,'Nombre de scénarios par niveau de risque',18,navy,True)
graph(8,36,171,475,263,[['Niveau','Actuel','Cible sous conditions']]+[[b,c,t] for b,c,t in zip(bands,counts(cur),counts(tar))],[blue,teal],'col','0',10,14)
point(544,139,371,'Ce qui pourrait changer','Les risques d’accès entre banques (R06) et de publication de documents (R07) passeraient au niveau élevé. R01 deviendrait modéré.',teal,19,16)
point(544,286,371,'Ce qui resterait critique','Le rançongiciel (R02), la panne liée aux correctifs (R04) et la perte des copies sûres (R12) garderaient un impact maximal.',red,19,16)
endline('Les estimations restent de confiance C. Sans preuve d’efficacité, Kawkab doit conserver le niveau de risque actuel.',navy,15.5)
save()
start(19)
intro('Acceptation des risques','Aucun des douze risques ne fait l’objet d’un accord signé','Les deux circuits d’exception proposés dépendent du niveau de risque le plus élevé jugé crédible.',26.5)
table(44,143,[249,293,165,165],[52,76,76],[['Autorité proposée','Risques concernés','Durée maximale','Première revue'],['Conseil\nen cas d’exception licite','10 risques\nR01 à R04, R06 à R09, R11 et R12','30 jours','Sous 7 jours'],['Direction générale\nsur délégation écrite','2 risques\nR05 et R10','90 jours','Sous 30 jours']],16,(2,3),head=teal,hs=15)
text(44,363,865,32,'Avant toute signature',19,blue,True)
text(44,399,865,45,'Nommer le responsable, vérifier son mandat, consulter la conformité et consigner les preuves, les moyens et la date d’expiration.',16.5,ink,anchor='t')
endline('Ces délais partent de la signature. Toute échéance légale plus proche reste prioritaire.',navy,16)
save()
start(20)
intro('Communication de crise','Qui prévenir, et dans quel délai ?','Les délais de 15 et 30 minutes sont des objectifs internes à tester. Les règles externes dépendent du cas.')
text(44,148,355,32,'Au sein de Kawkab',20,navy,True)
text(44,196,151,55,'15 min',33,blue,True)
text(200,190,220,78,'Le centre de sécurité alerte le responsable de la sécurité.',16.5,ink)
text(44,300,151,55,'30 min',33,teal,True)
text(200,294,220,78,'La direction générale réunit la cellule de crise.',16.5,ink)
text(466,148,451,32,'À l’extérieur',20,navy,True)
point(466,192,450,'Assurés et prestataires','Informer les personnes concernées des faits utiles et demander les preuves aux prestataires.',blue,18,16.5)
point(466,299,450,'Autorités compétentes','Communiquer à temps avec l’ACAPS. Vérifier le rôle de Kawkab et le fondement de toute notification à la DGSSI ou à la CNDP.',teal,18,16.5)
endline('Un visa interne ne doit jamais retarder une notification obligatoire. La loi 09-08 consultée ne fixe pas de délai général de 72 h pour une violation.',navy,15)
save()
start(21)
intro('Suivi des risques','Quel signal doit déclencher une action ?','Kawkab suivrait dix indicateurs chaque mois et réexaminerait les risques chaque trimestre. Voici cinq exemples.')
def kri(r,j,t,bg,fg,b,s,al):
 if r and j in (1,2):return ('FFF0CC' if j==1 else 'FFE0DB'),(orange if j==1 else red),True,s,al
 return bg,fg,b,s,al
table(44,133,[300,109,122,341],[41,49,49,49,49,49],[['Indicateur proposé','Alerte','Critique','Action et responsable'],['K01   Correctifs en retard sur le système central','≥ 1','≥ 5','La DSI corrige ou restreint les accès.'],['K03   Fraudes payées par type sur 30 jours','≥ 1','≥ 2','L’équipe Antifraude bloque le mécanisme et enquête.'],['K05   Âge de la dernière copie saine des déclarations','> 15 min','> 30 min','La DSI vérifie la restauration et alerte la direction.'],['K06   Délai de reprise sûre rapporté au maximum toléré','> 75 %','> 100 %','Les métiers et la DSI corrigent puis refont le test.'],['K08   Anomalie d’accès bancaire sans preuve de correction','> 7 jours','> 30 jours','La DSI exige un nouveau test et limite les accès concernés.']],14.5,(1,2),kri,teal,15)
endline('Une donnée absente reste « non mesurée ». En cas d’incident ou de dépassement prévisible, alerter immédiatement les responsables.',navy,15.5)
save()
start(22)
text(45,31,870,26,'DÉCISIONS DU COMITÉ DES RISQUES',14,'83E4D3',True)
text(43,78,882,96,'Préparer le programme sans accepter\nles risques à ce stade',34,white,True,name='Titre')
for j,(label,desc) in enumerate([('01','Recommander les sept mesures pour 2 120 kMAD, sous réserve des validations de lancement.'),('02','Chiffrer les moyens de reprise et financer l’exercice complet. Il manque au moins 70 kMAD pour cet exercice.'),('03','Confirmer les responsables, leurs délégations et les dates de revue.'),('04','Exiger les résultats des tests avant de réévaluer chaque risque et de statuer sur son acceptation.')]):
 y=190+j*62;text(46,y,61,51,label,24,'83E4D3',True)
 text(112,y,800,51,desc,18,white)
text(45,451,865,34,'DP1  Préparation sous conditions                 DP2  Acceptabilité globale non démontrée',16,'FFD188',True)
foot='Kawkab Assurances   •   Données au 30 novembre 2026   •   Questions et réponses, 10 minutes'
save()
for i in range(23,85):
 key=f'ppt/slides/slide{i}.xml'
 accent=blue if i<27 else teal if i<39 else '28588D' if i<47 else '674495' if i<59 else purple if i<67 else blue if i<71 else teal if i<75 else '234975'
 s=get(key).replace('val="173448"',f'val="{accent}"').replace('val="253B49"',f'val="{ink}"').replace('val="F1F5F7"',f'val="{cloud}"')
 for c,v in [('EBA5A0',pink),('FFD1A4',peach),('FFF0BC',gold),('DDEBDD',mint)]:s=s.replace('val="'+c+'"','val="'+v+'"')
 changes[key]=s
for i in (1,3,14,17):
 k=f'ppt/notesSlides/notesSlide{i}.xml'
 note=get(k)
 extra='Illustration originale créée pour ce cas pédagogique.'+(' Logos EMSI et Honoris Educational Network fournis par l’utilisateur.' if i==1 else '')
 mark=note.rfind('</p:txBody>',0,note.find('type="sldNum"') if 'type="sldNum"' in note else len(note))
 for p in re.findall('<p:sp>.*?</p:sp>',note,re.S):
  if 'type="body"' in p:
   note=note.replace(p,p.replace('</p:txBody>','<a:p><a:pPr marL="228600" indent="-228600"><a:buChar char="•"/></a:pPr>'+run(extra,11,'000000')+'</a:p></p:txBody>'))
 changes[k]=note
for i in [9,13]:
 k=f'ppt/notesSlides/notesSlide{i}.xml'
 changes[k]=get(k).replace('Le tableau est un classement ordinal de décision','Le score sert à classer les risques').replace('Les deux matrices identiques découlent de l’absence de réduction centrale démontrée. Elles n’effacent pas la présence des contrôles existants.','Une seule matrice suffit pour les états inhérent et actuel. Les contrôles existent, mais les preuves ne permettent pas encore de réduire les scores.')
changes['[Content_Types].xml']=types
dest=B/'Kawkab_Assurances_Illustre.pptx'
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED) as out:
 for k in dict.fromkeys(Z.namelist()+list(changes)):
  dat=changes[k] if k in changes else Z.read(k)
  if isinstance(dat,str):dat=dat.encode()
  if k.endswith(('.xml','.rels')): ET.fromstring(dat)
  out.writestr(k,dat)
print(dest,dest.stat().st_size)


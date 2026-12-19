"""Diagramas para ambos formatos. Rehacer con python3 img/dibujos.py desde i18n."""
from pathlib import Path
import subprocess
from html import escape
import textwrap
from PIL import ImageFont

out=Path(__file__).resolve().parent
def font(name):
    return subprocess.check_output(['fc-match','-f','%{file}',name],text=True)
hand=font('Comic Neue:style=Bold')
def render(name,w,h,body):
    target=out/(name+'.png')
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><rect width="100%" height="100%" fill="white"/>{body}</svg>'
    subprocess.run(['inkscape','--pipe','-o',str(target),'-w','2400'],input=svg,text=True,check=True)
def text(x,y,t,size=16,color='#161619',anchor='start',face='Comic Neue',bold='bold'):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{face}" font-size="{size}" font-weight="{bold}" fill="{color}">{escape(t)}</text>'
def path(d,fill='none',stroke='black',sw=2,extra=''):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-linejoin="round" stroke-linecap="round" stroke-width="{sw}" {extra}/>'
def dot(x,y,r,c='black'):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
def paragraph(x,y,w,t,sz):
    f=ImageFont.truetype(hand,sz)
    result=''
    for p in t.upper().split('|'):
        line=''
        for word in p.split():
            if f.getlength(line+' '+word)>w and line:
                result+=text(x,y,line,sz)
                y+=sz*1.14
                line=''
            line=(line+' '+word).strip()
        result+=text(x,y,line,sz)
        y+=sz*1.55
    return result,y
def israel(n):
    area=''
    zones=[('M22 3 L89 4 100 63 64 53 38 67 14 38Z','#e9d7ed','Neftalí',57,23),
      ('M14 28 L45 53 7 103Z','#e3ecc5','Aser',24,60),
      ('M10 76 L51 64 51 90 7 96Z','#e3d9f4','Zabulón',30,83),
      ('M7 96 L51 90 51 117 4 118Z','#feefa8','Isacar',28,109),
      ('M4 118 L51 117 52 177 2 177Z','#e2e9c1','Manasés',28,143),
      ('M51 66 L65 48 100 63 106 180 52 177Z','#e2e9c1','Manasés',78,143),
      ('M2 177 L52 177 57 198 2 198Z','#cde6ef','Efraín',28,191),
      ('M2 198 L57 198 59 217 2 217Z','#fed69c','Dan',28,212),
      ('M2 217 L59 217 59 240 2 240Z','#fcf0b0','Benjamín',29,231),
      ('M55 179 L106 180 109 221 57 221Z','#dbd4f1','Gad',83,205),
      ('M57 221 L109 221 Q114 271 92 300 L60 263Z','#ffc5c2','Rubén',86,249),
      ('M2 240 L59 240 Q60 257 78 265 T93 298 Q79 340 50 376 Q-1 318 2 240Z','#ffdcab','Judá',44,285)]
    for d,c,label,x,y in zones:
        area+=path(d,c,'#43434a',1.6)+text(x,y,label.upper(),10,'#161619','middle')
    area+=text(28,155,'OESTE',9,anchor='middle')+text(78,155,'ESTE',9,anchor='middle')
    area+=path('M25 321 a20 20 0 1 0 40 0 a20 20 0 1 0 -40 0','none','black',1.2,'stroke-dasharray="3 3"')+text(45,324,'SIMEÓN',9,anchor='middle')
    area+=path('M60 216 Q48 200 51 244 Q55 274 62 254Z','#b4d4ef','#333',1.3)+dot(64,45,7,'#96c7e3')
    if n==12:
        for y,label,dy in [(250,'Jerusalén',2),(260,'Belén',20)]:
            area+=dot(40,y,3)+path(f'M40 {y} l85 {dy}',sw=1.2)+text(129,y+dy+4,label,12)
    if n==13:area+=dot(83,30,4)+path('M83 30 Q110 25 119 10',sw=2)
    return '<g transform="translate(111 18)">'+area+'</g>'
def person(x,y,woman,n):
    d=dot(0,0,23)+dot(0,0,20.3,'white')
    d+=path('M0 22 Q-7 54 -3 101 M-3 101 l-11 62 M-3 101 l13 62 M0 25 Q10 49 11 92',sw=3)
    if woman:
        d+=path('M-7 -21 Q-3 3 21 3 C27 -13 33 -4 32 9 Q28 24 44 24 C34 11 51 -20 20 -11 Q8 -26 -7 -21','black')
        if n!=16:d+=path('M0 27 L-19 59 -50 45 M-56 55 l15 -26',sw=3.5)+dot(-50,45,5)
        else:d+=path('M0 27 L-31 54 -16 17',sw=3)
        if n in (11,12,13):d+=path('M10 -31 q4 -15 9 -11 Z M24 -23 q9 -11 13 -5Z','#b5e6ff','#333',1.5)
    elif n==3:d+=path('M0 26 L50 110',sw=3)+path('M50 115 v18',sw=1.5,extra='stroke-dasharray="3 5"')+text(39,149,'(AL SUR,',11)+text(39,162,'A EGIPTO)',11)
    else:d+=path('M0 24 Q-14 52 -15 92',sw=3)
    return f'<g transform="translate({x} {y})">{d}</g>'
talk=[
('','Bueno, todos conocemos las 12 zonas erógenas básicas.'),
('','Rubén, Simeón, Leví, Judá, Dan, Neftalí, Gad, Aser, Isacar, Zabulón, José y Benjamín.'),
('¿Ésa es una?',''),
('','Una bastante importante.'),
('','Ésos son los levitas.|No salen en este mapa.|Son del sur, de allá abajo donde está seco.'),
('','Son los que se la pasan diciendo «¡Ay!», «¡Ay, Señor!» y «¡Dios mío!».|Son los sacerdotes.'),
('¿Leví quiere decir cura?','No, es más como «pegado» o «bien amarrado».|Aparte son bien apretados. Siempre preocupados por el largo y las medidas. Y por el ano también. Es todo un rollo.'),
('¿De la chía?','Bueno, no salen aquí pero hay que darles el 10 % de todo lo que comemos o nos hacen de p***.|La neta son un dolor de ch***ada madre.|Perdón, fue el redactor. A veces me cambia mis m***nuscritos.'),
('¿También es cura?','Ah, hablando de allá abajo, José también vive ahí.|No, él era más de «camisa de arcoíris y mucho orgullo».|Era perfecto. Luego luego lo pusieron a cargo de todo allá abajo. Imagínate a un Yafar de arcoíris al que no le interesa la chava.'),
('¿Cuáles dos?','Bueno, a unos 10 de los 12 ya casi nadie los recuerda. Hoy la mayoría nomás ubica dos.|Los obvios. Arriba y abajo, por donde está húmedo.'),
('¿Y los demás?','Pues a Simeón y Rubén por donde estaban no les duró mucho el gusto.|Se los comieron casi enteritos.|Jesús, ¿hace calor aquí o soy yo?'),
('¿Se viene qué?','Bueno y hablando de... Jesús, acá abajo está Bel... ejem... én y Jerusalén. Y el Padre y el Hijo por lo general se vienen... este... por acá, por aquí cerquita.|Pronto.'),
('','Y ése es Neftalí.|Quiere decir «mi lucha».|Larga historia.'),
('','En fin.|Por eso se llama Israel.'),
('...',''),
('¡¿Qué?!','Por lo de... ya sabes...|Dios, hombre...|Luchando toda la noche,|hasta que...|amaneció...')]
def panel(n):
    left,right=talk[n-1]
    body='<rect x="4" y="4" width="410" height="410" fill="#f7f6f4" stroke="black" stroke-width="3"/>'
    body+=text(16,34,str(n)+'.',24)+israel(n)+person(48,224,False,n)
    if left:
        txt,y=paragraph(14,90,92,left,17)
        body+=txt+path(f'M56 {y} q8 12 0 {186-y}')
    if right:
        for sz in range(20,11,-1):
            txt,y=paragraph(234,39,166,right,sz)
            if y<=(245 if n==12 else 307):break
        body+=txt
        Y=max(y+42,234)
        body+=path(f'M299 {y-5} Q298 {Y-43} 318 {Y-24}')
    else:Y=226
    body+=person(340,Y,True,n)
    return '<g clip-path="url(#frame)">'+body+'</g>'
for i in range(4):
    body='<defs><clipPath id="frame"><rect x="0" y="0" width="417" height="414"/></clipPath></defs>'
    for j in range(4):
        body+=f'<g transform="translate({j%2*418} {j//2*418})">'+panel(i*4+j+1)+'</g>'
    render(f'comics/the-twelve-tribes-of-israel-comic-{i+1}',836,836,body)

# El recorrido de Jacob. El oeste queda a la izquierda.
def label(x,y,t,sz=16,c='#343332',bold='normal',anchor='start'):
    return ''.join(text(x,y+i*sz*1.26,line,sz,c,anchor,'DejaVu Sans',bold) for i,line in enumerate(t.split('|')))
sea='#aed7df'
water='#16637f'
purple='#56235f'
green='#216038'
orange='#b74816'
body='<rect width="795" height="730" fill="#f6e8ce"/>'
body+=path('M248 0 C241 89 157 409 0 526 L0 0Z',sea,water,1)
body+=path('M218 202 Q230 79 304 3 L378 0 Q328 141 344 203 T265 497 L166 555 Q239 373 218 202','#e5deb9','none')
body+=path('M413 0 Q390 77 409 116 T399 202 T378 316 T355 470 T272 730 M391 249 Q479 245 534 183 T399 122','none','#65b1c9',3)
body+=path('M390 67 C371 29 444 9 416 78 Q399 109 390 67Z M366 384 Q319 427 308 583 Q321 624 345 556 L338 534 Q361 531 375 411 Q382 380 366 384Z',sea,water,1)
body+=label(40,151,'Mar Mediterráneo',18,water)+label(441,48,'Mar de|Galilea',15,water)+label(436,106,'Río Yaboc',15,water)+label(389,363,'Río Jordán',15,water)+label(382,479,'Mar Muerto',15,water)
body+=label(169,360,'C A N A Á N',24)+label(482,666,'E D O M   ( S E Í R )',22)+dot(302,247,4)+label(290,237,'Siquén|Génesis 33:18-20',14,green,'bold','end')
for d,c,arrow in [('M527 195 Q473 205 405 259',green,'M393 266 l11 -18 9 13Z'),('M540 197 Q606 462 556 552',orange,'M550 566 l-1 -21 16 6Z'),('M530 182 Q485 99 551 53',purple,'M563 44 l-9 19 -9 -12Z')]:
    body+=path(d,'none',c,3.6,'stroke-dasharray="8 8"')+path(arrow,c,c)
for n,(x,y,c,name,info) in enumerate([(535,190,purple,'Cerca de Peniel|(Penuel)','Jacob cruza el Yaboc y se|encuentra con Esaú. El sitio|es aproximado.'),(391,278,green,'Sucot|(Tell Deir Alla)','Adonde sí fue Jacob|en Génesis 33:17. En el valle|del Jordán, al oeste del Yaboc.'),(548,587,orange,'Seír / Edom','Ese mismo día Esaú regresa|rumbo a Seír (Génesis 33:16).|La sierra de Edom queda|mucho más al sur.'),(573,34,purple,'Padán Aram','Antigua casa de Jacob|(Génesis 28:10). Ubicación|aproximada, al norte del|Yaboc, por la región de Aram.')],1):
    y2=36+(n-1)*133
    for px,py in [(x,y),(826,y2)]:
        body+=dot(px,py,16,c)+label(px,py+6,str(n),17,'white','bold','middle')
    body+=label(x+23,y+5,name,16,c,'bold')+label(855,y2+5,name.replace('|',' '),16,c,'bold')+label(855,y2+33,info)
    body+=path(f'M811 {y2+99} h318','none','#ccc5ac',1)
body+=label(822,577,'→  Ruta de Jacob hacia Sucot',17,green,'bold')+label(822,607,'→  Ruta de Esaú hacia Seír',17,orange,'bold')
body+=label(822,649,'Jacob le dice a Esaú que lo alcanza|en Seír. Nada más que se va a Sucot.|Y Esaú sigue muy al sur.',16)
body+=path('M40 665 v9 h240 v-9 M100 668 v6 M160 668 v6 M220 668 v6')+"".join(label(40+i*60,656,k,13,anchor="middle") for i,k in enumerate(["0","25","50","75","100 km"]))
body+=path('M746 54 l10 -33 10 33 -10 -9Z','#333')+label(750,77,'N',16)
render('genesis-33-map',1148,730,body)

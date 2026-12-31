from PIL import Image,ImageColor
import random,json,base64,zipfile
from pathlib import Path
random.seed(67)
data=[
 ('Sigma CEO', 'Mewing since spawn.', 'a', '9350ff 5026ac ffc72f ffe06a', 'HHHHHHHH HHHHHHHH HHHHHHHH HHHHHHHH HKKHHKKH HHHHHHHH HHKHHKHH HHHKKHHH', 'HHKHHKHH HHHKKHHH aaaaaaaa abaaaaba aaaaaaaa aaaaaaaa aaaaaaaa aaaaaaaa abbbbbba abaaaaba bbbbbbbb KKKGGKKK', 'GGG G.. GGG ..G GGG', 'd4beff'),
 ('Roll Model', '99% luck. 1% skill issue.', 'R', 'ef3248 931738 ffffff fffaf1', 'WWWWWWWW WKKWWWWW WKKWWWWW WWWKKWWW WWWKKWWW WWWWWKKW WWWWWKKW WWWWWWWW', 'KKWWWWKK KKWRRWKK KKWRRWKK KKKRRKKK KKKRRKKK KKKRRKKK KKKKKKKK KWKKKKWK KKKKKKKK KKKKKKKK KKKGGKKK KKKKKKKK', 'RRR ..R .R. .R. .R.', 'ffae97'),
 ('67 Goblin', 'Six. Seven. Zero context.', 'a', '94ef30 39ab45 a2f749 92ea41', 'bbHHHHbb HHHHHHHH WWWHHWWW WKKHHKKW HHHHHHHH KHHHHHHK HKKKKKKH bbbPPbbb', 'aaKKKKaa KaaKKaaK KKKKKKKK KKKKKKKK KKKKKKKK KKKKKKKK KKKKKKKK KKKKKKKK KKKKKKKK aKKKKKKa aaaaaaaa KKKKKKKK', 'WWW W.W WWW W.W W.W', 'b4eaff'),
 ('Aura Express', 'Card declined. Aura deducted.', 'K', 'ff407c 9f1852 fff9ed ffffff', 'RWWWWWWW WRWWWWWW WWWWWWWW WRRWWRRW RRRRRRRR WRRRRRRW WWRRRRWW WWWRRWWW', 'KKWWWWKK KWWRRWWK KWRRRRWK KWWRRWWK KWWWWWWK KWWWWWWK KWWWWWWK KWWWWWWK KWWWWRWK KWWWRWRK KWWWWWWK KKKKKKKK', 'RR. R.R RR. R.R RR.', 'ffbddc'),
 ('Cash NPC', 'Net worth $0.00', 'a', '20b878 076047 b6f79d 8ce59e', 'bbbbbbbb bHHHHHHb bHbbHbbb bHHHHHHb bHKKHKKb bHHHHHHb bHHKKHHb bbbbbbbb', 'bbHHHHbb abHbbHba aabbbbaa aaabbaaa aaabbaaa aaabbaaa aaabbaaa aaaaaaaa bbbbbbbb GGGGGGGG GGGGGGGG bbbbbbbb', 'GGG G.G G.G G.G GGG', 'a4edd2'),
 ('Pookie Prime', 'Built different. Cries in creative.', 'a', 'ff77c0 c34389 ffa8cf ffa0c3', 'aHHHHHHa HHHHHHHH HHHHHHHH WKHHHHKW KKaaaaKK HHaKKaHH HHaaaaHH HHHHHHHH', 'aaHHHHaa aKaHHaKa aKaaaaKa aKaaaaKa aaaaaaaa aaaaaaaa aaaaaaaa aaaaaaaa abbbbbba abaaaaba bbbbbbbb KKKKKKKK', 'W.W W.W W.W W.W WWW', 'ffe28a'),
]
parts=[(0,0,32,0,8,8,8),(16,16,16,32,8,12,4),(40,16,40,32,4,12,4),(32,48,48,48,4,12,4),(0,16,0,32,4,12,4),(16,48,0,48,4,12,4)]
def faces(x,y,w,h,d):
 return [(x+d,y+d,w,h),(x+2*d+w,y+d,w,h),(x,y+d,d,h),(x+d+w,y+d,d,h),(x+d,y,w,d),(x+d+w,y,w,d)]
def art(s,x=0,y=0,alpha=255):
 for j,row in enumerate(s.split()):
  for i,c in enumerate(row):
   if c=='.':continue
   assert i+x<wf and j+y<hf,(n,p,s)
   delta=random.randint(-7,7)
   im.putpixel((X+i+x,Y+j+y),tuple(max(0,min(255,v+delta)) for v in ImageColor.getrgb('#'+pal[c]))+(alpha,))
def fill(c):art(' '.join([c*wf]*hf))
def enc(path):return base64.b64encode(Path(path).read_bytes()).decode()
items=[]
for n,(name,joke,sleeve,colors,head,body,logo,bg) in enumerate(data):
 pal=dict(zip('abTHKWRGPDB',colors.split()+'171425 fffaf0 f52a49 ffc42b ff629c 38344b 57eaff'.split()))
 im=Image.new('RGBA',(64,64))
 for p,(x,y,u,v,w,h,d) in enumerate(parts):
  for outer,coords in enumerate([faces(x,y,w,h,d),faces(u,v,w,h,d)]):
   for f,(X,Y,wf,hf) in enumerate(coords):
    if not outer:
     fill('H' if p==0 else sleeve if p<4 else 'K')
     if p==0:
      if f==0:art(head)
      elif n==1:
       for i,j in [[],[(1,1),(5,1),(1,5),(5,5)],[(1,1),(5,5)],[(1,1),(5,1),(3,3),(1,5),(5,5)],[(3,3)],[(1,0),(5,0),(1,3),(5,3),(1,6),(5,6)]][f]:art('KK KK',i,j)
      elif n==4:art('bbbbbbbb b......b b......b b......b b......b b......b b......b bbbbbbbb')
      elif n==3:art('RR..RR RRRRRR .RRRR. ..RR..',1,2)
      elif f in (2,3):art('bb bb',3,5)
     if p==1 and f==0:
      art(body)
      if n==0:art('K. K. KK',3,4)
      if n==2:art('aaa.aaa a.....a aaa..a. a.a..a. aaa..a.',0,3)
      if n==3:art('RR.RR RRRRR .RRR. ..R..',1,4)
      if n==4:art('KKK K.K K.K K.K KKK',2,3)
      if n==5:art('B..B B..B',2,5);art('KKKK',2,8)
     if p==1 and f==1:
      fill('b')
      if n==1:art('WW.WW.WW .W..W..W W..W..W. W..W..W.',0,4)
      elif n==2:art('aaa.aaa a.....a aaa..a. a.a..a. aaa..a.',0,4)
      elif n==4:art('.G...GG. GGG.G..G GG..G..G .GG.G..G GGG.G..G .G...GG.',0,3)
      else:art(logo,2,4)
     if p in (2,3) and f<4:
      art('bbbb GGGG bbbb HHHH',0,8)
      if n in (1,3):art('WWWW RRRR WWWW',0,3)
      if n==4:art('bbbb HHHH bbbb',0,3)
     if p>=4 and f<4:
      art('DDDD KKKK KKKK DDDD DDDD KKKK KKKK DDDD aaaa aWWa WWWW KKKK')
      if n==4:art('aaaa bbbb aaaa GGGG bbbb aaaa bbbb aaaa')
      if n==3 and f==0:art('.RR. RRRR .RR.',0,3)
      if n==5:art('BBBB DDDD BBBB BBBB DDDD BBBB BBBB BBBB')
      if f==p-2:art('aa aa aa aa aa',1,1)
    elif p==0:
     if n==0:
      if f<4:art('G..GG..G GGGGGGGG GRGGBGRG')
      if f==0:art('KKKKKKKK KBK..KBK',0,3,226)
     if n==1 and f==0:art('R......R ........ ........ ........ ........ ........ ........ R......R')
     if n==2 and f==0:art('WWW..WWW WKK..KKW',0,1);art('PP P.',4,6)
     if n==3 and f<4:art('KGGKKGGK',0,0);art('G......G',0,6)
     if n==4:
      if f==0:art('GGG..GGG GBGGGGBG GGG..GGG',0,2,205);art('G',4,6)
      elif f<4:art('GGGGGGGG',0,3)
     if n==5:
      if f==0:art('KKKKKKKK K......K K......K K......K K......K')
      if f in (2,3):art('...KK... ...KK... ..KKKK.. .KBBBBK. .KBWWBK. .KBBBBK. ..KKKK..')
      if f==4:art('KKKKKKKK KKKKKKKK',0,3)
    elif p==1 and f==0:
     if n==0:art('G......G G......G .G....G. ..GGGG.. ..GGGG.. ..GGGG.. ..GKWG.. ..GGGG..')
     if n==1:art('GG.GG.GG .G..G..G G..G..G. G..G..G.',0,5)
     if n==3:art('..K..K.. .KKKKKK. KKKKKKKK .KKKKKK. ...KK... ..KKKK..',0,3)
     if n==4:art('..G.. .GGGG G.G.. .GGG. ..G.G GGGG. ..G..',1,2)
     if n==5:art('PP...PP PWP.PPP PPPPPPP .PPPPP. ..PPP.. ...P...',0,4)
    elif p in (2,3) and f<4:
     if n in (1,3):art('.RW. WKKR RKKW .WR.',0,2)
     else:art('W... ..W. .... .W..',0,2,154)
 path='skins/'+name.lower().replace(' ','-')+'.png'
 im.save(path)
 items.append([name,joke,'#'+bg,path,enc(path)])
# Name, caption, suit, die, pips, accent, highlight, card, effect
auras=[
 ('Lava Lawyer','Sues the floor for being lava.','261522 a91b19 fff592 ff4216 ffe046 ffc3a2','fire'),
 ('Frost Fund','Assets frozen. Literally.','163751 b3f5ff 123a78 12ccff e5ffff a8cbfa','ice'),
 ('Void VP','Put the profits in the void.','181128 240740 eeacff a22bff f05dff cdb0ff','portal'),
 ('Thunder Chad','Charged by the hour.','202337 ffe536 281745 ffd500 fffccc bab6ea','bolt'),
 ('Slime Broker','Liquid assets only.','112e27 87ff21 113626 61ff10 ddff58 a5ebca','drip'),
 ('Glitch Intern','Promoted by a bug.','171627 18152c ffffff 00ffff ff1961 a6dfff','glitch'),
 ('Pink Slip','Fired for excessive rizz.','491439 ff439b fff8fa ff2094 ffbddd f6bada','heart'),
 ('Solar Flex','Owns the sun. Rents a bed.','562710 ffa51b 60210a ff9900 fff88b ffdd91','star'),
 ('Ghost Writer','Left the meeting on read.','162833 e6fff5 12434c 00edbc b9fffc 99d3d4','ghost'),
 ('Blood Moon','Overtime after midnight.','1c101c 290d17 ff324c ff0037 ff8780 f3a3b6','slash'),
 ('Deep End','CEO of underwater basket weaving.','0d2151 1749cf bcfff9 128aff 42ffe9 98d4ff','wave'),
 ('Ender Exec','Teleports out of meetings.','231732 681b89 ffd0fc e341ff 4dffc6 c2b3fc','rune'),
 ('Disco Debt','Negative balance. Positive vibes.','31194b fff2de 220d43 ff2889 42edff f6bcff','rainbow'),
 ('Max Aura','Rolled a seven on a six-sided die.','10111e 0b0c1a fff9be ffc32f ffffe1 ffce8c','crown')]
motifs={
 'fire':'..x. x.xy xyxy yyyx','ice':'x..x .yy. .yy. x..x','portal':'xxx. x.yx x..x .xxx',
 'bolt':'..yy .yx. .xx. y...','drip':'xxxx xy.x .y.x ...y','glitch':'xx.. ..yy .x.. yyy.',
 'heart':'x.x. xyx. .x.. ....','star':'.x.. xyx. .x.. ...y','ghost':'.yy. yyyy y..y x.xx',
 'slash':'...y ..yx .yx. yx..','wave':'..yy .yx. yxx. .xxx','rune':'yxxx ..x. .xy. x...',
 'rainbow':'x..y .x.. y.x. .y.x','crown':'x..x xyyx xxxx .yy.'}
def aura(effect):
 # Frame the die without covering any of the pips.
 if p==0:
  for j in range(8):
   for i in range(8):
    if min(i,j,7-i,7-j)==0 and (i,j) not in dots_on_face:
     if (i+j+k)%5!=0:art('y' if (i+j)%3==0 else 'x',i,j,210)
  if f==4:art(motifs[effect],2,2,145)
 elif f<4 and p>1:
  stamp=motifs[effect]
  if p in (2,3):
   art(stamp,0,0,195)
   art(stamp,0,8,232)
  else:art(stamp,0,7,225)
  edge=0 if p in (2,4) else 3
  art('x . y',edge,4,175)
 elif p==1 and f==1:
  art(motifs[effect],2,3)
  art('x......y .x....y. ..xxxx..',0,8,190)

bosses=[('Mr. One Percent', 'Owns 1% of a dirt block.', '242434 fff9ef d61537 ef2040 ffffff b8dfff', None), ('Double Down', 'Promoted himself twice.', 'ebe9e0 e51c40 fffff5 221c31 ffffff ffbecb', None), ('Tax Evader', 'Offshore chest in the Nether.', '165841 151520 ffd348 ffd348 ffffff aaeed5', None), ('Risk Manager', 'All in on rotten flesh.', '243d76 277df0 ffffff 4ce6ff ffffff ffda98', None), ('Aura Auditor', 'Your aura is overdue.', '732178 eaacf9 481452 ff55a3 ffffff d6c0ff', None), ('Final Boss', 'Six meetings. Zero work.', '852636 ffc337 271720 171321 ffffff ffae92', None)]+auras
dots={1:[(3,3)],2:[(1,1),(5,5)],4:[(1,1),(5,1),(1,5),(5,5)],6:[(x,y) for x in (1,5) for y in (0,3,6)]}
for k in (3,5):dots[k]=dots[k-1]+dots[1]
for k,(name,joke,colors,effect) in enumerate(bosses):
 pal=dict(zip('aHpxy',colors.split()))
 pal.update(W='fffdf6',K='11101b')
 im=Image.new('RGBA',(64,64))
 front,left,top=[(1,3,2),(2,1,3),(3,2,1),(4,1,2),(5,3,1),(6,2,3)][k%6]
 for p,(x,y,u,v,w,h,d) in enumerate(parts):
  for outer,coords in enumerate([faces(x,y,w,h,d),faces(u,v,w,h,d)]):
   for f,(X,Y,wf,hf) in enumerate(coords):
    if p==0:
     points=dots[[front,7-front,left,7-left,top,7-top][f]]
     dots_on_face={(i+di,j+dj) for i,j in points for di in (0,1) for dj in (0,1)}
    if outer:
     if effect:
      aura(effect)
      if effect=='rainbow':
       for j in range(hf):
        for i in range(wf):
         alpha=im.getpixel((X+i,Y+j))[3]
         if alpha:
          pal['r']=['ff256a','ff882b','ffed32','4eff58','00ffff','635cff','ec42ff'][(i+j+p)%7]
          art('r',i,j,alpha)
     elif p==0:art('WW....W. W.......',alpha=80)
     continue
    if p==0:
     fill('H')
     for i,j in points:art('pp pp',i,j)
     continue
    fill('a')
    if f>=4:continue
    if p==1 and f==0:
     art('aWWWWWWa aaWxxWaa aaWxxWaa aaWxxWaa aaaxxaaa aaaxxaaa')
     if k in (1,5):art('xx..xx .xxxx. ..WW.. ..WW.. ..WW..',1,1)
    if p in (2,3):art('WWWW HHHH HHHH',0,9)
    if p>=4:art('KKKK KKKK',0,10)
 path='skins/'+name.lower().replace(' ','-').replace('.','')+'.png'
 im.save(path)
 items.append([name,joke,'#'+colors.split()[-1],path,enc(path),effect,'#'+pal['x'],'#'+pal['y']])
with zipfile.ZipFile('dice-suits.zip','w') as z:
 for item in items[-len(bosses):]:z.write(item[3],Path(item[3]).name)
with zipfile.ZipFile('aura-suits.zip','w') as z:
 for item in items[-len(auras):]:z.write(item[3],Path(item[3]).name)
items=items[-len(auras):]+items[-len(bosses):-len(auras)]+items[:-len(bosses)]
with zipfile.ZipFile('skins.zip','w') as z:
 for item in items:z.write(item[3])
Path('index.html').write_text(Path('template.html').read_text().replace('FONTDATA',enc('jersey.ttf')).replace('SKINDATA',json.dumps(items)).replace('DICEDATA',enc('dice-suits.zip')).replace('ZIPDATA',enc('skins.zip')))

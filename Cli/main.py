from msvcrt import kbhit, getch
from os import path, execv, environ
from time import monotonic, perf_counter, sleep
from compression import huffman
from sys import executable,stdout as outstd,argv
from conm import set_console_size, cclear, cpause, get_terminal_size, windll
import asyncio
import mazegen

set_console_size(71, 25)
curdir=path.dirname(argv[0])
out=outstd.write
datarec,frshw=0,0

async def lock_size_sys(cols,lines):
    user32 = windll.user32
    hWnd = user32.GetForegroundWindow()
    
    while 1:
        if get_terminal_size()!=(cols,lines):
            user32.ShowWindow(hWnd, 9)
            set_console_size(cols, lines)
            cclear()
        await asyncio.sleep(1)

if path.exists(curdir+'/resurslar/conf.dat'):
    with open(curdir+'/resurslar/conf.dat','r',encoding='utf-16') as f:
        _=f.read()
        plskin=_[:17]
        IDe=_[18:]
else:
    plskin=str()
    while set(map(len,plskin.split('\n')))!={5}:# Torture (Code, User both)
        seg1=input('(Bir Belgi) yok (5x3 ASCII) kiriting\n')
        if len(seg1)==1:plskin=f"╔═══╗\n╠ {seg1} ╣\n╚═══╝"
        else:plskin=f"{seg1}\n{input()}\n{input()}"
    with open(curdir+'/resurslar/conf.dat','w',encoding='UTF-16') as f:
        f.write(plskin)
    IDe=None
with open(curdir+'/resurslar/hashN.dat','r') as f:
    f=f.read()
    print(f[:780])
    endmess=f[781:1693]
    vicmess=f[1694:2379]
    losmess=f[2380:2644]

def menU(xl:str):
    while 1:
        print("Behruz Zoirov 29.04.2025\n[A.Xona ochish]\t\t[B.Xonaga qo'shilish]")
        act=input('>>>').lower()
        cclear()
        if act=='a':
            print('Qurilish ishlari ketmoqda...\n(Buni endi qilmasam kerak)')
            continue
        elif act=='b':
            k=''
            for i in range(0,len(xl),3):k+=f"[({xl[i]}) {int(xl[i+1])/60:.2f}min {xl[i+2]}]"
            print(k)
            k1=input("Xona raqami\n>>>")
            if k1.isdecimal():
                if int(k1)<50:
                    pass
                else:continue
            else:continue
            k=input("A.Ovchi B.Qochqin\n>>>").lower()
            if k!='a' and k!='b':
                continue
        else:
            print('Xato buyruq')
            continue
        return k1,k

def I_show_map(x,y):
    # a=Entity(x,y,('+'))
    # a.render()
    # a.delete()
    hass=''
    stp=y+yS
    stt=y-yS
    if stt<0:
        hass+=-stt*('▒'*XS+'\n')
        stt=0
    if stp>mapys:stp=mapys
    for yy in range(stt,stp):
        g=x-xS
        if g>=0:
            hass+=mapm[yy][g:x+xS]
        else:
            hass+=-g*'▒'+mapm[yy][0:XS+g]
        hass+='\n'
    if mapys-y<yS:
        hass+=(y+yS-mapys)*('▒'*XS+'\n')
    out(hass)
    outstd.flush()

class Entity:
    entitymassa=[]
    def __init__(self,x,y,skin:tuple):
        self.skin=skin
        self.x=x
        self.y=y
        self.lengzs=(len(skin[0]),len(skin))
        Entity.entitymassa.append(self)
    
    def render(self):
        if abs(px-self.x)<xS+self.lengzs[0] and abs(py-self.y)<yS+self.lengzs[1]:
            for i in range(self.lengzs[1]):
                mapm[self.y+1+i]=mapm[self.y+1+i][:self.x]+self.skin[i]+mapm[self.y+1+i][self.x+self.lengzs[0]:]
        
    @classmethod
    def render_all(wtf):
        for self in Entity.entitymassa:
            self.render()
    
    def delete(self):
        Entity.entitymassa.remove(self)

def map_load(name):
    with open(curdir+f'/resurslar/xaritalar/{name}/C.txt','rb') as f:
        f=huffman.decode_data(f.read()).decode().split('\n')
    return f

# with open(curdir+'/resurslar/xaritalar/MarKaz/ildiz.txt','rb') as mapa:
#     mapa=mapa.read().decode().split('\n')
#     mapys=len(mapa)

# npc=('#####', '##@##', '#####')
# a=Entity(26,20,npc)

pl=plskin.split('\n')
if len(pl[0])!=5 or len(pl[1])!=5 or len(pl[2])!=5 or len(pl)!=3:
    print("Skin Xato Keltirildi")
    cpause()
    exit(0)

async def main():
    global mapm,px,py,XS,YS,xS,yS,IDe,mapys
    global frshw
    c=1
    while 1:
        try:
            host = environ.get('XLAB_HOST', '127.0.0.1')
            port = int(environ.get('XLAB_PORT', '8888'))
            reader, writer = await asyncio.open_connection(host, port)
            break
        except:print("Serverga bog'lanish amalga oshirilmadi",c)
        c+=1
    if not IDe:
        writer.write(b'I')
        IDe = (await reader.read(100)).decode()
        with open(curdir+'/resurslar/conf.dat','a',encoding='UTF-16') as f:
            f.write('\n'+IDe)
        writer.write(plskin.encode(encoding='utf-16'))
    else:
        writer.write(b'A')#Asking for some data
    sdat=''
    c=False
    while 1:
        sdat = await reader.read(1000)
        if sdat[:2]==b'Ok':
            break
        if c:print("Server To'la")
        else:c=True
        some_data=sdat.decode().split(' ')
        entpar:tuple[str]=menU(some_data)
        data_pos=some_data[int(entpar[0])*3+2][(entpar[1]!='a')*7:(entpar[1]!='a')*7+7]
        px,py=int(data_pos[:4])-1000,int(data_pos[4:])-100
        kut=int(some_data[int(entpar[0])*3+1])
        writer.write(('|'.join([IDe]+list(entpar))).encode())
    c=sdat[3:].decode()
    if sdat[2]==78:mapa=map_load(c)
    elif sdat[2]==83:mapa=mazegen.cr_maze(int(c[:4]),int(c[4:7]),int(c[7:])).split('\n')
    mapys=len(mapa)
    del data_pos,some_data
    cclear()
    print("Qolgan o'yinchilar uchun kutib turing ...")
    try:
        sdat = await reader.read(8192)
    except KeyboardInterrupt:
        execv(executable,[executable]+argv)
    
    i2=0
    plskins=[]
    for i in range(36,len(sdat)+1,36):
        plskins.append(sdat[i2:i].decode('utf-16').split('\n'))
        i2=i
    # len(plskins) # Player Count self included
    for i in plskins:
        Entity(0,0,i)
    # print(plskins)
    # input()
    XS,YS=61,21
    asyncio.create_task(lock_size_sys(XS,YS-1)) # If you want just enable it
    set_console_size(XS, YS-1)
    xS,yS=int(XS//2),int(YS//2)
    gmstt = kut+int(monotonic())
    asyncio.create_task(connGame(reader,writer))
    del c,sdat,kut
    while True:#MAIN CODE + SELF
        t1=perf_counter()
        mapm=mapa.copy()
        await asyncio.sleep(.1)#1/10
        tugma=''
        if kbhit():
            tugma = getch()
            if   tugma==b'w':py-=1
            elif tugma==b's':py+=1
            elif tugma==b'd':px+=2
            elif tugma==b'a':px-=2
            elif tugma==b'\x1b':
                cclear()
                print("Serverdan chiqish amalga oshirildi")
                cpause()
                execv(executable,[executable]+argv)

        Entity.render_all()
        # if mapa[py][px]=='0':input('nice')
        # px+=2
        analiz=mapm[py-1]#Tepa qisim
        analiz2=mapm[py+1]#Past qisim
        if analiz[px-2] == '▓' or analiz[px+2] == '▓' or analiz2[px-2] == '▓' or analiz2[px+2] == '▓':#colider :)
            if   tugma==b'w':py+=1
            elif tugma==b's':py-=1
            elif tugma==b'd':px-=2
            elif tugma==b'a':px+=2
        for i in range(3):mapm[py+i-1]=mapm[py+i-1][:px-2]+pl[i]+mapm[py+i-1][px+5-2:]
        I_show_map(px,py)
        frshw+=1
        out(str(gmstt-int(monotonic()))+'sec ');out(str(perf_counter()-t1)[:5]);out(f" FR{frshw}RC{datarec}")
        outstd.flush()

def match_exit(a:bytes):
    a:str = a.decode()# I'm lazy ;)
    cclear()
    set_console_size(100,23)
    print(endmess)
    if a[1]=='0':print(losmess)
    elif a[1]=='1':print(vicmess)
    elif a[1]=='2':
        a=a[2:]
        if a=='0':print('Ovimiz baroridan kelmadi X(')
        elif a=='1':print('1 kishi, shunchaki SUPER XD')
        else:print(a,"kishi qo'lda")
    sleep(3)
    cpause()
    execv(executable,[executable]+argv)#EASYYYY way

async def connGame(reader,writer):
    global datarec
    lpx,lpy=0,0 # Last Player Cords
    try:
        while 1:
            if lpx!=px or lpy!=py:
                writer.write(f"{1000+px}{100+py}".encode())
                lpx,lpy=px,py
            # input('read>')
            a=await reader.read(8192)#8192 pretty big ?
            # print(a)
            # if a==b'':continue
            if a[0]==48:#a[0]==b'0'[0]
                writer.write(b'0')
                match_exit(a)
            c=0
            for plentity in Entity.entitymassa:
                plentity.x=int(a[c:c+4])-1000-2
                plentity.y=int(a[c+4:c+7])-100-2
                c+=7
            datarec+=1
            await asyncio.sleep(.1)
    except Exception as err:
        cclear()
        print('Xato [ConnGame funksiyasi]\n',err)
        # import traceback
        # traceback.print_exc()
        input()
        
if __name__=="__main__":
    asyncio.run(main())

import asyncio
import os
from struct import pack, unpack
from time import monotonic

# rooms=[None]*50
mdx,mdy=5,3#Max distance from the player (X , Y)

plskins=[]
with open('playersk.dat','rb') as f:#Load all player skins to RAM MEM
    skd=f.read()
    i2=0
    for i in range(36,len(skd)+1,36):
        plskins.append(skd[i2:i])
        i2=i
with open('plctr.dat','rb') as f:
    plctr=unpack('<B',f.read())[0]#Player ACC Counter (this works like ID)

game1=[[4,300,'10231291023140',b'NMarKaz',None,None]]#4 first pl index (Code), max 5min=300sec da o'yin tugaydi, '10231291023140' spawn point (Actually x=x-1000 y=y-100) [ovchi x=1023 y=129] [qochqin x=1023 y=140], o'yin xaritasi b'MarKaz', o'yinda 2 kishi ishtirok etadi
game2=[[4,180,'10381051131105',b'Nqwerty',None,None],[4,120,'10101141021140',b'S00070070',None,None]]
rooms=game1+game2+[None]*48
async def handle_client(reader, writer):
    global plctr
    addr = writer.get_extra_info('peername')
    print(f"Yangi ulanuvchi: {addr}")
    if (await reader.read(1))==b'I':#AGAR eski client bo'lsa bu A ga teng
        plctr+=1
        writer.write(str(plctr).encode())#Userga id sini aytish
        plskin=await reader.read(100)
        plskins.append(plskin)
        with open('plctr.dat','wb') as f:
            f.write(pack("<B",plctr))
        with open('playersk.dat','ab') as f:
            f.write(plskin)
    while 1:
        de=''
        for i in range(50):#OPTIMIZATION -1
            if rooms[i]:
                de+=str(i)+' '+str(rooms[i][1])+' '+rooms[i][2]+' '
        de=de[:-1].encode()
        writer.write(de)
        await writer.drain()
        try:
            resp=(await reader.read(100)).decode().split('|')
        except asyncio.CancelledError:
            return
        except ConnectionResetError:
            return
        mygamepth=int(resp[1])
        # input(rooms)
        mypth=rooms[mygamepth][0]
        if len(rooms[mygamepth])!=mypth:
            writer.write(b"Ok"+rooms[mygamepth][3])
            break
    # print(resp)
    # input()
    rooms[mygamepth][0]+=1
    rooms[mygamepth][mypth]=[int(resp[0]),resp[2:],9009,909,writer]
    # print(resp[1:])
    while not rooms[mygamepth][-1]:#Qolgan o'yinchilar uchun kutib turing ...
        if writer.is_closing():
            c=mypth
            while rooms[mygamepth][c]:
                rooms[mygamepth][c]=rooms[mygamepth][c+1]
                c+=1
            rooms[mygamepth][0]-=1
            return
        await asyncio.sleep(1)
    # print('honadagi oyinchilar kirsin !',rooms[mygamepth][0],mypth)
    await writer.drain()
    await asyncio.sleep(.1)
    if rooms[mygamepth][0]-1==mypth:asyncio.create_task(kord_boshqaruv(mygamepth))
    try:
        data=b'1'
        while data!=b'0':
            data=await reader.read(8)
            rooms[mygamepth][mypth][2]=int(data[:4])
            rooms[mygamepth][mypth][3]=int(data[4:])
            # print(int(data[:4])-1000,int(data[4:])-100)#Haqiyqiy kordinata
    except asyncio.CancelledError:
        pass
    except ConnectionResetError:
        pass
    except TypeError:#This mightbe dangerous
        pass
    if rooms[mygamepth][mypth]:#Agar bu ishlamasa match tugagan
        rooms[mygamepth][mypth][2]=9009
        rooms[mygamepth][mypth][3]=909
    print(f"{addr} uzildi.")
    # writer.close()
    # await writer.wait_closed()

async def kord_boshqaruv(gamepth):#Only writing
    # print(rooms)
    plsingame=rooms[gamepth][0]-4 # Match`dagi o'yinchilar soni
    plsa=[None]*plsingame
    
    #SKIN SEND
    de=b''
    for user in range(4,rooms[gamepth][0]):
        de+=plskins[rooms[gamepth][user][0]-1]
        plsa[user-4]=rooms[gamepth][user][4]
    for plwr in plsa:#Sending skins to players
        plwr.write(de)
    
    qochq,ovch,oqt=set(),set(),[0]*plsingame
    for i in range(4,rooms[gamepth][0]):
        oqt[i-4] = rooms[gamepth][i][1][0]=='a'
        if oqt[i-4]:ovch.add(i)
        else:qochq.add(i)
    oqt=tuple(oqt)
    ovchsc={i:0 for i in ovch}
    mdxl,mdyl=mdx,mdy
    gmstt=int(monotonic())+rooms[gamepth][1]
    try:
        while qochq and ovch and (gmstt-int(monotonic()))>=0:
            # print("Match end",(gmstt-int(monotonic())))
            de=''
            for i in range(4,rooms[gamepth][0]):
                de+=f"{rooms[gamepth][i][2]}{rooms[gamepth][i][3]}"
                if oqt[i-4]:#Agar indeksdagi player ovchi bo'lsa
                    for i2 in qochq:
                        if abs(rooms[gamepth][i][2]-rooms[gamepth][i2][2])<=mdxl and abs(rooms[gamepth][i][3]-rooms[gamepth][i2][3])<=mdyl:
                            if rooms[gamepth][i][3]==909:break#Spawn = caught problem [Solved like this]
                            #rooms[gamepth][i][2]==rooms[gamepth][i2][2] bunday qilsa ham bo'ladi
                            plsa[i2-4].write(b'00')
                            plsa[i2-4]=None
                            qochq.remove(i2)
                            ovchsc[i]+=1
            # print(de)
            de=de.encode()
            for plwr in plsa:
                if plwr and (not plwr.is_closing()):
                    plwr.write(de)
                else:#Playerni koti chidamadi oxirgacha o'ynashga
                    plindex = plsa.index(plwr)
                    if oqt[plindex]:#Ketgan odam Ovchimi?
                        ovch.remove(plindex+4)
                    else:
                        for i in ovch:ovchsc[i]+=1
                        qochq.remove(plindex+4)
                    plsa[plindex]=None
            await asyncio.sleep(.1)
    except Exception as err:
        print('ERR cord boshqaruv',err)
    # print(plsa,ovch)
    for plind in ovch:
        plwr = plsa[plind-4]
        if not plwr.is_closing():
            plwr.write(b'02'+str(ovchsc[plind]).encode())#?4 or 5
    for plind in qochq:
        plwr = plsa[plind-4]
        if not plwr.is_closing():
            plwr.write(b'01')
    rooms[gamepth][4:]=[None]*plsingame
    rooms[gamepth][0]=4
    print('Match Tugadi!|Match ID:', gamepth)

async def main():
    host = os.environ.get('XLAB_HOST', '127.0.0.1')
    port = int(os.environ.get('XLAB_PORT', '8888'))
    server = await asyncio.start_server(handle_client, host, port)
    addr = server.sockets[0].getsockname()
    print(f"Server {addr} da ishga tushdi.")
    async with server:
        await server.serve_forever()

asyncio.run(main())
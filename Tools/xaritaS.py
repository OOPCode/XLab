from sys import argv
from compression import huffman

if len(argv)>=2:
    p=argv[1].rstrip('\\')+'\\'
    _=input("1.O'rash\n2.O'lcham sozlash\nsessiya turi\n>>>")
    if _=='1':
        huffman.encode_file(p+'ildiz.txt', p+'C.txt')
    elif _=='2':
        pass
    else:print('Xato rejim !')
else:print('Sessiya xarita papkasi belgilanmadi !')
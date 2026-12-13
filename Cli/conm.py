# from ctypes import Structure, c_short, byref
from ctypes import windll

# kernel32 = windll.kernel32
# out_handle = kernel32.GetStdHandle(-11)  # STD_OUTPUT_HANDLE

# # WinAPI tiplari
# class SMALL_RECT(Structure):
#     _fields_ = [
#         ("Left", c_short),
#         ("Top", c_short),
#         ("Right", c_short),
#         ("Bottom", c_short),
#     ]

# class COORD(Structure):
#     _fields_ = [
#         ("X", c_short),
#         ("Y", c_short),
#     ]

# def set_console_size(cols, lines):
#     kernel32.SetConsoleScreenBufferSize(out_handle, COORD(cols, lines))
#     kernel32.SetConsoleWindowInfo(out_handle, True, byref(SMALL_RECT(0, 0, cols - 1, lines - 1)))

from os import system, get_terminal_size #get_terminal_size loaded by main.py
def set_console_size(cols, lines):#Vaqtincha
    system(f"mode con: cols={cols} lines={lines}")

def cclear():#Console Clear
    system('cls')

def cpause():
    system('pause')
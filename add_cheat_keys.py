#!/usr/bin/env python3
"""
Rayman 3 (Nokia N-Gage, retail "Version 2 Level 3") - Cheat keys
by RazvanG - https://github.com/razvang-dev

Adds cheat keys to the levels. Hold 1 and press:
  8 invincible   6 finish the level   5 all powers   7 99 lives
Needs Python 3.8 or newer and your own dump of the game. Nothing else to install.

  python add_cheat_keys.py DUMP [-o OUTPUT.zip]

DUMP is a .zip or a folder. It is only read, never changed.
"""
import argparse,hashlib,os,struct,sys,zipfile

APP='system/apps/rayman3/rayman3.app'
ORIGINAL='6ef4f5208336f4f6e7979a1ac93caaa7f7700595ee16f2db441f4437eee41f36'
RESULT='5978f5f0c30125f0be0161f63fb04221f0ed27f4f335480632fe8db1e1414e33'
BASE=0x10000000;CODE=0x7c
PATCHES=[  # address, original instruction, new instruction
    (0x1008e758, 0xe8bd4030, 0xea0194de),  # every frame of a level: look at the cheat keys
]
NEW=bytes.fromhex('''
fb69ffeb802090e5b840d2e1020b14e32900000aba30d2e1034004e0010c14e30900001a020c14e31400001a010014e30200
a0130200001a020014e31e00000a0400a0e3373ffeeb180000ea496affeb182090e50e30d2e5010013e30100a0e3f7ffff0a
0130c3e30e30c2e59445ffeb0f30d0e50230c3e30f30c0e50b0000ea3c6affeb182090e50130d2e5363043e2040053e30800
003a8945ffeb0510a0e1fe2fa0e3032082e20030a0e3c918ffeb7d00a0e30010e0e32249ffeb3040bde81eff2fe1
''')

def patch(data):
    digest=hashlib.sha256(data).hexdigest()
    if digest==RESULT:sys.exit('This copy already has the cheat keys.')
    if digest!=ORIGINAL:sys.exit('rayman3.app is not the one from retail Version 2 Level 3, or it is modified.')
    d=bytearray(data)
    for a,old,new in PATCHES:
        if struct.unpack_from('<I',d,CODE+a-BASE)[0]!=old:sys.exit(f'Unexpected code at {a:#x}')
        struct.pack_into('<I',d,CODE+a-BASE,new)
    size,=struct.unpack_from('<I',d,0x30)
    d[CODE+size:CODE+size]=NEW                  # new code after the old
    for o in (0x30,0x6c,0x70):                  # code size, start of the imports, start of the relocations
        struct.pack_into('<I',d,o,struct.unpack_from('<I',d,o)[0]+len(NEW))
    size+=len(NEW)                              # checksum of the code
    struct.pack_into('<I',d,0x18,sum(struct.unpack_from(f'<{size//4}I',d,CODE))&0xffffffff)
    if hashlib.sha256(d).hexdigest()!=RESULT:sys.exit('Unexpected result.')
    return bytes(d)

def dump_files(src):
    if os.path.isdir(src):
        for folder,_,names in os.walk(src):
            for n in sorted(names):
                p=os.path.join(folder,n)
                with open(p,'rb') as f:yield os.path.relpath(p,src).replace(os.sep,'/'),f.read()
    else:
        with zipfile.ZipFile(src) as z:
            for i in z.infolist():
                if not i.is_dir():yield i.filename,z.read(i)

def main():
    ap=argparse.ArgumentParser(description='Cheat keys for Rayman 3 on N-Gage.')
    ap.add_argument('dump');ap.add_argument('-o','--output');a=ap.parse_args()
    src=os.path.normpath(a.dump)
    if not os.path.isdir(src) and not zipfile.is_zipfile(src):sys.exit('The dump must be a .zip or a folder.')
    out=a.output or (src[:-4] if src.lower().endswith('.zip') else src)+' (Cheat Keys).zip'
    if os.path.abspath(out)==os.path.abspath(src):sys.exit('The output cannot be the dump itself.')
    files=list(dump_files(src));hits=[n for n,_ in files if ('/'+n.lower()).endswith('/'+APP)]
    if len(hits)!=1:sys.exit('There must be exactly one '+APP+' in the dump.')
    files=[(n,patch(d) if n==hits[0] else d) for n,d in files]
    part=out+'.part'
    try:
        with zipfile.ZipFile(part,'w',zipfile.ZIP_DEFLATED) as z:
            for n,d in files:z.writestr(n,d)
        os.replace(part,out)
    except BaseException:
        if os.path.exists(part):os.remove(part)
        raise
    print('Done:',out)

if __name__=='__main__':main()

# Source of the new code (ARM), placed at 0x100f3ad8. It needs no relocations.
#
# keys:
#  bl #0x100ce2cc                 @ the keys
#  ldr r2, [r0, #0x80]
#  ldrh r4, [r2, #8]
#  tst r4, #0x800                 @ is 1 held down?
#  beq done
#  ldrh r3, [r2, #0xa]
#  and r4, r4, r3                 @ only keys pressed in this frame
#  tst r4, #0x100                 @ key 8
#  bne invincible
#  tst r4, #0x200                 @ key 6
#  bne finish
#  tst r4, #1                     @ key 5
#  movne r0, #2
#  bne cheat
#  tst r4, #2                     @ key 7
#  beq done
#  mov r0, #4
# cheat:
#  bl #0x10083800                 @ turn on a cheat: 1 invincible, 2 all powers, 4 lives
#  b sound
# invincible:
#  bl #0x100ce450
#  ldr r2, [r0, #0x18]
#  ldrb r3, [r2, #0xe]            @ the cheats that are on
#  tst r3, #1
#  mov r0, #1
#  beq cheat
#  bic r3, r3, #1
#  strb r3, [r2, #0xe]
#  bl #0x100c519c                 @ Rayman
#  ldrb r3, [r0, #0xf]
#  bic r3, r3, #2
#  strb r3, [r0, #0xf]
#  b sound
# finish:
#  bl #0x100ce450
#  ldr r2, [r0, #0x18]
#  ldrb r3, [r2, #1]              @ number of the level
#  sub r3, r3, #0x36              @ 0x36 to 0x39: the four worlds, nothing to finish
#  cmp r3, #4
#  blo done
#  bl #0x100c519c                 @ Rayman
#  mov r1, r5
#  mov r2, #0x3f8
#  add r2, r2, #3                 @ message 0x3fb: finish the level
#  mov r3, #0
#  bl #0x100b9eb0                 @ send the message
# sound:
#  mov r0, #0x7d                  @ the sound of the pause menu
#  mvn r1, #0
#  bl #0x100c6020                 @ play it
# done:
#  pop {r4, r5, lr}
#  bx lr

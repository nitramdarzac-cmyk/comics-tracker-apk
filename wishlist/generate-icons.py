import struct,zlib
from pathlib import Path
def chunk(t,d):
    return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
for n, filename, transparent in ((192, 'icon-192.png', False), (512, 'icon-512.png', False), (192, 'header-icon.png', True)):
    rows=[]
    for y in range(n):
        row=bytearray()
        for x in range(n):
            a,b=x/n,y/n
            gold=(239,196,92)
            bg=(16,24,39)
            ink=(.26<a<.74 and .22<b<.78 and (a<.30 or a>.70 or b<.26 or b>.74 or .48<a<.52)) or (.57<a<.66 and .25<b<.49 and (b<.44 or abs(a-.615)>(b-.44)*.9))
            dx=max(.20-a,0,a-.80); dy=max(.20-b,0,b-.80)
            alpha=(255 if ink else 0) if transparent else (255 if dx*dx+dy*dy<=.20**2 else 0)
            row.extend((* (gold if ink else bg),alpha))
        rows.append(b'\x00'+row)
    data=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',n,n,8,6,0,0,0))+chunk(b'IDAT',zlib.compress(b''.join(rows)))+chunk(b'IEND',b'')
    Path(__file__).with_name(filename).write_bytes(data)

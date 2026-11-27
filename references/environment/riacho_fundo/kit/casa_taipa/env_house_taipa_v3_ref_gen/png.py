import struct, zlib
def read_png(path):
    d=open(path,'rb').read(); assert d[:8]==b'\x89PNG\r\n\x1a\n'
    i=8; idat=b''; pal=[]; trns=b''
    while i<len(d):
        n,t=struct.unpack('>I4s',d[i:i+8]); c=d[i+8:i+8+n]; i+=12+n
        if t==b'IHDR': w,h,bd,ct,_,_,il=struct.unpack('>IIBBBBB',c)
        elif t==b'PLTE': pal=[tuple(c[j:j+3]) for j in range(0,len(c),3)]
        elif t==b'tRNS': trns=c
        elif t==b'IDAT': idat+=c
    raw=zlib.decompress(idat)
    ch={0:1,2:3,3:1,4:2,6:4}[ct]; bpp=max(1,ch*bd//8); stride=(w*ch*bd+7)//8
    rows=[];prev=bytearray(stride);p=0
    for y in range(h):
        f=raw[p];line=bytearray(raw[p+1:p+1+stride]);p+=1+stride
        for x in range(stride):
            a=line[x-bpp] if x>=bpp else 0;b=prev[x];c=prev[x-bpp] if x>=bpp else 0
            if f==1:line[x]=(line[x]+a)&255
            elif f==2:line[x]=(line[x]+b)&255
            elif f==3:line[x]=(line[x]+(a+b)//2)&255
            elif f==4:
                pp=a+b-c;pa,pb,pc=abs(pp-a),abs(pp-b),abs(pp-c)
                line[x]=(line[x]+(a if pa<=pb and pa<=pc else b if pb<=pc else c))&255
        rows.append(line);prev=line
    px={}
    for y,line in enumerate(rows):
        for x in range(w):
            if ct==3:
                if bd==8:v=line[x]
                else:
                    per=8//bd;v=(line[x//per]>>(8-bd*(x%per+1)))&((1<<bd)-1)
                a=trns[v] if v<len(trns) else 255
                if a: px[(x,y)]=pal[v]
            elif ct==6:
                r,g,b,a=line[x*4:x*4+4]
                if a: px[(x,y)]=(r,g,b)
            elif ct==2:
                px[(x,y)]=tuple(line[x*3:x*3+3])
    return w,h,px

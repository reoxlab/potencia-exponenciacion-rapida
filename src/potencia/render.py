"""Render desde la raíz con python3 -m src.potencia.render."""
import inspect
import subprocess
import tempfile
import wave
from functools import lru_cache
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from .potencia import medir

RUTA = 'video/potencia-exponenciacion-rapida'
VIDEO = RUTA + '-9x16-v100.mp4'
ORO, BLANCO, GRIS = '#CCA757', '#FFF9EF', '#C6C1BE'
VINO, CARBON, ROSA = '#80001E', '#131315', '#FF879B'
DATOS = {e: medir(2, e) for e in (10, 100, 1000)}
LOGO = Image.open('assets/logo-v2.png')
CODIGO = inspect.getsource(medir).split('        cuadrado = ')[1]
LINEAS = ('cuadrado = '+CODIGO).replace('\n        ', '\n').splitlines()[:5]


@lru_cache(None)
def fuente(tam, peso):
    """Devuelve Montserrat de tamaño en píxeles y peso variable, reutilizada entre cuadros."""
    f = ImageFont.truetype(str(Path.home()/'.fonts/Montserrat-Variable.ttf'), tam)
    f.set_variation_by_axes([peso])
    return f


def numero(n):
    """Devuelve el entero n con punto de millares."""
    return f'{n:,}'.replace(',', '.')


def estado(i):
    """Devuelve exponente, conteos y avance del cuadro i a 30 Hz. El tiempo es didáctico."""
    for inicio, fin, e in [(0,3,1000),(3,10,10),(10,15,100),(15,20,1000),
                           (20,24,1000),(24,36,1000),(36,42,1000)]:
        if i < fin*30:
            p = min(1, (i-inicio*30+1)/((fin-inicio)*24)) if inicio not in (20,36) else 1
            _, l, r = DATOS[e]
            return e, int(np.ceil(p*len(l))), int(np.ceil(p*len(r))), p


@lru_cache(None)
def fondo(final):
    """Devuelve la plantilla RGB según el indicador de cierre, con cabecera y pastilla."""
    im = Image.new('RGB',(1080,1920), VINO if final else CARBON)
    d = ImageDraw.Draw(im)
    if not final:
        for y in range(230,1920,36):
            for x in range(18,1080,36):
                d.point((x,y),'#645553')
        for x in range(60,1060,90):
            d.line([(x,1920),(x,1770+x%140),(x+60,1710+x%140)],'#42282F',3)
            d.ellipse((x+53,1703+x%140,x+67,1717+x%140),fill='#684734')
    im.paste(LOGO.resize((112,112)),(340,10))
    d.text((464,68),'REOX LAB',BLANCO,fuente(45,800),anchor='lm')
    d.rounded_rectangle((335,133,745,197),32,fill='#35292B',outline=ORO,width=2)
    d.text((540,164),'Simulado con Python',BLANCO,fuente(30,600),anchor='mm')
    return im


def cuadro(i):
    """Compone y devuelve la imagen RGB del fotograma i, desde cero hasta 1349."""
    t = i/30
    im = fondo(t>=42).copy()
    d = ImageDraw.Draw(im)

    def rotulo(y, s, tam, color=BLANCO, peso=700, x=510, ancho=910, ancla='mm'):
        """Dibuja s en x,y con color, peso y ancla dados. Reduce tam al ancho disponible y no devuelve valor."""
        while fuente(tam,peso).getlength(s)>ancho:
            tam -= 1
        d.text((x,y),s,color,fuente(tam,peso),anchor=ancla)

    if t>=42:
        im.paste(LOGO.resize((450,450)),(315,360))
        rotulo(950,'¡Suscríbete!',122,ORO,800,540)
        rotulo(1100,'Ciencia y tecnología sin humo',52,BLANCO,600,540)
        rotulo(1320,'@reoxlab',74,ORO,700,540)
        return im
    e,a,b,p = estado(i)
    valor,l,r = DATOS[e]
    rotulo(272,'PIENSA RECURSIVO    /    03',30,ORO,650)
    titulo = (f'¿{numero(len(l))} multiplicaciones o {len(r)}: el mismo resultado?' if t<3
              else 'El mismo resultado' if t>=36 else 'Exponenciación rápida' if t>=20
              else 'Dos formas de calcular')
    rotulo(374,titulo,72,ancho=990 if t<3 else 910,x=540 if t<3 else 510)
    potencia = '2'+str(e).translate(str.maketrans('0123456789','⁰¹²³⁴⁵⁶⁷⁸⁹'))
    rotulo(534,potencia + (' = '+numero(valor) if e==10 and p==1 else ''),138,ORO,750)
    rotulo(672,'MULTIPLICACIONES',31,GRIS,600)
    for x,n,nombre,c in [(282,a,'Lineal',ROSA),(738,b,'Rápida',ORO)]:
        caja=(x-191,728,x+191,1110)
        d.ellipse(caja,fill='#1E1D21',outline='#3D3639',width=15)
        d.arc(caja,-90,-90+360*n/e,c,15)
        for k in range(60):
            ang=k*np.pi/30
            d.line([(x+rad*np.sin(ang),919-rad*np.cos(ang)) for rad in (158 if k%5==0 else 166,171)],GRIS,2)
        rotulo(892,numero(n),106,c,800,x,300)
        rotulo(1001,nombre,41,BLANCO,600,x)
    d.rounded_rectangle((58,1170,962,1588),36,fill='#211F23',outline='#493C39',width=2)
    if 20<=t<24:
        for j,linea in enumerate(LINEAS):
            rotulo(1230+j*73,linea,42,ORO if j==2 else BLANCO,550,95,830,'lm')
    elif t>=36:
        rotulo(1262,'Se parte el exponente',63)
        rotulo(1344,'por la mitad.',66,ORO)
        rotulo(1480,f'{len(set(r))} cuadrados y {len(r)-len(set(r))} productos extra',44,GRIS,550)
    else:
        rotulo(1227,'ÁRBOL DE LLAMADAS  /  RÁPIDA',31,ORO)
        nodos=[e]+[w for v,w in dict.fromkeys(r)]
        puntos=[(130+152*(j if j<6 else 11-j),1338 if j<6 else 1462) for j in range(len(nodos))]
        for j,(x,y) in enumerate(puntos):
            activo=j<=b
            if j:
                u,v=puntos[j-1]
                d.line((u,v,x,y),ORO if activo else '#645950',5)
                dx,dy=np.sign(x-u),np.sign(y-v)
                X,Y=x-55*dx,y-55*dy
                d.polygon([(X,Y),(X-14*dx+9*dy,Y-14*dy+9*dx),(X-14*dx-9*dy,Y-14*dy-9*dx)],ORO)
        for j,(x,y) in enumerate(puntos):
            activo=j<=b
            d.ellipse((x-49,y-49,x+49,y+49),ORO if activo else CARBON,outline=ORO if activo else '#645950',width=3)
            rotulo(y,numero(nodos[j]),33,CARBON if activo else GRIS,700,x,86)
        rotulo(1540 if len(nodos)>6 else 1480,
               'Si es impar, se multiplica al volver.' if b>len(nodos)-1 else 'Base al cuadrado, exponente a la mitad.',37,BLANCO,550)
    d.rounded_rectangle((60,1640,960,1646),3,'#45363A')
    d.rounded_rectangle((60,1640,60+900*(i+1)/1260,1646),3,ORO)
    return im


def musica(ruta):
    """Escribe en ruta una composición propia CC0 1.0 de 45 s a 48 kHz. No devuelve valor."""
    fs=48000
    pista=np.zeros(fs*45)
    rng=np.random.default_rng(21)
    for k in range(180):
        pos=k*fs//4
        t=np.arange(min(fs*2,len(pista)-pos))/fs
        acorde=[(50,57,65,69),(46,53,62,69),(41,53,60,67),(48,55,64,67)][k//8%4]
        f=440*2**((acorde[[1,2,3,2,1,3,2,3][k%8]]+12-69)/12)
        sonido=.22*np.sin(2*np.pi*f*t)*np.exp(-6*t)*(1-np.exp(-220*t))
        if k%4==0:
            bajo=440*2**((acorde[0]-81)/12)
            sonido+=.42*np.sin(2*np.pi*bajo*t)*np.exp(-2.6*t)*(1-np.exp(-60*t))
            sonido+=.45*np.sin(2*np.pi*(52*t-2*np.exp(-38*t)))*np.exp(-15*t)
        if k%2:
            sonido+=.048*rng.normal(size=len(t))*np.exp(-55*t)
        pista[pos:pos+len(t)]+=sonido
    pista[-fs*2:]*=np.linspace(1,0,fs*2)
    pista*=.1/np.sqrt(np.mean(pista**2))
    assert abs(pista).max()<.95
    with wave.open(ruta,'wb') as w:
        w.setparams((1,2,fs,0,'NONE','NONE'))
        w.writeframes((pista*32767).astype('<i2').tobytes())


if __name__=='__main__':
    with tempfile.TemporaryDirectory() as tmp:
        wav=tmp+'/musica.wav'
        musica(wav)
        with subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24',
              '-s','1080x1920','-r','30','-i','-','-i',wav,'-c:v','libx264','-preset','veryfast',
              '-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',VIDEO],
              stdin=subprocess.PIPE) as proc:
            for i in range(1350):
                proc.stdin.write(cuadro(i).tobytes())
        if proc.returncode:
            raise RuntimeError('Falló la codificación')
        subprocess.run(['ffmpeg','-loglevel','error','-y','-ss','30','-i',VIDEO,'-frames:v','1',RUTA+'-portada.png'],check=True)

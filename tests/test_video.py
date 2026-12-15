"""Validación numérica y audiovisual desde la raíz del repositorio."""
import json
import subprocess
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

from src.potencia import render as v


@pytest.mark.parametrize('base,e,valor,n,m', [
    (2,10,1024,10,6), (2,100,2**100,100,10),
    (2,1000,2**1000,1000,16), (3,15,14348907,15,8),
    (7,0,1,0,0), (-2,3,-8,3,4)])
def test_productos(base,e,valor,n,m):
    """Contrasta base y exponente e con valor y conteos n,m de referencia. No devuelve valor."""
    resultado,l,r = v.medir(base,e)
    assert resultado == valor == pow(base,e)
    assert len(l) == n and len(r) == m
    assert l == [(k,k-1) for k in range(1,e+1)]
    assert len(r) == e.bit_length()+e.bit_count()


def test_contenedor():
    """Sin parámetros ni retorno. Comprueba duración, códecs, cuadros y resolución con ffprobe."""
    info = json.loads(subprocess.check_output([
        'ffprobe','-v','error','-show_streams','-show_format','-of','json',v.VIDEO]))
    video,audio = info['streams']
    assert (video['width'],video['height'],video['r_frame_rate']) == (1080,1920,'30/1')
    assert (video['codec_name'],audio['codec_name']) == ('h264','aac')
    assert video['nb_frames'] == '1350'
    assert all(float(s['duration'])==45 for s in (video,audio,info['format']))


def test_rotulos(monkeypatch):
    """Usa monkeypatch para comprobar los textos de cada cuadro sin trazar glifos. Sin retorno."""
    textos = []

    def registrar(self,xy,text,*args,**kwargs):
        """Guarda text del lienzo self en xy e ignora opciones tipográficas. Sin retorno."""
        textos.append(text)

    v.fondo.cache_clear()
    monkeypatch.setattr(v.ImageDraw.ImageDraw,'text',registrar)
    for i in range(1350):
        textos.clear()
        v.cuadro(i)
        assert 'inspirado en' not in ' '.join(textos).lower()
        assert ('¡Suscríbete!' in textos) == (i>=1260)
        assert (v.LINEAS[0] in textos) == (600<=i<720)
        if i in (299,449,599,1170):
            e,a,b,_ = v.estado(i)
            assert (a,b) == {10:(10,6),100:(100,10),1000:(1000,16)}[e]
            assert v.numero(a) in textos and str(b) in textos
        if i==299:
            assert '2¹⁰ = 1.024' in textos
    v.fondo.cache_clear()


@pytest.mark.parametrize('i',[0,6,180,660,900,1170,1259,1260,1305])
def test_mp4(i):
    """Decodifica el cuadro i y compara con el diseño, admitiendo pérdida H.264. Sin retorno."""
    raw = subprocess.check_output(['ffmpeg','-loglevel','error','-ss',str(i/30),'-i',v.VIDEO,
        '-frames:v','1','-pix_fmt','rgb24','-f','rawvideo','-'])
    actual = np.frombuffer(raw,np.uint8).reshape(1920,1080,3)
    assert np.abs(actual.astype(float)-np.asarray(v.cuadro(i))).mean()<4
    if i==900:
        assert np.array_equal(actual,np.asarray(Image.open(v.RUTA+'-portada.png')))


def test_arranque():
    """Sin parámetros ni retorno. Verifica que ambos contadores arrancan y cambian."""
    assert all(0<x<y for x,y in zip(v.estado(0)[1:3],v.estado(6)[1:3]))


def test_x():
    """Sin parámetros ni retorno. Comprueba la longitud del texto de X sin el encabezado."""
    texto = Path('TEXTO_PUBLICACION.md').read_text().split('## X\n')[1].strip()
    assert 0<len(texto)<=280

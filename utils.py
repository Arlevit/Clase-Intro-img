import numpy as np

def img_letra (lt):
    if lt == 'a':
        return np.array([[0,0,0],[0,255,0],[0,0,0],[0,255,0]])
    elif lt == 't':
        return np.array([[0,0,0],[255,0,255],[255,0,255],[255,0,255]])
    else:
        raise ValueError("letra no reconocida")

def img_letras(letras):
    letras_split = letras.split()
    
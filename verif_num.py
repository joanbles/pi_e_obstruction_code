import mpmath as mp
mp.mp.dps = 60
phi = lambda t: mp.hyp2f1(mp.mpf(1)/2, mp.mpf(1)/2, 1, t)

def y(s):   return mp.quad(lambda t: phi(t)*mp.exp(s*t), [0, 0.5, 1])
def y1(s):  return mp.quad(lambda t: t*phi(t)*mp.exp(s*t), [0, 0.5, 1])
def y2(s):  return mp.quad(lambda t: t*t*phi(t)*mp.exp(s*t), [0, 0.5, 1])

def Mhat(s, const):
    return -s**2*y2(s) + (s**2-2*s)*y1(s) + (s-const)*y(s)

print("Residuo  M^ y_reg  (normalizado, constante c) vs  (4/pi) e^s :")
for s in [mp.mpf('0.5'), mp.mpf(1), mp.mpf(2), mp.mpf('-1.3')]:
    r_good = Mhat(s, mp.mpf(1)/4)
    r_bad  = Mhat(s, mp.mpf(9)/4)
    cand   = 4/mp.pi*mp.exp(s)
    # nota: L normalizado = FL(L)/(-4)  =>  M^ y = (-1/4) * (bordes de L) ; probamos ambos signos/escala
    print(f" s={mp.nstr(s,4):>6}: res(-1/4)={mp.nstr(r_good,15):>22}   res(-9/4)={mp.nstr(r_bad,12):>16}   (1/pi)e^s={mp.nstr(cand/4,15)}   ratio res/(e^s/pi)={mp.nstr(r_good/(mp.exp(s)/mp.pi),12)}")

# C_Stokes
C = mp.quad(lambda t: phi(t)*mp.exp(t), [0, 0.5, 1])
print("\nC_Stokes (60 dps) =", mp.nstr(C, 50))

import sympy as sp
t, s = sp.symbols('t s')
phi = sp.Function('phi')

# --- 1. FL(L_pi) simbolico: actuar sobre una funcion test g(s) en el algebra de Weyl ---
# Regla: t^a d_t^b  ->  D^a o (-S)^b   (D = d/ds, S = mult. por s), orden: primero (-s)^b, luego D^a
g = sp.Function('g')(s)
def FL_monomio(a, b):
    h = (-s)**b * g          # (-S)^b g
    return sp.diff(h, s, a) if a > 0 else h

# L_pi = 4 t^2 d^2 - 4 t d^2 + 8 t d - 4 d + 1
terms = [(4,2,2), (-4,1,2), (8,1,1), (-4,0,1), (1,0,0)]  # (coef, a(t^a), b(d_t^b))
FL = sum(c*FL_monomio(a,b) for (c,a,b) in terms)
FL = sp.expand(FL)
# Normalizar dividiendo por -4
FLn = sp.expand(FL/(-4))
coef2 = FLn.coeff(sp.diff(g,s,2))
coef1 = FLn.coeff(sp.diff(g,s,1))
coef0 = sp.simplify(FLn - coef2*sp.diff(g,s,2) - coef1*sp.diff(g,s,1)).coeff(g)
print("FL(L_pi)/(-4):  coef D^2 =", sp.factor(coef2), "| coef D =", sp.factor(coef1), "| coef 1 =", sp.simplify(coef0))
print("Esperado:  -s^2 , s^2-2s , s-1/4")
assert sp.simplify(coef2 + s**2) == 0
assert sp.simplify(coef1 - (s**2 - 2*s)) == 0
assert sp.simplify(coef0 - (s - sp.Rational(1,4))) == 0
print("OK: constante = s - 1/4  (NO s - 9/4)")
# Y con -9/4 la diferencia seria
print("diferencia con la version v2.4: (s-1/4) - (s-9/4) =", sp.Rational(-1,4)+sp.Rational(9,4))

# --- 2. Consistencia: FL(L) e^{st} = L^* e^{st} (adjunto formal en t) ---
psi = sp.exp(s*t)
a2, a1, a0 = 4*t*(t-1), 4*(2*t-1), 1
Lstar = sp.diff(a2*psi, t, 2) - sp.diff(a1*psi, t) + a0*psi
def FLop(y):  # aplica el operador normalizado *(-4)
    return -s**2*sp.diff(y,s,2) + (s**2-2*s)*sp.diff(y,s) + (s-sp.Rational(1,4))*y
lhs = sp.simplify(-4*FLop(psi))
print("FL(L)e^{st} == L^* e^{st} ?", sp.simplify(lhs - Lstar) == 0)

# --- 3. Pendientes: operador en theta = s d_s ---
# -s^2 D^2 = -(theta^2 - theta);  (s^2-2s)D = s*theta - 2 theta
# total: -theta^2 + theta + s*theta - 2*theta + s - 1/4 = -theta^2 - theta + s(theta+1) - 1/4
y = sp.Function('y')(s)
th = lambda f: s*sp.diff(f, s)
expr = -th(th(y)) - th(y) + s*(th(y)+y) - sp.Rational(1,4)*y
direct = FLop(y)
print("forma en theta coincide:", sp.simplify(sp.expand(expr - direct)) == 0)

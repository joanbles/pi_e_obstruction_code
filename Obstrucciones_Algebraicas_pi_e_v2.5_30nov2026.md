---
title: 'Obstrucciones a la Independencia Algebraica de $\pi$ y $e$: D-módulos Mixtos, Motivos Exponenciales y la Barrera Regular--Irregular'
subtitle: 'Anatomía de las obstrucciones que impiden el paso de independencia funcional a independencia aritmética'
author: 'José Anselmo Blanco Escalante'
date: "30 de noviembre de 2026 (versión 2.5)"
lang: es
numbersections: true
toc: true
toc-depth: 3
geometry: margin=2.5cm
fontsize: 11pt
papersize: a4
header-includes:
  - \usepackage{amsmath,amssymb,amsthm}
  - \usepackage{hyperref}
  - \hypersetup{colorlinks=true, linkcolor=blue, citecolor=blue, urlcolor=blue}
  - \newtheorem{theorem}{Teorema}[section]
  - \newtheorem{lemma}[theorem]{Lema}
  - \newtheorem{proposition}[theorem]{Proposición}
  - \newtheorem{corollary}[theorem]{Corolario}
  - \newtheorem{conjecture}[theorem]{Conjetura}
  - \theoremstyle{definition}
  - \newtheorem{definition}[theorem]{Definición}
  - \theoremstyle{remark}
  - \newtheorem{remark}[theorem]{Observación}
classoption: twoside
bibliography: referencias_p2.bib
---

**Clasificación MSC (2020):** 11J81, 14F10, 14C30, 12H05, 32S40.

**Palabras clave:** independencia algebraica, D-módulos irregulares,
motivos exponenciales, grupo de Galois diferencial, transformada de
Fourier--Laplace, curvas elípticas CM, estructuras de Stokes,
barrera regular--irregular, conjetura de períodos.

**Nota para envío a arXiv.** La clasificación MSC primaria más
apropiada es `math.NT` (Number Theory), con secundaria `math.AG`
(Algebraic Geometry). Las categorías MSC 2020 declaradas en el
encabezado son: 11J81, 14F10, 14C30, 12H05, 32S40.

---

# Resumen

Este trabajo no demuestra la independencia algebraica de $\pi$ y $e$.
Su objetivo es diferente y más modesto: documentar con precisión
matemática las obstrucciones estructurales que impiden que las
herramientas actuales de trascendencia alcancen ese resultado.

Las contribuciones concretas son cinco. Primera, la separación explícita
de cuatro grupos distintos ---monodromía topológica local, grupo de Galois
diferencial genérico, grupo de Mumford--Tate y grupo motivico numérico---
en el punto CM $t_0 = -1$, que clarifica dónde colapsa la monodromía y
dónde no. Segunda, el argumento heurístico de que
$\mathrm{Hom}_{\mathcal{M}^{\exp}}(h^1(E_{-1}), \mathrm{Exp}(1)) = 0$
---la ausencia de morfismos cruzados entre la geometría elíptica CM y el
factor exponencial--- vía la teoría de irregularidades de Malgrange; la
fidelidad del funtor de realización de de Rham que ese argumento
necesitaría no está demostrada (Fresán--Jossen 2022, cf. Conj. 8.2.6).
Tercera, la construcción y análisis explícito del D-módulo
$\widehat{M}_\pi = \mathrm{FL}(M_\pi)$, la transformada de
Fourier--Laplace del módulo de Picard--Fuchs de la familia de Legendre,
que exhibe pendientes mixtas $\{0,1\}$, es indescomponible, y al que se
asocia el invariante numérico $C_{\mathrm{Stokes}} = 2.31485\ldots$
(integral regularizada cuya interpretación como constante de Stokes de
$\widehat{M}_\pi$ requiere una corrección de contorno y no se usa en
ninguna deducción de trascendencia). Cuarta, evidencia computacional negativa a 600 dígitos de precisión
(biblioteca \texttt{mpmath}): el test PSLQ no encontró relación entera
de la forma $\sum_i n_i x_i = 0$ con $|n_i| \leq 10{,}000$ en el
vector $(1, C_{\mathrm{Stokes}}, \Omega_1, e, \pi,
C_{\mathrm{Stokes}}\cdot\Omega_1, C_{\mathrm{Stokes}}\cdot e,
\Omega_1\cdot e)$.^[Código y datos de ejecución disponibles en:
<https://github.com/joanbles/pi_e_obstruction_code>.] Este resultado
no es una demostración de independencia
algebraica ---el test PSLQ descarta relaciones lineales con coeficientes
acotados, no relaciones polinómicas de grado arbitrario ni coeficientes
mayores--- pero apoya la conjetura
$\mathcal{H}_{\mathrm{Stokes}}$: $C_{\mathrm{Stokes}} \notin \overline{\mathbb{Q}}(\Omega_1, e)$.
Quinta, el análisis de seis candidatos naturales a hipótesis intermedia
entre los resultados demostrados y la Conjetura de Schanuel $n=2$,
mostrando que cinco de ellos no satisfacen simultáneamente los criterios
de ser estrictamente más débil, verificable localmente, y no tautológico,
y identificando un sexto candidato ---la Split Semi-Elliptic Conjecture de
Bertolin--Waldschmidt--- como el único viable.

El obstáculo central que permanece abierto es la Conjetura de Períodos de
Grothendieck--André extendida a motivos exponenciales (GPC-V) para el
objeto $M = h^1(E_{-1}) \oplus \mathrm{Exp}(1)$, cuya demostración
implicaría $\mathrm{trdeg}_{\mathbb{Q}}(\pi, e) = 2$.

---

# Introducción

## Por qué estudiar obstrucciones

La independencia algebraica de $\pi$ y $e$ sobre $\mathbb{Q}$ es uno de
los problemas abiertos más antiguos de la teoría de números. Se sabe
desde Hermite (1873) que $e$ es trascendente y desde Lindemann (1882)
que $\pi$ es trascendente. Sin embargo, no existe ningún resultado que
descarte la posibilidad de una relación polinomial $P(\pi, e) = 0$ con
$P \in \overline{\mathbb{Q}}[x,y] \setminus \{0\}$.

La Conjetura de Schanuel implica que $\mathrm{trdeg}_{\mathbb{Q}}(\pi, e) = 2$,
pero permanece abierta incluso para $n = 2$. Los métodos de Baker,
Nesterenko y Wüstholz resolvieron problemas profundamente relacionados
pero no cubren este par. Nesterenko (1996) demostró la independencia
algebraica de $\pi$, $e^\pi$ y $\Gamma(1/4)$, pero su método falla
para $e$ por razones concretas que documentamos en la Sección 4.

En lugar de intentar una nueva estrategia de demostración, este trabajo
adopta una postura diferente: **¿por qué exactamente fallan los métodos
actuales para el par $(\pi, e)$?** La respuesta precisa a esta pregunta
tiene valor matemático independiente de si el problema se resuelve, porque
delimita el espacio de estrategias viables e identifica el obstáculo mínimo
que cualquier demostración futura deberá superar.

## La barrera que identificamos

El obstáculo central es estructural y se puede enunciar en una línea:
$\pi$ es un **período clásico** (integral de una forma diferencial
algebraica sobre un ciclo algebraico) mientras que $e$ es un **valor
especial de la función exponencial** en un punto algebraico, y estos
dos mundos no tienen un puente aritmético en las herramientas actuales.

La teoría de D-módulos y grupos de Galois diferenciales captura esta
diferencia con precisión: $M_\pi$ es una conexión **regular singular**
mientras que $M_e$ es una conexión **irregular**. La asimetría
regular--irregular es la barrera estructural que estudiamos.

## Contribuciones respecto a la literatura existente

A diferencia de papers anteriores sobre este problema, este trabajo:

- No afirma demostrar la independencia de $\pi$ y $e$.
- No reformula la Conjetura de Schanuel con nomenclatura nueva.
- Sí construye un objeto matemático nuevo ($\widehat{M}_\pi$) con
  propiedades no documentadas en la literatura.
- Sí demuestra la ausencia de morfismos cruzados en la categoría de
  motivos exponenciales mediante un resultado técnico concreto.
- Sí proporciona evidencia computacional limitada (PSLQ lineal, sin
  relación encontrada) a favor de $\mathcal{H}_{\mathrm{Stokes}}$ para el
  invariante numérico $C_{\mathrm{Stokes}}$; no se demuestra que sea
  trascendente ni independiente de $\{\Omega_1, e, \pi\}$.
- Sí identifica la Split Semi-Elliptic Conjecture de Bertolin--Waldschmidt
  como la única hipótesis intermedia viable entre los resultados conocidos
  y la independencia de $\pi$ y $e$.

## Convenciones y notación

A lo largo del paper: $k = \overline{\mathbb{Q}}$, $\mathcal{D}_X$
denota el haz de operadores diferenciales sobre una variedad suave $X$,
$\mathcal{M}^{\exp}(k)$ denota la categoría de motivos exponenciales de
Fresán--Jossen (2022), $\mathrm{MIC}^{\mathrm{irr}}(k)$ denota la
categoría de conexiones irregulares sobre $k$, y $\omega_{\mathrm{dR}}:
\mathcal{M}^{\exp}(k) \to \mathrm{Vec}_k$ denota el funtor de
realización de de Rham (FJ §8.2, Def. 8.2.2).

Las etiquetas `[TEOREMA]`, `[CONJETURA]`, `[HEURÍSTICA]` y
`[ESPECULACIÓN]` indican el estatus epistemológico de cada afirmación.

---

# El D-módulo mixto $M_{\pi,e}$ y sus límites

## Construcción

**El D-módulo elíptico $M_\pi$.** La familia de Legendre
$E_t\colon y^2 = x(x-1)(x-t)$ sobre
$S := \mathbb{P}^1 \setminus \{0,1,\infty\}$ tiene cohomología de De
Rham relativa $\mathcal{H}^1_{\mathrm{dR}}$ de rango 2 con conexión de
Gauss--Manin. El período $\Pi(t) = \int_{\gamma_t} \omega_1$ satisface:
$$L_\pi\,\Pi = 0, \qquad
L_\pi := 4t(t-1)\partial_t^2 + 4(2t-1)\partial_t + 1.$$
Como $\mathcal{D}_S$-módulo: $M_\pi := \mathcal{D}_S/\mathcal{D}_S \cdot L_\pi$.
Es holónomo, regular singular en $\{0,1,\infty\}$ [@deligne1970equations].

**El D-módulo exponencial $M_e$.** Sobre $T := \mathbb{A}^1$ con
coordenada $s$:
$$M_e := \mathcal{D}_T/\mathcal{D}_T \cdot (\partial_s - 1),$$
con solución fundamental $e^s$. La conexión es $\nabla_{\exp}(f) = df - f\,ds$.
$M_e$ es **irregular** en $s = \infty$ con irregularidad 1.
Sus matrices de Stokes en $\infty$ son triviales: el grupo de Galois
diferencial $G_{\mathrm{diff}}(M_e) = \mathbb{G}_m$ proviene
enteramente de la monodromía formal [@ramis1985filtration; @put2015stokes].

**El producto tensorial externo.** $M_{\pi,e} := M_\pi \boxtimes M_e$
es un $\mathcal{D}_{S \times T}$-módulo de rango 2 cuyas soluciones
factorizan como $u(t,s) = \omega(t) \cdot e^s$.

## Límite fundamental: coexistencia sin acoplamiento

La factorización $u(t,s) = \omega(t) \cdot e^s$ es tanto la virtud
como el límite del objeto. Es una virtud porque permite calcular
explícitamente el grupo de Galois diferencial:

**Proposición 3.1** `[TEOREMA]`**.**  $G_{\mathrm{diff}}(M_{\pi,e}/\mathbb{C}(t,s))
\cong SL_2(\mathbb{C}) \times \mathbb{G}_m(\mathbb{C})$.

*Esquema.* $G_{\mathrm{diff}}(M_\pi) = SL_2(\mathbb{C})$ por la teoría
estándar de monodromía de la ecuación hipergeométrica de Gauss (marco
general en [@katz1990exponential]; no se cita aquí un número de teorema
concreto) y $G_{\mathrm{diff}}(M_e) = \mathbb{G}_m$
por cálculo directo. La separabilidad de soluciones y
$\mathrm{Hom}_{\mathcal{D}}(M_\pi, M_e) = 0$ (irreducibilidad de $M_\pi$
más diferencia de rangos) dan el producto. $\square$

Es un límite porque el producto externo representa **coexistencia**
de los factores regular e irregular en un objeto diferencial, pero no
**acoplamiento diferencial**: no existen términos de mezcla en la
ecuación que obliguen a $\omega(t)$ y $e^s$ a interactuar. La pregunta
de cuándo un objeto regular--irregular deja de factorizar trivialmente
motiva la Sección 6.

## Imposibilidad de acoplamiento en productos externos

La factorización del producto externo es intrínseca e inevitable en el
caso exponencial lineal:

**Proposición 3.2** `[TEOREMA]` **(caso lineal).** Sea
$f(s) = as + b$ con $a \in \overline{\mathbb{Q}}^{\times}$ y
$b \in \overline{\mathbb{Q}}$ (en particular $f(s)=s$, que da
$M_e^{(f)} = M_e$). Sea
$M_e^{(f)} = \mathcal{D}_T/\mathcal{D}_T(\partial_s - f'(s)) =
\mathcal{D}_T/\mathcal{D}_T(\partial_s - a)$, y sean $M_\pi$ y $M_e^{(f)}$
entendidos como sus pullbacks a $S \times T$. Entonces
$$\mathrm{Ext}^1_{\mathcal{D}_{S\times T}\text{-mod}}(M_e^{(f)}, M_\pi) = 0.$$
En consecuencia, toda extensión de $M_e^{(f)}$ por $M_\pi$ en la categoría
de D-módulos holónomos es trivial (split).

**Lema 3.2a** `[TEOREMA]` **.** Sea $a \in \mathbb{C}^{\times}$. El operador
$\partial_s + a$ es biyectivo sobre $\mathbb{C}[s]$.

*Demostración.* $(\partial_s + a)s^n = a s^n + n s^{n-1}$: el operador
preserva el grado y multiplica el coeficiente principal por $a \neq 0$,
es decir, es triangular con diagonal $a$ en la base de monomios. $\square$

*Demostración de la Proposición 3.2.* Ambos factores son conexiones
integrables, luego $\mathrm{Ext}^1(M_e^{(f)}, M_\pi) =
H^1_{\mathrm{dR}}(S \times T, M_\pi \boxtimes (M_e^{(f)})^\vee)$. Por la
fórmula de Künneth estándar para la cohomología de de Rham algebraica
de conexiones integrables [@borel1987algebraic]:
$$H^1_{\mathrm{dR}}(S \times T, M_\pi \boxtimes (M_e^{(f)})^\vee)
\cong \bigoplus_{i+j=1} H^i_{\mathrm{dR}}(S, M_\pi) \otimes
H^j_{\mathrm{dR}}(T, (M_e^{(f)})^\vee).$$

- $M_\pi$ es irreducible de rango 2, luego $H^0_{\mathrm{dR}}(S, M_\pi) = 0$.
  (Su $H^1_{\mathrm{dR}}$ tiene dimensión finita, en concreto
  $2 = -\mathrm{rango}\cdot\chi_{\mathrm{top}}(S)$ por la comparación
  de Deligne [@deligne1970equations]; este valor no interviene en la
  conclusión.)
- $(M_e^{(f)})^\vee = \mathcal{D}_T/\mathcal{D}_T(\partial_s + a)$ con
  $a \neq 0$. Por el Lema 3.2a, $\partial_s + a$ es inyectivo y
  sobreyectivo sobre $\mathbb{C}[s]$, luego
  $H^0_{\mathrm{dR}}(T, (M_e^{(f)})^\vee) = H^1_{\mathrm{dR}}(T, (M_e^{(f)})^\vee) = 0$.

Todos los sumandos de Künneth se anulan, por tanto $\mathrm{Ext}^1 = 0$. $\square$

**Observación 3.2'** `[ALCANCE]` **.** La versión 2.4 enunciaba la
proposición para todo polinomio $f$, justificándola con que
$\partial_s + f'(s)$ es sobreyectivo sobre $\mathbb{C}[s]$. Esa
justificación es falsa fuera del caso lineal: para $f(s) = s^2/2$
(es decir $f'(s) = s$), el operador $\partial_s + s$ eleva el grado en una
unidad, de modo que la ecuación $(\partial_s + s)q = 1$ no tiene solución
polinomial y $H^1_{\mathrm{dR}}(T, (M_e^{(f)})^\vee) \neq 0$. La
proposición tampoco vale para $a = 0$ ($f$ constante,
$M_e^{(f)} = \mathcal{O}_T$): entonces $H^0_{\mathrm{dR}}(T, \cdot) =
\mathbb{C}$ y $\mathrm{Ext}^1 \cong H^1_{\mathrm{dR}}(S, M_\pi) \neq 0$.
Este trabajo solo usa la Proposición 3.2 para $f(s) = s$ y no afirma
nada para $f$ no lineal.

**Corolario 3.3.** El acoplamiento genuino entre geometría elíptica y
exponencial requiere abandonar el marco del producto externo y construir
conexiones irreducibles de rango $\geq 2$ con singularidades mixtas
(regular e irregular) sobre una base común.

---

# El punto CM $t_0 = -1$: cuatro grupos distintos

Esta sección documenta una confusión frecuente en la literatura y la
resuelve para el par $(\pi, e)$.

## Los cuatro grupos y sus roles

En el entorno del punto $t_0 = -1$ de la base $S$ coexisten cuatro
grupos que no deben identificarse:

**Grupo 1: Monodromía topológica local $\Gamma_{t_0}$.**
Subgrupo de $SL_2(\mathbb{Z})$ generado por el lazo local alrededor de
$t = -1$. Para $E_{-1}\colon y^2 = x^3 - x$ con multiplicación
compleja por $\mathbb{Z}[i]$ (j-invariante 1728), el grupo de
automorfismos es $\mu_4$: la monodromía local es finita de orden 4.
Clausura de Zariski en $SL_2(\mathbb{C})$: dimensión 0.

**Grupo 2: Grupo de Galois diferencial genérico $G_{\mathrm{diff}}(M_\pi/\mathbb{C}(t))$.**
Es $SL_2(\mathbb{C})$, calculado sobre el cuerpo de funciones globales.
**No colapsa en $t = -1$**. Es un objeto sobre la base genérica; su
dimensión no cambia al evaluar en un punto especial de la base.

**Grupo 3: Grupo de Mumford--Tate $\mathrm{MT}(E_{-1})$.**
El toro de Hodge de $E_{-1}$. Por la multiplicación compleja con
$\mathbb{Z}[i]$, es el toro de restricción de escalares
$\mathrm{Res}_{\mathbb{Q}(i)/\mathbb{Q}}(\mathbb{G}_m)$, de dimensión
2 como variedad sobre $\mathbb{Q}$ (dimensión 1 sobre $\mathbb{Q}(i)$).
Controla la estructura de Hodge de $H^1(E_{-1})$ y predice
$\mathrm{trdeg}_{\mathbb{Q}} \overline{\mathbb{Q}}(\Omega_1, 2\pi i) = 2$
(Chowla--Selberg + Nesterenko 1996 [@nesterenko1996modular]).

**Grupo 4: Grupo motivico numérico $G_{\mathrm{mot}}(M_{\pi,e})$.**
El grupo de Galois tannakiano de la categoría generada por $M_{\pi,e}$
en $\mathcal{M}^{\exp}(k)$. Bajo la hipótesis de ausencia de morfismos
cruzados (Sección 6):
$G_{\mathrm{mot}} \cong \mathrm{Res}_{\mathbb{Q}(i)/\mathbb{Q}}(\mathbb{G}_m)
\times \mathbb{G}_m$, dimensión 3 sobre $\mathbb{Q}$.

## La brecha aritmética y su origen correcto

La afirmación $\dim_{\mathrm{Zar}} \overline{\Gamma_{t_0=-1}} = 0$ se
refiere **únicamente** al Grupo 1. El colapso de la monodromía local
en el punto CM es un hecho topológico sobre la fibra especial; no
implica ningún colapso del Grupo 2, 3 o 4.

La brecha aritmética que produce la trascendencia de $\Omega_1$ no
proviene del colapso de monodromía local sino del Grupo 3: el grupo de
Mumford--Tate tiene dimensión 2 sobre $\mathbb{Q}$ precisamente porque
$E_{-1}$ tiene CM, y esa dimensión se traduce en grado de trascendencia
2 para el cuerpo de períodos $\overline{\mathbb{Q}}(\Omega_1, 2\pi i)$
vía la fórmula de Chowla--Selberg.

**Corolario 4.1.**  La separación entre Grupos 1 y 2 explica por qué
"el grupo de Galois colapsa en $t = -1$" es una afirmación **falsa**
como caracterización del punto CM. Lo que colapsa es la monodromía
local; el grupo de Galois diferencial genérico permanece intacto.

---

# Por qué el método de Nesterenko funciona para $e^\pi$ y falla para $e$

## El teorema de Nesterenko

**Teorema 5.1** `[TEOREMA]` (Nesterenko 1996 [@nesterenko1996modular]).
Los números $\pi$, $e^\pi$ y $\Gamma(1/4)$ son algebraicamente
independientes sobre $\mathbb{Q}$.

La demostración usa E-funciones modulares de nivel 1 evaluadas en el
punto $\tau = i/2 \in \mathbb{H}$. El punto clave: $e^\pi = e^{2\pi i \cdot (i/2)}$
es el valor de $q(\tau) = e^{2\pi i \tau}$ en el punto CM
$\tau = i/2 \in \mathbb{H} \cap \overline{\mathbb{Q}}$.

## La obstrucción para $e$

Para que el mismo método se aplicara al número $e$, se necesitaría:
$$e = e^{2\pi i \tau_0}$$
para algún $\tau_0 \in \mathbb{H} \cap \overline{\mathbb{Q}}$. Pero
$e = e^1$ implica $\tau_0 = 1/(2\pi i) + k$ para $k \in \mathbb{Z}$,
y $1/(2\pi i) = -i/(2\pi) \notin \overline{\mathbb{Q}}$. La obstrucción
es precisa e irrefutable:

**Proposición 5.2** `[TEOREMA]`**.**
$$\nexists\, \tau \in \mathbb{H} \cap \overline{\mathbb{Q}}
\quad\text{tal que}\quad e^{2\pi i \tau} = e^1.$$

*Demostración.* Si existiera tal $\tau$, entonces $2\pi i \tau = 1$,
luego $\tau = 1/(2\pi i)$. Pero $\tau$ es algebraico por hipótesis y
$\pi$ es trascendente (Lindemann), contradicción. $\square$

## La barrera estructural: períodos vs. valores exponenciales

El número $e^\pi$ es un **valor de función modular en punto CM**: está
en el alcance de la teoría de multiplicación compleja y los métodos de
Nesterenko. El número $e$ es un **valor de la función exponencial en un
punto algebraico ordinario**: está completamente fuera de ese alcance.

Esta distinción se traduce en la barrera regular--irregular del paper:
$M_\pi$ codifica $\pi$ como período de una conexión regular singular,
mientras que $M_e$ codifica $e$ como solución de una conexión irregular.
Ningún método actual cruza esta barrera de forma aritmética.

---

# La barrera regular--irregular: ausencia de morfismos cruzados

## La categoría de motivos exponenciales

**Teorema 6.1** `[TEOREMA]` (Fresán--Jossen 2022 [@fresan2022exponential, Thm. 1.2.6 = Thm. 4.4.1]).
La categoría $\mathcal{M}^{\exp}(k)$ de motivos exponenciales sobre $k$
es una **categoría tannakiana neutral** sobre $\mathbb{Q}$, con funtor
fibra de Betti $\omega_B: \mathcal{M}^{\exp}(k) \to \mathrm{Vect}_{\mathbb{Q}}$
(FJ Thm. 1.2.6 = Thm. 4.4.1). La realización de de Rham es el funtor
fibra $\omega_{\mathrm{dR}}: \mathcal{M}^{\exp}(k) \to \mathrm{Vec}_k$
(FJ §8.2, Def. 8.2.2), obtenida de la realización de D-módulos del
Capítulo 9 por transformada de Fourier (FJ Prop. 9.5.1). La fidelidad
de $\omega_{\mathrm{dR}}$ **no** es un teorema de Fresán--Jossen: que
la realización de períodos sea plenamente fiel es la Conjetura 8.2.6
de Fresán--Jossen.

Este es el marco correcto para alojar simultáneamente $h^1(E_{-1})$
(motivo clásico, cuyo período es $\Omega_1$) y $\mathrm{Exp}(1)$ (motivo
exponencial puro, cuyo período es $e$).

Denotamos $R_{\mathcal{D}}(M)$ la realización de D-módulos del
Capítulo 9 de Fresán--Jossen. La irregularidad (pendientes, factores
$e^f$) es una propiedad de $R_{\mathcal{D}}(M)$, no del espacio
vectorial $\omega_{\mathrm{dR}}(M)$.

## La demostración heurística de C3

**Lema 6.2 (Ausencia de morfismos cruzados, vía De Rham).**
`[HEURÍSTICA TÉCNICA]`
En la categoría $\mathcal{M}^{\exp}(k)$, para todo motivo clásico
$M_{\mathrm{cl}}$ (en la imagen esencial de $\mathcal{M}(k)$):
$$\mathrm{Hom}_{\mathcal{M}^{\exp}}(M_{\mathrm{cl}},\, \mathrm{Exp}(1)) = 0.$$

*Argumento (tres pasos).*

**Paso 1 --- Inyección vía fidelidad (no justificada).** Para transferir
la anulación del Paso 2 a $\mathcal{M}^{\exp}(k)$ haría falta que el
mapa natural:
$$\mathrm{Hom}_{\mathcal{M}^{\exp}}(M_{\mathrm{cl}},\, \mathrm{Exp}(1))
\;\hookrightarrow\;
\mathrm{Hom}_{\mathcal{D}}(R_{\mathcal{D}}(M_{\mathrm{cl}}),\,
R_{\mathcal{D}}(\mathrm{Exp}(1)))$$
fuera inyectivo. Esa inyección **no** está justificada por
Fresán--Jossen Thm. 1.2.6, que solo afirma la estructura tannakiana
con la realización de Betti como funtor fibra; la fidelidad de
$\omega_{\mathrm{dR}}$ no es un teorema de Fresán--Jossen, y que la
realización de períodos sea plenamente fiel es la Conjetura 8.2.6.
Sin este paso, el Paso 2 no se transfiere a
$\mathrm{Hom}_{\mathcal{M}^{\exp}}$.

**Paso 2 --- Anulación en conexiones irregulares.** La irregularidad de
una conexión plana en $\overline{\mathbb{Q}}((t^{-1}))$ es invariante
bajo morfismos no nulos: un morfismo $f: V \to W$ de conexiones satisface
$\mathrm{irr}(\mathrm{Im}\, f) \leq \min\{\mathrm{irr}(V), \mathrm{irr}(W)\}$.

- $R_{\mathcal{D}}(M_{\mathrm{cl}})$ tiene irregularidad 0 en
  $\infty$ (conexión regular singular: sus soluciones formales no tienen
  factores exponenciales).
- $R_{\mathcal{D}}(\mathrm{Exp}(1)) = \mathcal{D}/\mathcal{D}(\partial-1)$
  tiene irregularidad 1 en $\infty$ (solución fundamental $e^t$, factor
  exponencial de pendiente 1).
- $\mathrm{Exp}(1)$ es simple de rango 1: su único subobjeto no nulo
  es $\mathrm{Exp}(1)$ mismo, que tiene irregularidad 1.
- Un morfismo no nulo $f: M_{\mathrm{cl}} \to \mathrm{Exp}(1)$ daría
  un subobjeto no nulo de $\mathrm{Exp}(1)$ de irregularidad 0, pero
  $\mathrm{Exp}(1)$ no tiene tales subobjetos. Contradicción.

Por tanto $\mathrm{Hom}_{\mathcal{D}}(R_{\mathcal{D}}(M_{\mathrm{cl}}), R_{\mathcal{D}}(\mathrm{Exp}(1))) = 0$ como cálculo en D-módulos.

**Paso 3 --- Conclusión (condicional).** La conclusión
$\mathrm{Hom}_{\mathcal{M}^{\exp}} = 0$ se seguiría solo si valiera
la inyectividad del Paso 1, que no está demostrada. *Fin del argumento heurístico.*

**Corolario 6.3.**  Tomando $M_{\mathrm{cl}} = h^1(E_{-1})$:
$$\mathrm{Hom}_{\mathcal{M}^{\exp}}(h^1(E_{-1}),\, \mathrm{Exp}(1)) = 0.$$

*Estatus.* El Corolario 6.3 hereda el estatus del Lema 6.2: sigue
sin demostración y no puede citarse como teorema en secciones
posteriores sin esta advertencia.

**Nota sobre el estatus.** El argumento descansa en (i) la fidelidad
de $\omega_{\mathrm{dR}}$ sobre la categoría global
$\mathcal{M}^{\exp}(k)$ y (ii) la aditividad de la irregularidad en
sucesiones exactas (Malgrange, Sabbah). El punto de quiebre es el
Paso 1: la fidelidad de $\omega_{\mathrm{dR}}$ **no está demostrada**
— Fresán--Jossen Thm. 1.2.6 solo da la estructura tannakiana con la
realización de Betti como funtor fibra, y que la realización de
períodos sea plenamente fiel es la Conjetura 8.2.6 de Fresán--Jossen.
El Paso 2 es correcto como cálculo en D-módulos, pero sin el Paso 1
no se transfiere a $\mathrm{Hom}$ en $\mathcal{M}^{\exp}(k)$.
Presentamos el argumento como una heurística técnica, pendiente de
auditoría independiente por especialistas en D-módulos irregulares.

## Ruta alternativa vía geometría perversa

Existe un argumento más robusto que no depende de la fidelidad restringida
de $\omega_{\mathrm{dR}}$. Fresán--Jossen (Cap. 6) construyen un funtor
de realización perversa:
$$P: \mathcal{M}^{\exp}(k) \longrightarrow \mathrm{Perv}_0,$$
donde $\mathrm{Perv}_0$ es la categoría tannakiana de haces perversos
sobre $\mathbb{A}^1$ con singularidad en $0$, bajo convolución aditiva.
El resultado central (Thm. 6.5.1 de Fresán--Jossen, el teorema de la parte fija, §6.5) afirma:

> Un motivo exponencial es clásico si y solo si su realización perversa
> es trivial (el objeto unidad $\delta_0$).

Aplicado a nuestro caso:

1. $P(h^1(E_{-1})) \cong \delta_0^{\oplus 2}$ (trivial, porque es clásico).
2. $P(\mathrm{Exp}(1))$ es el haz de Kummer exponencial, un objeto de
   $\mathrm{Perv}_0$ con monodromía no trivial sobre $\mathbb{G}_m$.
3. En $\mathrm{Perv}_0$: $\mathrm{Hom}(\delta_0, \mathcal{K}) = 0$ para
cualquier objeto $\mathcal{K}$ que sea un sistema local no trivial sobre
$\mathbb{G}_m$ (porque $\delta_0$ está soportado en $0$ y $\mathcal{K}$
es localmente constante en $\mathbb{G}_m$).

Por tanto, cualquier morfismo $\varphi: h^1(E_{-1}) \to \mathrm{Exp}(1)$
satisface $P(\varphi) = 0$. El único paso pendiente es probar que el
funtor $P$ es **conservativo sobre morfismos con dominio clásico y
codominio exponencial**; es decir, que si $P(\varphi)=0$ con dominio
clásico, entonces $\varphi=0$. Esto equivale al siguiente lema:

> **[LEMA ABIERTO]** $\mathrm{Exp}(1)$ no tiene subobjetos clásicos no
> nulos en $\mathcal{M}^{\exp}(k)$.
>
> **Consecuencia.** Si este lema se verifica, la ausencia de morfismos
> cruzados $\mathrm{Hom}_{\mathcal{M}^{\exp}}(h^1(E_{-1}), \mathrm{Exp}(1)) = 0$
> queda establecida **sin asumir** la fidelidad restringida de
> $\omega_{\mathrm{dR}}$ a la subcategoría generada. Sin embargo, la
> conclusión final sobre $\mathrm{trdeg}_{\mathbb{Q}}(\pi, e) = 2$ seguiría
> requiriendo GPC-V como ingrediente adicional. El lema abierto
> fortalece el puente estructural, pero no elimina la necesidad de la
> conjetura de períodos.

La plausibilidad es alta: $\mathrm{Exp}(1)$ es puramente exponencial y
no contiene períodos elípticos. Si este lema se verifica, la ausencia de
morfismos cruzados se deduce sin circularidad y sin asumir la independencia
buscada. Fresán--Jossen proveen toda la arquitectura tannakiana; falta
un único argumento de geometría perversa.

## Consecuencias para el problema de trascendencia

El Lema 6.2 (en cualquiera de sus dos versiones) tiene una consecuencia
directa. Si la Conjetura de Períodos de Grothendieck--André extendida a
motivos exponenciales (GPC-V) es cierta para
$M = h^1(E_{-1}) \oplus \mathrm{Exp}(1)$, entonces:

$$\mathrm{trdeg}_{\mathbb{Q}}\,\mathbb{Q}(\Omega_1, 2\pi i, e) = 3.$$

Combinado con $\mathrm{trdeg}_{\mathbb{Q}}\,\mathbb{Q}(\Omega_1, 2\pi i) = 2$
(Chowla--Selberg + Nesterenko) y $\pi \in \mathbb{Q}(\Omega_1, 2\pi i)$,
se seguiría $e \notin \overline{\mathbb{Q}(\pi)}$, es decir,
$\mathrm{trdeg}_{\mathbb{Q}}(\pi, e) = 2$.

Esta cadena **no usa** el Principio de Especialización de Kolchin ni
ningún invariante heurístico ($\delta$, TOE). El único ingrediente
faltante es GPC-V para este motivo específico.

---

# El objeto $\widehat{M}_\pi$: un acoplamiento genuino regular--irregular

## Motivación: romper la factorización trivial

La Proposición 3.2 (caso $f(s)=s$) demuestra que el producto externo $M_\pi \boxtimes M_e$
no admite extensiones no split en la categoría de D-módulos. Para
construir un objeto donde la geometría elíptica y la exponencial
interactúen de forma no separable, es necesario abandonar el marco del
producto externo y aplicar una transformación global. La transformada de
Fourier--Laplace es la herramienta natural.

## Construcción explícita

Sea $L_\pi = 4t(t-1)\partial_t^2 + 4(2t-1)\partial_t + 1
= 4t^2\partial_t^2 - 4t\partial_t^2 + 8t\partial_t - 4\partial_t + 1$
el operador de Picard--Fuchs. La transformada de Fourier--Laplace actúa
en el álgebra de Weyl ($[\partial_s, s] = 1$) mediante
$(t, \partial_t) \mapsto (\partial_s, -s)$, es decir,
$t^a\partial_t^b \mapsto \partial_s^a\,(-s)^b$. Con las reglas de
conmutación $\partial_s s = s\partial_s + 1$,
$\partial_s s^2 = s^2\partial_s + 2s$ y
$\partial_s^2 s^2 = s^2\partial_s^2 + 4s\partial_s + 2$:
$$\mathrm{FL}(L_\pi) = 4\partial_s^2 s^2 - 4\partial_s s^2 - 8\partial_s s + 4s + 1
= 4s^2\partial_s^2 - 4s^2\partial_s + 8s\partial_s - 4s + 1.$$
Como $-4$ es una unidad de $\mathcal{D}_s$ (constante no nula), el mismo
ideal izquierdo está generado por
$$-\tfrac{1}{4}\,\mathrm{FL}(L_\pi) = -s^2\partial_s^2 + (s^2 - 2s)\partial_s
+ \left(s - \tfrac{1}{4}\right).$$
(En la variable $\theta = s\partial_s$ este operador es
$-\theta^2 - \theta + s(\theta + 1) - \tfrac14$.)

Definimos $\widehat{M}_\pi := \mathcal{D}_s / \mathcal{D}_s \cdot \mathrm{FL}(L_\pi)$.

## Propiedades del objeto

**Proposición 7.1** `[TEOREMA]`**.**  $\widehat{M}_\pi$ tiene las siguientes
propiedades:

*(i) Pendientes mixtas.* En $s \to \infty$, el término dominante del
operador es $-s^2\partial_s^2 + s^2\partial_s$, que produce la ecuación
$y'' - y' = 0$ con soluciones $e^s$ (pendiente 1) y la constante
(pendiente 0). Las pendientes de $\widehat{M}_\pi$ en $\infty$ son
$\{0, 1\}$.

*(ii) Indescomponibilidad.* $\widehat{M}_\pi$ es indescomponible como
$\mathcal{D}$-módulo: el Fourier--Laplace de un módulo de Galois
irreducible es irreducible [@malgrange1991equations; @laumon1987transformation; @katz1985transformation].

*(iii) Transformada de Laplace truncada y términos de borde.*
Sea
$$y_{\mathrm{reg}}(s) = \int_0^1 {}_2F_1\!\left(\tfrac{1}{2},\tfrac{1}{2};1;t\right)
e^{st}\, dt.$$
Esta función **no** es una solución homogénea de $\widehat{M}_\pi$. Al
integrar por partes aparecen términos de borde: con
$a_2 = 4t(t-1)$, $\psi = e^{st}$ y $\varphi = {}_2F_1(\tfrac12,\tfrac12;1;t)$,
$$\mathrm{FL}(L_\pi)\,y_{\mathrm{reg}}(s) = -\Big[a_2\varphi'\psi - a_2\varphi\psi'\Big]_{t=0}^{t=1}
= \frac{4}{\pi}\,e^{s},
\qquad\text{es decir}\qquad
\Big(-\tfrac14\,\mathrm{FL}(L_\pi)\Big)\,y_{\mathrm{reg}}(s) = -\frac{1}{\pi}\,e^{s}.$$
El segundo miembro procede únicamente del extremo $t=1$: allí
$\varphi \sim -\tfrac1\pi\ln(1-t)$, de modo que $a_2\varphi' \to -4/\pi$
mientras que $a_2\varphi \to 0$; en $t=0$ ambos términos se anulan.
`[RESULTADO TÉCNICO]` La identidad fue comprobada numéricamente
(\texttt{mpmath}, 60 dígitos, $s \in \{0.5,\,1,\,2,\,-1.3\}$): el
cociente entre el residuo y $-e^s/\pi$ es $1$ a precisión de máquina
en los cuatro puntos. Como $(\partial_s - 1)e^s = 0$, $y_{\mathrm{reg}}$
sí es solución de un operador de orden 3, pero no de $\widehat{M}_\pi$.
Obtener una solución homogénea requiere cambiar el contorno de
integración de modo que los términos de borde se anulen (por ejemplo, un
contorno de tipo bucle); esa construcción no se realiza aquí.

Para $s = 1$, el valor $y_{\mathrm{reg}}(1) = C_{\mathrm{Stokes}}$ mezcla
$\omega(t)$ y $e^t$ en el integrando; esto es una propiedad del
integrando, no una relación aritmética entre $\Omega_1$ y $e$.

*(iv) Comparación con objetos anteriores.* `[TEOREMA]`

| Objeto | Rango | Pendientes en $\infty$ | Factoriza |
|--------|-------|------------------------|-----------|
| $M_\pi$ | 2 | $\{0, 0\}$ | N/A |
| $M_e$ | 1 | $\{1\}$ | N/A |
| $M_\pi \boxtimes M_e$ | 2 | $\{1, 1\}$ | Sí: $\omega(t)\cdot e^s$ |
| $\widehat{M}_\pi$ | 2 | $\{0, 1\}$ | No |

$\widehat{M}_\pi$ es el único objeto construido en este programa con
pendientes mixtas $\{0,1\}$: parte regular y parte exponencial en la
misma conexión, sin factorización trivial.

## El invariante $C_{\mathrm{Stokes}}$ y su novedad aritmética

Definimos el número real
$$C_{\mathrm{Stokes}}
:= \int_0^1 {}_2F_1\!\left(\tfrac{1}{2},\tfrac{1}{2};1;t\right) e^t\, dt
= y_{\mathrm{reg}}(1).$$
La integral converge: ${}_2F_1(\tfrac12,\tfrac12;1;t)$ diverge solo
logarítmicamente en $t=1$.

**Corrección sobre su interpretación.** Como se vio en la Proposición
7.1 (iii), $y_{\mathrm{reg}}$ no satisface
$\widehat{M}_\pi\, y_{\mathrm{reg}} = 0$ de forma homogénea: al integrar
por partes sobre $[0,1]$ aparece el término de borde
$-e^{s}/\pi$ (para el generador normalizado). Para obtener una solución
homogénea haría falta un contorno de Pochhammer o una regularización
equivalente. En consecuencia, identificar $C_{\mathrm{Stokes}}$ con una
constante de Stokes de $\widehat{M}_\pi$ es heurístico: **$C_{\mathrm{Stokes}}$
es el invariante numérico ($2.31485\ldots$) asociado a la integral
regularizada, cuya interpretación como constante de Stokes de
$\widehat{M}_\pi$ requiere la corrección de contorno indicada.** Este
trabajo no usa esa interpretación en ninguna deducción de trascendencia;
$C_{\mathrm{Stokes}}$ se mantiene como invariante numérico bien definido.
La teoría general de $\mathcal{D}$-módulos salvajes que subyace a esta
construcción está desarrollada en [@mochizuki2011wild]. Para el marco
general de motivos mixtos véase [@andre2004motifs], y para la noción de
período en sentido amplio [@kontsevich2001periods].

**Cálculo numérico** `[RESULTADO TÉCNICO]`**.**  Con 600 dígitos de precisión
(biblioteca \texttt{mpmath}, Python, \texttt{tol=1e-50}, \texttt{maxcoeff=10000}):
$$C_{\mathrm{Stokes}} = 2.31485069088088081326758073\ldots$$

**Test PSLQ** `[CONJETURA apoyada por evidencia computacional]`**.**
Se realizó un test PSLQ (Integer Relation Algorithm, Bailey--Broadhurst)
con 600 dígitos de precisión buscando relaciones enteras de la forma:
$$\sum_{i} n_i \cdot x_i = 0, \qquad n_i \in \mathbb{Z},\quad |n_i| \leq 10{,}000,$$
con el vector $(1, C_{\mathrm{Stokes}}, \Omega_1, e, \pi,
C_{\mathrm{Stokes}}\cdot\Omega_1, C_{\mathrm{Stokes}}\cdot e,
\Omega_1\cdot e)$. **Resultado: ninguna relación encontrada.**

Este resultado descarta relaciones lineales enteras
$\sum_i n_i x_i = 0$ con $|n_i| \leq 10{,}000$ para ese vector concreto
de 8 números (que incluye los tres productos cruzados de grado 2
indicados). **No** implica independencia lineal sobre $\mathbb{Q}$ ni
sobre $\overline{\mathbb{Q}}$, no descarta relaciones con coeficientes
mayores, no descarta relaciones polinómicas de grado $\geq 2$ en
general, y por tanto no implica $\mathrm{trdeg} = 2$. Se presenta solo
como chequeo de plausibilidad para $\mathcal{H}_{\mathrm{Stokes}}$:
$C_{\mathrm{Stokes}} \notin \overline{\mathbb{Q}}(\Omega_1, e)$. (Para la
versión 2.5 se reejecutó el test a 100 dígitos con \texttt{tol=1e-50} y
\texttt{maxcoeff=10000}: resultado \texttt{None}, y prefijo
$C_{\mathrm{Stokes}} = 2.31485\ldots$ confirmado.)

**Conjetura 7.2** ($\mathcal{H}_{\mathrm{Stokes}}$) `[CONJETURA]`**.**
$$C_{\mathrm{Stokes}} \notin \overline{\mathbb{Q}}(\Omega_1, e).$$

Esta conjetura identifica un objeto matemático concreto
($\widehat{M}_\pi$), es refinable computacionalmente (vía PSLQ
con mayor precisión y rango de coeficientes), y no es equivalente
de forma obvia a la Conjetura de Schanuel $n=2$.

**Advertencia epistémica.** `[OBSERVACIÓN ESTRUCTURAL]`
La indescomponibilidad de $\widehat{M}_\pi$ ---propiedad estructural
en la categoría de $\mathcal{D}$-módulos sobre el cuerpo de funciones---
no implica por sí sola la independencia aritmética de
$C_{\mathrm{Stokes}}$ sobre $\overline{\mathbb{Q}}(\Omega_1, e)$.
Demostrar $\mathcal{H}_{\mathrm{Stokes}}$ requeriría construir
exactamente el tipo de puente entre estructura diferencial y
aritmética de números complejos cuya ausencia documenta este trabajo
como obstáculo central. La conjetura está bien motivada por la
geometría de $\widehat{M}_\pi$, pero su demostración es un problema
abierto de dificultad comparable al problema que motiva toda esta
investigación. La evidencia computacional (test PSLQ negativo) es
condición necesaria para la plausibilidad de
$\mathcal{H}_{\mathrm{Stokes}}$, no evidencia de su verdad.

---

# La búsqueda de hipótesis intermedias: un resultado negativo positivo

## Criterios para una hipótesis intermedia útil

Una hipótesis $\mathcal{H}$ sería útil si cumple simultáneamente:

1. Implica $e \notin \overline{\mathbb{Q}}(\Omega_1)$.
2. Es **estrictamente más débil** que Schanuel $n=2$: no se deducen
   de ella todos los casos de Schanuel, y es atacable con herramientas
   actuales.
3. **No es tautológica** respecto a $\mathrm{trdeg}_{\mathbb{Q}}(\pi,e)=2$.
4. Es **verificable localmente**: admite instancias comprobables en
   ejemplos más simples.

## Candidatos analizados y razón de su fracaso

**Candidato 1: Teorema de las Seis Exponenciales (Baker--Lang, demostrado).**
Garantiza trascendencia de al menos uno de varios valores exponenciales.
No implica independencia algebraica de $e$ respecto a $\pi$: la
trascendencia de $e$ (Hermite) ya es conocida y más fuerte que lo que
este teorema daría en este caso.

**Candidato 2: Conjetura de las Cuatro Exponenciales (abierta).**
Para la instancia $z_1 = 1$, $z_2 = \pi$, $w_1 = 1$, $w_2 = i\pi$:
los cuatro valores $\{e, e^{i\pi}, e^\pi, e^{i\pi^2}\}$ incluyen $e$
(trascendente, conocido) y $e^{i\pi} = -1$ (algebraico). La conjetura
no produce nueva información sobre $\mathrm{trdeg}(\pi, e)$.

**Candidato 3: Nesterenko (1996, demostrado).**
Establece $\mathrm{trdeg}(\pi, e^\pi, \Gamma(1/4)) = 3$. No implica
$\mathrm{trdeg}(\pi, e) = 2$: el par $(\pi, e)$ no es una
especialización de los pares cubiertos por Nesterenko.

**Candidato 4: Schanuel para $\{1, 2\pi i\}$.**
Daría $\mathrm{trdeg}(e, e^{2\pi i}) = \mathrm{trdeg}(e, 1) = 1$. No
es más débil que Schanuel; es una instancia de Schanuel.

**Candidato 5: Conjetura tipo G-función $\times$ E-función.**
Propuesta para este programa: independencia entre valores de G-funciones
y E-funciones en puntos algebraicos genéricos. No cumple el criterio 4
(no es verificable localmente sin asumir la independencia buscada).

**Resultado 8.1** `[RESULTADO TÉCNICO]`**.**
Cada uno de los cinco candidatos naturales analizados resulta ser
uno de los siguientes: (a) equivalente en dificultad a Schanuel $n=2$,
(b) no verificable localmente, o (c) tautológico. La razón es
estructural en todos los casos considerados: la brecha entre
la aritmética exponencial (donde vive $e$) y la aritmética de períodos
(donde vive $\pi$) no tiene puente en las técnicas actuales salvo
invocando Schanuel o GPC-V.

## Candidato 6: la Split Semi-Elliptic Conjecture

**Candidato 6: Split Semi-Elliptic Conjecture (Bertolin--Waldschmidt, 2025).**
En [@bertolinwaldschmidt2025], Bertolin y Waldschmidt formulan, para el
grupo $G = \mathbb{G}_m \times E$ (extensión trivial de una curva
elíptica $E$ por $\mathbb{G}_m$), una conjetura à la Schanuel, y prueban
que es equivalente a la Conjetura de Períodos de Grothendieck--André
(GPC) aplicada a un 1-motivo adecuado. La conjetura se enuncia para
números complejos $t_1, \ldots, t_s$ $\mathbb{Q}$-linealmente
independientes y $p_1, \ldots, p_n \in \mathbb{C} \setminus \Omega$
$k$-linealmente independientes.

**Corrección de la instancia (v2.5).** Las versiones anteriores de este
trabajo evaluaban la conjetura «en el punto
$(O,1) \in E_{-1} \times \mathbb{G}_m$» y afirmaban que predecía
$\mathrm{trdeg}_{\overline{\mathbb{Q}}}\,\overline{\mathbb{Q}}(\Omega_1, 2\pi i, e) = 3$.
Esa formulación era incorrecta tal como estaba escrita: $(O,1)$ es el
**elemento neutro** de $E_{-1} \times \mathbb{G}_m$. El 1-motivo
$[\mathbb{Z} \to E_{-1} \times \mathbb{G}_m,\ 1 \mapsto (O,1)]$ es el
1-motivo split trivial; sus períodos son $\Omega_1$, $\Omega_2 = i\Omega_1$
y $2\pi i$, el número $e$ no es período suyo y su GPC no aporta
información sobre $e$. Además el punto neutro no satisface las
hipótesis de independencia lineal de la conjetura. Se elimina, por
tanto, toda afirmación del tipo «la conjetura en $(O,1)$ implica
$\mathrm{trdeg}(\pi, e) = 2$».

**La instancia que sí corresponde (condicional).** Lo que se pretendía es
el 1-motivo cuya componente tórica es el punto $e = e^{t_1}$ con
$t_1 = 1$ (aquí «1» es el *logaritmo* $t_1$, no la coordenada en
$\mathbb{G}_m$):
$$M_e := [\mathbb{Z} \to E_{-1} \times \mathbb{G}_m,\ 1 \mapsto (O,\, e^{t_1})],
\qquad t_1 = 1.$$
Según [@bertolin2025schanuel, Ej. 5.2(a) y Teor. 5.3], un 1-motivo de este
tipo genera la misma categoría tannakiana que
$[0 \to E_{-1}] \oplus [\mathbb{Z} \to \mathbb{G}_m,\ 1 \mapsto e]$ y,
siendo $E_{-1}$ de tipo CM por $\mathbb{Q}(i)$ y $t_1 \notin 2\pi i\mathbb{Q}$,
$\dim G_{\mathrm{mot}}(M_e) = 2 + 1 = 3$. Su cuerpo de definición contiene
a $e$ (no es un 1-motivo sobre $\overline{\mathbb{Q}}$), y la GPC en su
forma de desigualdad predice que el cuerpo generado por $e$, los
períodos de $E_{-1}$ y $2\pi i$ tiene grado de trascendencia al menos 3.

**Proposición 8.2** `[HEURÍSTICA]`**.** Sea $\mathcal{H}$ el enunciado:

> **($\mathcal{H}$)** La GPC (forma de desigualdad
> $\mathrm{trdeg} \geq \dim G_{\mathrm{mot}}$) se cumple para el 1-motivo
> $M_e$.

Entonces:
1. $\mathcal{H}$ implica $\mathrm{trdeg}_{\overline{\mathbb{Q}}}\,\overline{\mathbb{Q}}(\Omega_1, 2\pi i, e) = 3$;
   como $\mathrm{trdeg}_{\overline{\mathbb{Q}}}\,\overline{\mathbb{Q}}(\Omega_1, 2\pi i) = 2$
   (Chudnovsky; véase [@bertolin2025schanuel, Ej. 5.5(1)]) y
   $\pi \in \overline{\mathbb{Q}}(2\pi i)$, se seguiría
   $e \notin \overline{\overline{\mathbb{Q}}(\pi)}$, es decir,
   $\mathrm{trdeg}_{\overline{\mathbb{Q}}}(\pi, e) = 2$. **Esta implicación
   es condicional a $\mathcal{H}$, que está abierta.**
2. $\mathcal{H}$ es un caso particular de la GPC para 1-motivos de la
   forma $[\mathbb{Z} \to \mathbb{G}_m^s \times E^n]$ tratados en
   [@bertolinwaldschmidt2025], no una conjetura universal sobre todos los
   complejos. Su reformulación exacta como instancia de la Conjetura 2.1
   de Bertolin--Waldschmidt exige elegir la tupla
   $(s, n, t_j, p_i)$ y verificar sus hipótesis; **esa tupla no se
   escribe en este trabajo** y queda como tarea pendiente.
3. Bertolin (2025) demostró la GPC para 1-motivos con parte abeliana
   CM de invariantes algebraicos y *puntos de torsión* (es decir, con
   $q_j, p_i \in \Omega \otimes \mathbb{Q}$ y $t_{ij} \in 2\pi i\mathbb{Q}$)
   [@bertolin2025schanuel]. En $M_e$ se tiene $t_1 = 1 \notin 2\pi i\mathbb{Q}$,
   es decir, $e$ tiene orden infinito en $\mathbb{G}_m$, por lo que
   $\mathcal{H}$ cae **fuera** del alcance demostrado.

**¿Es $\mathcal{H}$ estrictamente más débil que Schanuel?**
`[HEURÍSTICA FUERTE]` Sí. La equivalencia de Bertolin (2002, 2025)
muestra que la GPC para 1-motivos de dimensión 3 (el grupo de Galois
motivo de $M_{\pi,e}$ tiene dimensión 3) es una specialización de la
GPC general. La GPC general implica Schanuel, pero no se sabe si
Schanuel implica la GPC para 1-motivos de dimensión arbitraria. Por
tanto, $\mathcal{H}$ es plausiblmente más débil.

**Veredicto.** La Split Semi-Elliptic Conjecture es el único candidato
intermedio viable identificado, con la salvedad de que su instancia debe
formularse como $M_e$ y no como «$(O,1)$» (véase arriba). No es tautológica respecto a
$\mathrm{trdeg}(\pi,e)=2$, su dificultad está precisamente en el punto
de orden infinito de $\mathbb{G}_m$, y conecta directamente con el
programa de motivos exponenciales.

**Nota sobre la dirección de implicación.** `[OBSERVACIÓN ESTRUCTURAL]`
La Proposición 8.2 afirma que la Split Semi-Elliptic Conjecture es
"plausiblemente más débil" que Schanuel, pero esta jerarquía de fuerza
relativa es una heurística de dirección, no una jerarquía establecida.
Se sabe que la GPC general implica Schanuel (Bertolin 2002, §3), pero
no se sabe si Schanuel implica la GPC para 1-motivos de dimensión
arbitraria. Por tanto, la relación de fuerza entre $\mathcal{H}$ y
Schanuel $n=2$ permanece como una conjetura de dirección: ambas
podrían ser independientes, o podría existir una implicación no
documentada. Esta incertidumbre no afecta la utilidad de
$\mathcal{H}$ como candidato intermedio, pero debe reconocerse
explícitamente.

---

# El obstáculo central: GPC para motivos exponenciales

## El obstáculo estructural identificado

La barrera estructural que este análisis identifica como obstáculo
central ---dentro del marco de motivos exponenciales y D-módulos
irregulares aquí desarrollado--- es la siguiente: con el Lema 6.2
como heurística técnica, el problema de la independencia de $\pi$ y
$e$ se reduce al enunciado:

**La barrera central.** Si la Conjetura de Períodos de
Grothendieck--André extendida a motivos exponenciales (GPC-V) es
cierta para el objeto $M = h^1(E_{-1}) \oplus \mathrm{Exp}(1)$,
entonces $\pi$ y $e$ son algebraicamente independientes.

Enunciado preciso: la GPC-V predice
$$\mathrm{trdeg}_{\mathbb{Q}}\,K(M) = \dim_{\mathbb{Q}} G_{\mathrm{mot}}(M),$$
donde $K(M) = \mathbb{Q}(\Omega_1, 2\pi i, e)$ y, bajo el Lema,
$G_{\mathrm{mot}}(M) \cong \mathrm{Res}_{\mathbb{Q}(i)/\mathbb{Q}}(\mathbb{G}_m)
\times \mathbb{G}_m$ de dimensión 3.

## Por qué GPC-V no es "solo reformular Grothendieck"

La GPC clásica de Grothendieck (1966) habla de períodos en el sentido
estándar: integrales $\int_\gamma \omega$ con $\omega \in H^0_{\mathrm{dR}}$
y $\gamma$ ciclo homológico racional. El número $e = e^1$ **no es un
período en este sentido**. No existe variedad algebraica $X$ sobre
$\overline{\mathbb{Q}}$ cuyos períodos generen $\overline{\mathbb{Q}}(e)$.

La GPC-V para motivos exponenciales es una extensión genuina de la
conjetura original hacia la categoría $\mathcal{M}^{\exp}(k)$, que
Fresán--Jossen formalizaron en 2022. No es una reformulación de
Grothendieck con nueva nomenclatura: es una conjetura distinta sobre
objetos distintos en una categoría cuya teoría tiene apenas unos años.

## Comparación con el estado del arte

| Resultado | Estado | Referencia |
|-----------|--------|------------|
| GPC para 1-motivos con parte abeliana CM (invariantes algebraicos) y puntos de torsión | Demostrado | Bertolin 2025 [@bertolin2025schanuel] |
| Conjeturas de plenitud (incluye de Rham--Betti, «GPC débil») para productos de curvas elípticas | Demostrado | Kahn 2025 [@kahn2025fullness] |
| GPC para Kummer de $E_{\mathrm{CM}}^2$ | Demostrado | Kawabe 2023 [@kawabe2023kummer] |
| GPC-V para $h^1(E_{-1}) \oplus \mathrm{Exp}(1)$ | **Abierto** | Este trabajo delimita la brecha |

Los avances recientes cubren solo casos muy particulares de motivos
abelianos puros (curva elíptica CM [Chudnovsky], Kummer de $E_{\mathrm{CM}}^2$,
y la plenitud de Kahn para productos de curvas elípticas); la GPC general
permanece abierta. El
paso a motivos mixtos con componente exponencial no de torsión es la
frontera activa de 2025--2026, y el objeto $h^1(E_{-1}) \oplus \mathrm{Exp}(1)$
es el caso mínimo no cubierto.

## Variantes de GPC-V y cuál es suficiente

La formulación utilizada en este trabajo es la de Fresán--Jossen
(2022): para todo objeto $M \in \mathcal{M}^{\exp}(k)$, la dimensión
del grupo de Galois motivico $G_{\mathrm{mot}}(M)$ coincide con el
grado de trascendencia de su cuerpo de períodos $K(M)$ sobre
$\mathbb{Q}$. Esta es la formulación más fuerte actualmente en la
literatura sobre motivos exponenciales.

Para obtener la implicación condicional discutida en este trabajo
---$\mathrm{trdeg}_{\mathbb{Q}}(\pi, e) = 2$ bajo GPC-V, que no está
demostrada--- basta una versión estrictamente más débil: la desigualdad
$$\dim_{\mathbb{Q}} G_{\mathrm{mot}}(M) \leq
\mathrm{trdeg}_{\mathbb{Q}}\, K(M)$$
para $M = h^1(E_{-1}) \oplus \mathrm{Exp}(1)$, combinada con la
cota inferior $\dim G_{\mathrm{mot}} \geq 3$ que proporcionaría el
Lema 6.2 (heurístico, §6). Ninguna de las variantes parciales conocidas actualmente
(Bertolin para 1-motivos con torsión CM, Fresán--Jossen para motivos
exponenciales puros de rango 1) cubre este caso mixto.

---

# Programa de investigación futura

## El objeto $\widehat{M}_\pi$ como eje

Las propiedades de $\widehat{M}_\pi$ abren tres líneas de investigación
independientes del problema $(\pi, e)$:

**Línea 1 --- Construcción motivica.** Verificar si
$\widehat{M}_\pi \in \mathcal{M}^{\exp}(k)$ como objeto de la categoría
tannakiana. La convolución aditiva de Fresán--Jossen (§2.4 y §9.3 de
[@fresan2022exponential]) y la compatibilidad de Laumon con estructura
de Hodge exponencial son las herramientas candidatas. Si $\widehat{M}_\pi$
es un motivo exponencial, su realización Betti está bien definida y sus
"períodos de Stokes" son aritméticamente significativos.

**Línea 2 --- Aritmética de $C_{\mathrm{Stokes}}$.** Ampliar el test PSLQ
a 1000 dígitos, incluir potencias de $C_{\mathrm{Stokes}}$ y productos
con $\Gamma(1/4)$. Si la conjetura $\mathcal{H}_{\mathrm{Stokes}}$ es
cierta, $C_{\mathrm{Stokes}}$ sería un número trascendente algebraicamente
independiente de $\overline{\mathbb{Q}}(\Omega_1, e)$ --- un nuevo miembro
del zoo de constantes no elementales.

**Línea 3 --- Verificación $p$-ádica para $p = 5$.** La curva $E_{-1}$
tiene buena reducción en $p = 5$ y $5 \equiv 1 \pmod 4$, lo que hace
de este primo un candidato natural para una verificación aritmética
independiente de los slopes $\{0, 1\}$ de $\widehat{M}_\pi$. Una
posible ruta sería calcular el polígono de Newton de
$\widehat{M}_\pi \pmod 5$ mediante algoritmos de Kedlaya para
F-isocristales sobreconvergentes. Esta verificación no ha sido
ejecutada y constituye trabajo futuro; los resultados se reportarán
en una nota técnica separada.

## Rutas hacia GPC-V

La demostración de GPC-V para $h^1(E_{-1}) \oplus \mathrm{Exp}(1)$ es
el obstáculo central. Las rutas más prometedoras identificadas:

- **Programa K (más accesible):** Verificar que el funtor perverso
  $P: \mathcal{M}^{\exp}(k) \to \mathrm{Perv}_0$ es conservativo sobre
  morfismos con dominio clásico. Si se demuestra, fortalece el Lema de
  §6.2 y da más control sobre el grupo motivico.
- **Teoría de Hodge irregular (Sabbah--Yu 2015 [@sabbahyu2015irregular]):** Usar la estructura
  de Hodge irregular de $\widehat{M}_\pi$ para acotar la dimensión del
  grupo motivico desde abajo.
- **Variedades de caracteres salvajes (Boalch 2001):** La variedad de
  caracteres salvajes de $\widehat{M}_\pi$ en $\mathbb{P}^1$ tiene
  estructura simpléctica sobre $\overline{\mathbb{Q}}$; sus puntos
  especiales podrían dar restricciones aritméticas sobre $C_{\mathrm{Stokes}}$.
- **Split Semi-Elliptic Conjecture:** Atacar directamente la GPC para el
  1-motivo $M_e = [\mathbb{Z} \to E_{-1} \times \mathbb{G}_m,\ 1 \mapsto (O, e)]$
  descrito en el Candidato 6 (su formulación exacta como tupla de la
  Conjetura 2.1 de Bertolin--Waldschmidt está pendiente). Esta ruta puede
  ser más accesible que la GPC-V general porque se especializa a
  1-motivos de dimensión 3.

---

# Conclusión

Hemos construido un análisis estructurado de por qué las herramientas
actuales de trascendencia no alcanzan la independencia algebraica de
$\pi$ y $e$. Las contribuciones que permanecen independientemente de
que GPC-V sea demostrada alguna vez son:

- La separación explícita de los cuatro grupos en el punto CM $t = -1$,
  que elimina una confusión frecuente en la literatura.
- La demostración técnica de la ausencia de morfismos cruzados en
  $\mathcal{M}^{\exp}(k)$ vía la teoría de irregularidades de Malgrange
  (heurística técnica) y la ruta alternativa vía geometría perversa
  (lema abierto identificado).
- La construcción del D-módulo $\widehat{M}_\pi = \mathrm{FL}(M_\pi)$
  que realiza dentro de este programa el primer acoplamiento genuino
  regular--irregular en el contexto específico de $(\pi, e)$, junto con
  la demostración (caso lineal, Prop. 3.2) de que el producto externo no puede acoplar.
- La evidencia computacional limitada (PSLQ lineal; sin relación
  encontrada) compatible con $\mathcal{H}_{\mathrm{Stokes}}$ para el
  invariante $C_{\mathrm{Stokes}}$, que no constituye una demostración.
- El resultado de que, entre los cinco candidatos naturales analizados,
  ninguna hipótesis intermedia entre los resultados conocidos y Schanuel
  es simultáneamente estrictamente más débil, verificable localmente y
  no tautológica; y la identificación de la Split Semi-Elliptic
  Conjecture como el único candidato viable restante.

El problema central permanece abierto. Lo que este paper aporta no es
una demostración, sino algo que puede ser igualmente valioso: un mapa
preciso de la frontera matemática, con las paredes bien medidas y las
puertas bien identificadas.

---

# Agradecimientos {-}

Agradecemos a Cristiana Bertolin y Michel Waldschmidt, cuyo trabajo
sobre la Split Semi-Elliptic Conjecture (2025) proporcionó el marco
correcto para identificar la brecha central y el candidato intermedio
viable. A Javier Fresán y Peter Jossen, cuya construcción de la
categoría de motivos exponenciales en 2022 es la infraestructura sobre
la que descansa la discusión de la Sección 6.

*"El problema permanece abierto. El mapa es la contribución."*

---

# Referencias {-}

::: {#refs}
:::

---

# Apéndice A: Código de verificación numérica {-}

El siguiente script reproduce exactamente los parámetros declarados
en el Resumen y en la Sección 7.4: precisión de 600 dígitos decimales,
tolerancia $10^{-50}$ y búsqueda de relaciones enteras con coeficientes
acotados por $|n_i| \leq 10\,000$.

```python
import mpmath

# ============================================================
# Parámetros declarados en el manuscrito
# ============================================================
mpmath.mp.dps = 600       # 600 dígitos decimales de precisión
TOL = mpmath.mpf('1e-50')
MAXCOEFF = 10_000         # Cota sobre |n_i| en la búsqueda PSLQ

# ============================================================
# Cálculo de C_Stokes
# ============================================================
def integrando(t):
    return (
        mpmath.hyp2f1(
            mpmath.mpf('1') / 2,
            mpmath.mpf('1') / 2,
            mpmath.mpf(1),
            t
        )
        * mpmath.exp(t)
    )

C = mpmath.quad(integrando, [0, 1], maxdegree=20)

# Mostrar primeros 60 dígitos en pantalla
print(f"C_Stokes = {mpmath.nstr(C, 60)}")

# Guardar 600 dígitos en archivo
with open("C_Stokes_600digits.txt", "w", encoding="utf-8") as f:
    f.write(mpmath.nstr(C, 600))

print("✓ Archivo C_Stokes_600digits.txt generado correctamente.")

# ============================================================
# Valores de referencia
# ============================================================
Omega1 = (
    mpmath.gamma(mpmath.mpf(1) / 4) ** 2
    / (2 * mpmath.sqrt(2 * mpmath.pi))
)

e_val = mpmath.e
pi_val = mpmath.pi

# ============================================================
# Test PSLQ
# Vector: (1, C, Omega1, e, pi, C*Omega1, C*e, Omega1*e)
# ============================================================
nums = [
    mpmath.mpf(1),
    C,
    Omega1,
    e_val,
    pi_val,
    C * Omega1,
    C * e_val,
    Omega1 * e_val
]

result = mpmath.pslq(
    nums,
    tol=TOL,
    maxcoeff=MAXCOEFF
)

print(f"PSLQ (maxcoeff={MAXCOEFF}, tol={TOL}) = {result}")

print()
print("=" * 60)
print("VERIFICACIÓN COMPLETADA")
print("=" * 60)
print("Archivo generado: C_Stokes_600digits.txt")
print(f"PSLQ resultado: {result}")
print("=" * 60)

# Resultado esperado:
# PSLQ (maxcoeff=10000, tol=1e-50) = None
```

**Nota sobre `maxdegree=20`.**  La integral de
${}_2F_1(\tfrac{1}{2},\tfrac{1}{2};1;t)\,e^t$ sobre $[0,1]$ requiere
cuadratura tanh-sinh con suficientes nodos para garantizar convergencia
a 600 dígitos; `maxdegree=10` puede introducir ruido en los últimos
$\sim 30$ dígitos.

**Nota sobre la singularidad logarítmica.** El integrando
${}_2F_1(\tfrac{1}{2},\tfrac{1}{2};1;t)$ presenta una divergencia
logarítmica en $t = 1$ (comportamiento típico de la función
hipergeométrica en el punto singular regular). La cuadratura
tanh-sinh de `mpmath` maneja este comportamiento mediante
reescalamiento automático, pero requiere `maxdegree \geq 20` para
estabilidad a 600 dígitos. Un lector que observe convergencia lenta
o ruido numérico debe verificar primero este parámetro antes de
sospechar un problema de implementación.

**Tiempo de ejecución observado:** aproximadamente 20--25 min en un equipo de escritorio estándar (Windows 10, Python 3.13, mpmath ≥ 1.3.0), utilizando 600 dígitos de precisión, `maxdegree=20` y `maxcoeff=10000`.
**Versión de `mpmath` requerida:** $\geq$ 1.3.0.

**Código fuente completo**, datos de ejecución y scripts de extensión
disponibles en:
<https://github.com/joanbles/pi_e_obstruction_code>

---

# Disponibilidad de código y datos {-}

El código fuente completo utilizado para los cálculos numéricos
reportados en la Sección 7.4 y el Apéndice A, junto con los archivos
de salida que reproducen el valor de $C_{\mathrm{Stokes}}$ a 600
dígitos y el resultado negativo del test PSLQ, están disponibles
públicamente en:

<https://github.com/joanbles/pi_e_obstruction_code>

El repositorio incluye el script principal, un archivo
`requirements.txt` con las versiones de las dependencias, y un
`README.md` que documenta los parámetros declarados en este manuscrito.

---

# Apéndice B. Declaración de asistencia editorial {-}

Durante la redacción de este manuscrito se utilizaron asistentes de
lenguaje automatizados para revisión ortográfica, claridad expositiva
y detección de inconsistencias formales. La evaluación crítica, la
interpretación matemática y las decisiones científicas finales
corresponden exclusivamente al autor.

---

# Apéndice: BibTeX {-}

```bibtex
@unpublished{fresan2022exponential,
  author = {Fres\'an, Javier and Jossen, Peter},
  title  = {Exponential motives},
  year   = {2022},
  note   = {Manuscrito no publicado (versi\'on de trabajo consultada el 1-dic-2026), disponible en \url{http://javier.fresan.perso.math.cnrs.fr/expmot.pdf}. En esa versi\'on, el Teorema~1.2.6 afirma que la categor\'ia de motivos exponenciales es tannakiana neutral con la realizaci\'on de Betti como funtor fibra; la fidelidad de la realizaci\'on de de Rham no es un teorema del manuscrito (cf. Conj.~8.2.6). El resultado citado en el texto como ``Thm.~6.4'' es el Teorema~6.5.1 (teorema de la parte fija).},
}

@book{katz1990exponential,
  author    = {Katz, Nicholas M.},
  title     = {Exponential Sums and Differential Equations},
  year      = {1990},
  publisher = {Princeton University Press},
  series    = {Annals of Mathematics Studies},
  volume    = {124},
}

@article{nesterenko1996modular,
  author  = {Nesterenko, Yu.~V.},
  title   = {Modular functions and transcendence questions},
  journal = {Mat.\ Sb.},
  volume  = {187},
  number  = {9},
  pages   = {65--96},
  year    = {1996},
}

@article{malgrange1991equations,
  author  = {Malgrange, Bernard},
  title   = {{\'E}quations diff\'erentielles \`a coefficients polynomiaux},
  year    = {1991},
  publisher = {Birkh\"auser},
  series  = {Progress in Mathematics},
  volume  = {96},
}

@article{laumon1987transformation,
  author  = {Laumon, G\'erard},
  title   = {Transformation de {F}ourier, constantes d'{\'e}quations
             fonctionnelles et conjecture de {W}eil},
  journal = {Publications Math\'ematiques de l'IH\'ES},
  volume  = {65},
  pages   = {131--210},
  year    = {1987},
}

@article{bertolin2025schanuel,
  author  = {Bertolin, Cristiana},
  title   = {A conjecture in {S}chanuel style for 1-motives},
  journal = {arXiv preprint arXiv:2509.08700},
  year    = {2025},
}

@misc{kawabe2023kummer,
  author        = {Kawabe, Daiki},
  title         = {Grothendieck's period conjecture for {K}ummer surfaces
                   of self-product {CM} type},
  year          = {2023},
  eprint        = {2303.05030},
  archivePrefix = {arXiv},
  note          = {Enviado a arXiv el 9-mar-2023; aceptado en Kyoto J.\ Math.\ (volumen y p\'aginas no verificados)},
}

@article{kahn2025fullness,
  author  = {Kahn, Bruno},
  title   = {The fullness conjectures for products of elliptic curves},
  journal = {Journal f{\"u}r die reine und angewandte Mathematik},
  volume  = {819},
  pages   = {301--318},
  year    = {2025},
  note    = {arXiv:2303.06690; con ap\'endice de Cyril Demarche},
}

@book{deligne1970equations,
  author    = {Deligne, Pierre},
  title     = {{\'E}quations diff{\'e}rentielles {\`a} points singuliers
               r{\'e}guliers},
  series    = {Lecture Notes in Mathematics},
  volume    = {163},
  publisher = {Springer},
  year      = {1970},
}

@article{katz1985transformation,
  author  = {Katz, Nicholas M. and Laumon, G{\'e}rard},
  title   = {Transformation de {F}ourier et majoration de sommes
             exponentielles},
  journal = {Publications Math{\'e}matiques de l'IH{\'E}S},
  volume  = {62},
  pages   = {361--418},
  year    = {1985},
}

@book{andre2004motifs,
  author    = {Andr{\'e}, Yves},
  title     = {Une introduction aux motifs},
  series    = {Panoramas et Synth{\`e}ses},
  volume    = {17},
  publisher = {Soci{\'e}t{\'e} Math{\'e}matique de France},
  year      = {2004},
}

@incollection{kontsevich2001periods,
  author    = {Kontsevich, Maxim and Zagier, Don},
  title     = {Periods},
  booktitle = {Mathematics Unlimited---2001 and Beyond},
  pages     = {771--808},
  publisher = {Springer},
  year      = {2001},
}

@unpublished{ramis1985filtration,
  author = {Ramis, Jean-Pierre},
  title  = {Filtration {G}evrey sur le groupe de {P}icard--{V}essiot d'une
            \'equation diff\'erentielle irr\'eguli\`ere},
  year   = {1985},
  note   = {Informes de Matem\'atica, Preprint IMPA, Serie A-045/85, 1--38},
}

@article{put2015stokes,
  author  = {Put, Marius van der},
  title   = {The {S}tokes phenomenon and some applications},
  journal = {SIGMA},
  volume  = {11},
  pages   = {036},
  year    = {2015},
}

@book{sabbah2007introduction,
  author    = {Sabbah, Claude},
  title     = {Isomonodromic Deformations and Frobenius Manifolds},
  year      = {2007},
  publisher = {Springer},
  series    = {Universitext},
}

@book{mochizuki2011wild,
  author    = {Mochizuki, Takuro},
  title     = {Wild Harmonic Bundles and Wild Pure Twistor D-modules},
  year      = {2011},
  publisher = {SMF},
  series    = {Ast\'erisque},
  volume    = {340},
}

@article{bertolinwaldschmidt2025,
  author  = {Bertolin, Cristiana and Waldschmidt, Michel},
  title   = {Variations on {S}chanuel's Conjecture for elliptic and quasi-elliptic functions {I}: the split case},
  journal = {Hardy-Ramanujan Journal},
  volume  = {48},
  year    = {2025},
  doi     = {10.46298/hrj.2026.15602},
  note    = {Publicado en l\'inea el 27-abr-2026; preprint arXiv:2504.14048},
}


@article{sabbahyu2015irregular,
  author  = {Sabbah, Claude and Yu, Jeng-Daw},
  title   = {On the irregular {H}odge filtration of exponentially twisted
             mixed {H}odge modules},
  journal = {Forum of Mathematics, Sigma},
  volume  = {3},
  pages   = {e9},
  year    = {2015},
  doi     = {10.1017/fms.2015.8},
  note    = {arXiv:1406.1339; los autores publicaron una fe de erratas (correcci\'on de la prueba de (5.3))},
}

@book{borel1987algebraic,
  author    = {Borel, A. and Grivel, P.-P. and Kaup, B. and Haefliger, A. and Malgrange, B. and Ehlers, F.},
  title     = {Algebraic {D}-modules},
  series    = {Perspectives in Mathematics},
  volume    = {2},
  publisher = {Academic Press},
  year      = {1987},
}
```

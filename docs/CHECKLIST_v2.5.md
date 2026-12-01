# Checklist de verificación y registro de cambios — v2.4 → v2.5

## A. Checklist: el operador ahora sí da −1/4

| # | Verificación | Resultado |
|---|---|---|
| 1 | Sympy (`verif_fl.py`): FL(L_π)/(−4) con t^a∂^b ↦ ∂_s^a(−s)^b | coef ∂² = −s², coef ∂ = s²−2s, **constante = s − 1/4** ✔ |
| 2 | Misma derivación a mano: 4∂²s²−4∂s²−8∂s+4s+1 = 4s²∂²−4s²∂+8s∂−4s+1; dividir entre −4 | **s − 1/4** ✔ (no −9/4) |
| 3 | Consistencia: FL(L)e^{st} = L*e^{st} (adjunto formal en t) | idéntico ✔ |
| 4 | Forma en θ = s∂_s: −θ²−θ+s(θ+1)−1/4 | coincide con la forma directa ✔ |
| 5 | Numérico (`verif_num.py`, mpmath 60 díg.): residuo de y_reg con constante c | con c = 1/4 el residuo es **exactamente −e^s/π** (cociente −1.0 en s = 0.5, 1, 2, −1.3); con 9/4 no sale nada limpio ✔ |
| 6 | C_Stokes a 100 díg. | 2.31485069088088081326758073486432396399554898386717874884219 ✔ |
| 7 | PSLQ a 100 díg., tol 1e-50, maxcoeff 10000, vector de 8 | `None` ✔ (el de 600 díg. del apéndice no se reejecutó) |
| 8 | grep `9/4`, `9}{4}` en v2.5 | 0 coincidencias ✔ |
| 9 | grep Kashiwara, Andreas, Thm. 3.2.1, Charles, Brownawell, fresanrj, Kawabe 2026 | 0 ✔ |
| 10 | Claves citadas vs. definidas en BibTeX | ninguna cita sin entrada ✔ |
| 11 | Todas las menciones de trdeg(π,e)=2 | 9 hallazgos: todas condicionales o negativas; **1 corregida** (Sec. 9: «Para la conclusión de este trabajo —que trdeg=2—») ✔ |
| 12 | Frase «Este trabajo no demuestra la independencia algebraica de π y e» | intacta en Resumen ✔ |

## B. Los 6 puntos del parche: qué hice y en qué me aparté

1. **−9/4 → −1/4 + términos de borde.** Hecho. *Desvío:* la fórmula de borde del parche era vaga (“W(y, 2F1)”). La deduje y verifiqué: FL(L_π)y_reg = (4/π)e^s, o sea (−¼FL)y_reg = −e^s/π. Prop. 7.1(iii) decía que y_reg era solución homogénea: era falso, corregido. «C_Stokes» pasa a ser «invariante numérico» (Resumen, Contribuciones, Sec. 7, Conclusión).
2. **Prop. 3.2 solo para f lineal + contraejemplo.** Hecho con a ≠ 0 (el parche incluía a = 0, y ahí Ext¹ ≅ H¹(S,M_π) ≠ 0, dim 2). Corregí también χ_dR(M_π)=1 → H¹ tiene dim 2. Quité «Kashiwara 1984, Thm 3.2.1» (no verificable; así desaparece también la entrada faltante en el BibTeX).
3. **(O,1) — Opción A.** Hecho el reconocimiento: (O,1) es el neutro, 1-motivo split trivial. *Desvío importante:* NO copié la frase del parche «e no se captura con 1-motivos clásicos». Es falsa en general: GPC para [Z→G_m, 1↦e^t] es equivalente a Schanuel (Bertolin 2025, Ej. 5.5(2)). Lo que probablemente se quiso escribir es M_e = [Z→E_{−1}×G_m, 1↦(O,e)] (t₁=1), dim G_mot = 3 según Bertolin Ej. 5.2(a)/Teor. 5.3; queda fuera del rango demostrado porque e tiene orden infinito. Lo dejé como instancia **condicional**; la tupla exacta de la Conj. 2.1 de BW queda pendiente (no la escribí para no inventarla).
4. **Bibliografía.**
   - Fresán–Jossen: coautor es **Peter** Jossen (el parche ya lo tenía; la auditoría de GLM decía Andreas y un arXiv falso 1707.07298, que es otro paper). URL correcta: javier.fresan.perso.math.cnrs.fr/expmot.pdf (el parche mantenía la rota). Thm. 1.2.6 verificado: estructura tannakiana. Año 2019 mantenido por consistencia con el texto (el PDF no muestra fecha).
   - Kawabe: arXiv:2303.05030 es de **marzo 2023** (no 2024/2026); aceptado en Kyoto J. Math. Clave renombrada a `kawabe2023kummer`.
   - Bertolin–Waldschmidt: publicado en Hardy-Ramanujan J. 48 (2025), DOI 10.46298/hrj.2026.15602.
   - Añadido Sabbah–Yu 2015 (Forum Math. Sigma 3, e9, DOI 10.1017/fms.2015.8; **tiene fe de erratas**).
   - Ramis: es preprint IMPA A-045/85, título «…groupe de Picard–Vessiot…» (no “C.I.M.E.”).
   - Borel et al.: autores completos.
   - **Brownawell 1974 y Kahn–Charles 2026: no existen en v2.4** (eran de otra versión); nada que cambiar.
5. **PSLQ.** Disclaimer reforzado. *Ojo:* v2.4 decía que hubo búsqueda «cuadrática en [−5,5]» pero el script del apéndice no la contiene; la quité. Si la hiciste, restitúyela con su código.
6. **Cambios derivados (fuera del parche, mínimos):** Kahn probó *plenitud* (incluye de Rham–Betti), no «GPC para productos CM» → tabla corregida; «cierran la GPC para motivos abelianos puros» era falso → suavizado; «Cap. 8» de FJ para convolución aditiva → §2.4 y §9.3; Andreas → Peter en Agradecimientos; fecha → 30-nov-2026.

## C. Pendiente (lo vi, NO lo toqué)

- **Teorema 6.1 / Lema 6.2:** dice que ω_dR va a MIC^irr y es «fiel y exacto» citando Thm 1.2.6. En FJ, Thm 1.2.6 es la estructura tannakiana y la realización de de Rham toma valores en Vec_k (la de D-módulos está en el Cap. 9). «Thm 6.4» tampoco verificado. Resumen aún dice «la demostración de que Hom=0» aunque el Lema 6.2 es heurístico.
- **Prop. 7.1(ii) (indescomponibilidad):** cita Malgrange/Laumon/Katz–Laumon (ℓ-ádico, otra categoría) para un enunciado de D-módulos complejos.
- **Prop. 3.2 para f no lineal:** mi lectura es que el *enunciado* probablemente sigue siendo cierto para todo f no constante (solo hace falta inyectividad de ∂+f′ y H⁰(S,M_π)=0); lo que falló era la *prueba*. No lo afirmé.
- **Boalch 2001** se cita sin entrada BibTeX; `put2015stokes` sin verificar.
- El BibTeX del apéndice es copia: sincroniza tu `referencias_p2.bib` real.

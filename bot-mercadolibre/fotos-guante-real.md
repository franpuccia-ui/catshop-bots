# Fotos de las publicaciones con el guante real (pedido del dueño, 31/12/2026)

**Problema:** en las fotos el guante tiene un panel amarillo grande con el logo CatShop y una carita. El guante real (fotos del dueño, 31/12) **no tiene ese panel**: dorso de malla negra con una tira amarilla chica en la correa, palma de tejido gris de dos tonos y borde negro. Por eso los compradores dicen "no es el de la foto / no tiene la marca".

**Regla:** mismo estilo, textos y diseño de cada foto; solo se cambia el guante por el real. "CatShop" sigue en los títulos.

## Fotos a rehacer (8 diseños distintos)
| # | Diseño | Dónde aparece |
|---|---|---|
| A | Guante solo, fondo blanco (portada) | Guante MLA2191943733 #1, Reutilizable MLA4049726658 #1, Combo #6 |
| B | Dos guantes, fondo blanco (portada X2) | X2 MLA2234427531 #1 y #4 |
| C | "Limpia cualquier superficie" | MLA2191943733 #2, X2 #7, Combo #7, Reutilizable #2 |
| D | "Guante Saca Pelusa" (infografía; incluye la miniatura "fácil de limpiar") | MLA2191943733 #4, X2 #3, Reutilizable #3 |
| E | "¿Por qué elegir el Guante CatShop?" | MLA2191943733 #5, X2 #6 |
| F | "Elegí la forma más inteligente de limpiar" | Combo #8, Reutilizable #5 |
| G | Portada del combo (cepillo + guante) | Combo #1 |

**No cambian:** "Decile chau a los pelos" (no muestra el guante), "Lavable y eco-amigable" (muestra la palma gris, coincide), las del cepillo a vapor.

## Estado (31/12/2026)
- **Hechas sin Higgsfield** (pedido del dueño): se editaron las fotos originales con `herramientas/quitar_panel.py` (saca el panel amarillo, el logo y la carita y rellena con la malla negra del mismo guante; la tira amarilla y la correa quedan). Resultado en `fotos-nuevas/` (A a H, más `antes-despues.jpg`).
- H es la portada del combo #6 (mismo diseño que A, otro encuadre).
- **Pendiente: OK del dueño para subirlas a ML** (reemplazar en cada publicación según la tabla de arriba). Nada se sube sin OK.

Comandos usados (coordenadas en px de la foto original de 1200 px):
```
A: quitar_panel.py 1.jpg A.jpg --excluir "225,410,775,965,140" --dil 40 --margen 50 --extra 60
B: dos pasadas: --roi 0,0,760,1113 --excluir "150,535,590,905,95;540,285,685,400,55;685,400,742,550,55;742,550,752,650,55;752,650,722,750,55;722,750,680,815,55" --dil 30 --rim 40 --margen 40 --extra 40
   y --roi 800,0,1200,1113 --excluir "680,420,910,650,70" --dil 30 --rim 40 --margen 40 --extra 40
C: --roi 320,370,720,780 --excluir "330,500,600,700,45;615,390,685,458,32;685,458,702,550,32;702,550,690,630,32;690,630,640,692,32" --dil 16 --rim 20 --margen 15 --extra 15 --fmax 85
D: --roi 600,180,1110,760 --excluir "735,640,1045,382,46" --dil 22 --rim 28 --margen 25 --extra 25
E: --roi 20,410,530,960 --excluir "118,602,380,895,60" --dil 26 --rim 30 --margen 30 --extra 30
F: --roi 660,410,1045,815 --excluir "695,565,915,745,42" --dil 18 --rim 24 --margen 20 --extra 20 --brillo 0.8
G: --roi 440,90,1180,880 --excluir "535,335,965,775,50" --dil 26 --rim 32 --margen 28 --extra 30 --brillo 0.9
H: --excluir "230,405,775,935,140" --dil 40 --margen 50 --extra 60
```

## Subida a ML (31/12/2026, con OK del dueño)
- Fotos A-H subidas y reemplazadas en MLA2191943733, MLA2234427531, MLA2234494817 y MLA4049726658. IDs originales guardados en `fotos-nuevas/backup-fotos-originales-2026-12-31.json` (para volver atrás).
- 3 publicaciones quedaron activas.
- **MLA4049726658 quedó pausada por moderación** (infracción 8328100178: "El título y/o las fotos no coinciden con el producto"). Esa publicación está asociada al producto de catálogo MLA75780262, que es de **otra marca ("Craco")**: ML compara contra ese catálogo. **Decisión del dueño (31/12): dejarla pausada.** No reactivar ni editar sin nuevo OK.

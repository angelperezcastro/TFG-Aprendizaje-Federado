# J33 · Oort y el selector de entrenamiento de MetaCS-FL

Jornada cerrada, V3.1. Ángel comunica que completó el estudio personal y el ejercicio manual. Codex documentó el contraste artículo-código y comprobó las funciones escalares y de historial indicadas abajo.

## Oort original

Fan Lai, Xiangfeng Zhu, Harsha V. Madhyastha y Mosharaf Chowdhury (2021), *Oort: Efficient Federated Learning via Guided Participant Selection*, OSDI ’21, pp. 19–35. [Ficha editorial](https://www.usenix.org/conference/osdi21/presentation/lai) · [PDF, §4](https://www.usenix.org/system/files/osdi21-lai.pdf#page=6).

En §§4.2–4.3, para un cliente con $n_i$ muestras y pérdidas individuales $l_{ik}$, la utilidad estadística es $U_i=n_i\sqrt{\sum_k l_{ik}^2/n_i}$. Sirve como indicador del posible valor de sus datos para el entrenamiento. La ecuación (1) combina esa utilidad con un factor $p_i=1$ cuando la duración estimada $t_i\le\tau$, y $p_i=(\tau/t_i)^\alpha$ cuando la supera. Usamos $\tau$ para la duración preferida de ronda, distinta del horizonte global del TFG.

En §4.4, algoritmo 1, se actualiza la realimentación. Para explotar, se suma a la utilidad un bono $\sqrt{0.1\log R/L_i}$, donde $R$ es la ronda actual y $L_i$ la última ronda de participación, y se penaliza el conjunto: $(U_i+b_i)p_i$. Se muestrean aproximadamente $(1-\varepsilon)K$ clientes conocidos por puntuación, entre quienes superan una fracción del valor de corte (95 % por defecto). Para explorar, se reservan unas $\varepsilon K$ plazas a clientes nuevos favoreciendo la velocidad. Si la utilidad estadística acumulada desciende entre dos ventanas sucesivas, el *pacer* eleva la duración preferida en un incremento fijo.

## Adaptación verificada

MetaCS-FL v0.2.0, commit `ecab759c95549dac7ca767ee1bde3c3c223b7ebb`. [Selector fijado](https://github.com/alan-lira/metacs-fl/blob/ecab759c95549dac7ca767ee1bde3c3c223b7ebb/metacs_fl/client_selector/oort.py) · [Llamada preservada en J31](piloto_viabilidad/smoke.py#L65).

- **Utilidad y bono** (líneas 40–95 y 225–236). En las últimas cinco rondas se toman las pérdidas medias disponibles $m_r$ y las cantidades positivas $n_r$ del cliente. Con $N=\sum_r n_r$, el valor bruto es $N\sqrt{\sum_r n_rm_r^2/N}$, con valor por defecto 1 sin observaciones. Se resta el mínimo de los candidatos y se divide por el rango con suelo $10^{-9}$. La puntuación es $u_i p_i+b_i$, con $u_i$ normalizada y $t_i$ igual al menor tiempo de carga positiva si existe. El denominador del bono es $\max(1,R-L_i)$ y el logaritmo usa $\max(2,R)$. A ronda fija, el bono disminuye al crecer el tiempo desde la última selección.
- **Preselección binaria** (líneas 219–264). Se ordenan los clientes conocidos y se conservan hasta $\max(1,\lfloor0.95m\rfloor)$ posiciones, con $m$ conocidos. Ese 95 % se aplica al número de clientes. Se sortea por puntuación dentro del grupo y se exploran desconocidos por menor tiempo positivo. Aquí $K$ es el número de candidatos. Se añaden clientes si falta capacidad agregada.
- **Historial y pacer** (líneas 261–270). Antes de asignar cargas se registra la ronda de los preseleccionados y se suman sus puntuaciones. Si cae esa suma entre dos ventanas, se multiplica el umbral por $1+\delta$. Un cliente puede quedar registrado como explorado aunque después reciba cero tareas.
- **Trabajo solicitado y ejecutado** (líneas 271–325 y 340–364). La entrada se convierte a muestras, se acota y, si procede, se sustituye por una suma alcanzable entre todos los candidatos. Dentro del subconjunto preseleccionado, la programación dinámica minimiza el tiempo máximo para la cantidad objetivo. Si esa suma no es alcanzable, usa la mayor suma parcial disponible; si la tabla queda vacía, existe una rama de respaldo que toma la capacidad mínima del primer preseleccionado. Solo las cargas positivas llegan al plan devuelto. Las muestras se reparten aleatoriamente por clase según disponibilidades. La composición resultante depende de esas disponibilidades y del sorteo.

J31 pidió 32 muestras, una por tarea, a cuatro clientes con capacidad individual 0–16. Usó modo `binary`, $\alpha=2$, fracción de exploración 0,5, ventanas de dos rondas y $\delta=0.1$. El umbral inicial fue 2,1 s. El piloto comprobó la suma de cargas y aplicó por separado un presupuesto de 5 s virtuales con su reloj común. Sigue abierta la comparación entre relojes y unidades. [Nota del piloto](semana_07_dia_01.md).

## Ejercicio manual y contraste mínimo

Una ronda, cuatro muestras por cliente, sin bono. La última columna usa la pérdida media de cada cliente como entrada histórica de MetaCS-FL.

| Cliente | Pérdidas | Tiempo (s) | Utilidad original | Original penalizada ($\tau=2$, $\alpha=2$) | Bruta con medias |
|---|---|---:|---:|---:|---:|
| A | 1, 1, 1, 1 | 1 | 4 | 4 | 4 |
| B | 0, 0, 0, 6 | 4 | 12 | 3 | 6 |
| C | 2, 2, 2, 2 | 3 | 8 | 32/9 | 8 |

El orden original penalizado es A > C > B. Con $\tau=4$ o $\alpha=0$, todos los factores valen uno y el orden es B > C > A. En B, la raíz de la media cuadrática de las pérdidas individuales vale 3 y la media aritmética vale 1,5. Si se activa el *pacer* desde 2 s, un incremento aditivo de 0,5 s lleva a 2,5 s y uno multiplicativo del 10 % lleva a 2,2 s.

**Test ejecutado en J33.** Python cargó en memoria mediante AST los cuerpos originales de `_oort_statistical_utility`, `_oort_client_utility` y `_oort_ucb_bonus`. Con medias (1; 1,5; 2) y cuatro muestras cada una, el historial devolvió (0; 0,5; 1) tras normalizar. Con $\tau=2$, $\alpha=2$ y bono cero, las puntuaciones resultaron (0; 1/8; 4/9), orden C > B > A. Aplicar solo la función de penalización a (4; 12; 8) reprodujo (4; 3; 32/9). También se verificó el bono para ronda 8 y denominador 2. El contraste cubre esas tres funciones; los ejemplos de *pacer* son cálculos manuales.

## Trazabilidad del borrador LaTeX

Por petición expresa de Ángel, Codex redactó el borrador inicial de Oort adaptado en la memoria. Queda pendiente de revisión personal por Ángel y validación definitiva. La entrada editorial temporal en `references/oort.bib` queda pendiente de consolidación en Zotero y de verificar la cita tras la migración.

## Cierre favorable · 15/12/2026

J33 (semana 7, día 3), fecha nominal 06/01/2027. Dedicación nominal de tres horas; duración real sin registrar. Auditoría APTO PARA CIERRE. Se corrigió el hallazgo menor enlazando la implementación por commit en el borrador. Siguen pendientes la revisión personal de la redacción asistida, la consolidación en Zotero, la compilación, el contraste de relojes y unidades, la validación de semillas y cargas efectivas y la confirmación del diseño experimental.

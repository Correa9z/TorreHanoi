# Torre de Hanoi – Informe de Solución

**Asignatura:** Matemáticas / Técnicas de Conteo  
**Producto Mínimo Viable (MVP)**  
**Porcentaje de calificación: 15%**

---

## Contexto

El rompecabezas de la **Torre de Hanoi**, inventado por el matemático francés Édouard Lucas, consiste en tres palos montados en un tablero y discos de diferentes tamaños. Inicialmente, los discos se colocan en el primer palo en orden de tamaño (el más grande abajo). Sea \(T(n)\) el número mínimo de movimientos necesarios para trasladar \(n\) discos desde la clavija 1 hasta la 2 usando la clavija 3 como auxiliar.

---

## 1. Justificación de la relación \(T(n) = 2T(n-1) + 1\), \(T(1) = 1\)

### 1.1 Estrategia recursiva mínima

Para mover \(n\) discos del palo origen (1) al palo destino (2) usando el palo auxiliar (3), la estrategia óptima se divide en **tres etapas**:

| Etapa | Acción | Número de movimientos |
|-------|--------|------------------------|
| **1** | Mover los \(n-1\) discos superiores del palo 1 al palo 3 (usando el palo 2 como auxiliar) | \(T(n-1)\) |
| **2** | Mover el disco más grande (el de abajo) del palo 1 al palo 2 | \(1\) |
| **3** | Mover los \(n-1\) discos del palo 3 al palo 2 (usando el palo 1 como auxiliar) | \(T(n-1)\) |

En cada subproblema de tamaño \(n-1\) aplicamos el mismo procedimiento de forma recursiva.

**Caso base:** Con un solo disco (\(n=1\)), basta un movimiento directo del origen al destino:
\[
T(1) = 1
\]

**Relación de recurrencia:**
\[
\boxed{T(n) = T(n-1) + 1 + T(n-1) = 2T(n-1) + 1}
\]

### 1.2 Medidas de conteo empleadas

- **Suma:** El total de movimientos es la suma de los movimientos de cada etapa: \(T(n-1) + 1 + T(n-1)\).
- **Multiplicación (estructura recursiva):** Cada subproblema de tamaño \(n-1\) se repite 2 veces (mover a auxiliar y mover a destino), de ahí el factor 2 en \(2T(n-1)\).

---

## 2. Resolución de la recurrencia usando técnicas de conteo

### 2.1 Método de expansión iterativa

Expandimos \(T(n)\) sustituyendo repetidamente la recurrencia:

\[
\begin{aligned}
T(n) &= 2T(n-1) + 1 \\
     &= 2\big(2T(n-2) + 1\big) + 1 = 2^2 T(n-2) + 2 + 1 \\
     &= 2^2\big(2T(n-3) + 1\big) + 2 + 1 = 2^3 T(n-3) + 2^2 + 2^1 + 1 \\
     &= \cdots \\
     &= 2^{n-1} T(1) + 2^{n-2} + 2^{n-3} + \cdots + 2^1 + 2^0
\end{aligned}
\]

### 2.2 Serie geométrica

Usando \(T(1) = 1\) y la **suma de una progresión geométrica** con razón 2:

\[
\sum_{i=0}^{n-1} 2^i = 2^0 + 2^1 + 2^2 + \cdots + 2^{n-1} = \frac{2^n - 1}{2 - 1} = 2^n - 1
\]

Por tanto:

\[
\boxed{T(n) = 2^{n-1} \cdot 1 + (2^{n-1} - 1) = 2^{n-1} + 2^{n-1} - 1 = 2^n - 1}
\]

Simplificando la expansión:

\[
T(n) = 2^{n-1}T(1) + \sum_{i=0}^{n-2} 2^i = 2^{n-1} + (2^{n-1} - 1) = 2^n - 1
\]

### 2.3 Medidas de conteo utilizadas

| Medida | Uso en la resolución |
|--------|-----------------------|
| **Suma** | Suma de series: \(T(n) = 2^{n-1} + 2^{n-2} + \cdots + 1\) |
| **Multiplicación** | Factor 2 en cada nivel recursivo: \(2^k T(n-k)\) |
| **Serie geométrica** | \(\sum_{i=0}^{n-1} 2^i = 2^n - 1\) |
| **Conteo recursivo** | Cada nivel contribuye \(2^{n-k}\) movimientos para \(k = 1, \ldots, n\) |

---

## 3. Demostración por inducción matemática

**Proposición:** \(T(n) = 2^n - 1\) para todo entero \(n \geq 1\).

### 3.1 Caso base (\(n = 1\))

\[
T(1) = 2^1 - 1 = 1
\]

Que coincide con la condición inicial \(T(1) = 1\). ✓

### 3.2 Hipótesis inductiva

Supongamos que para un \(k \geq 1\) se cumple:
\[
T(k) = 2^k - 1
\]

### 3.3 Paso inductivo

Demostramos que \(T(k+1) = 2^{k+1} - 1\):

\[
\begin{aligned}
T(k+1) &= 2 \cdot T(k) + 1 \quad \text{(por la recurrencia)} \\
       &= 2 \cdot (2^k - 1) + 1 \quad \text{(por hipótesis inductiva)} \\
       &= 2^{k+1} - 2 + 1 \\
       &= 2^{k+1} - 1
\end{aligned}
\]

Por el principio de inducción matemática, la fórmula \(T(n) = 2^n - 1\) es válida para todo \(n \geq 1\). ✓

---

## 4. Resumen y tabla de valores

| \(n\) | \(T(n) = 2^n - 1\) |
|-------|---------------------|
| 1     | 1                   |
| 2     | 3                   |
| 3     | 7                   |
| 4     | 15                  |
| 5     | 31                  |
| 6     | 63                  |
| 7     | 127                 |
| 8     | 255                 |

---

## 5. Referencias y técnicas de conteo

- **Suma:** Conteo total de movimientos por etapas.
- **Multiplicación:** Factor 2 en la recursión por los dos subproblemas de tamaño \(n-1\).
- **Serie geométrica:** \(\sum_{i=0}^{n-1} r^i = \frac{r^n - 1}{r - 1}\) para \(r \neq 1\).
- **Inducción matemática:** Verificación formal de la fórmula cerrada.

---

*Informe elaborado como parte del Producto Mínimo Viable (MVP) para la asignatura.*

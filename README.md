# Torre de Hanoi – Carpeta Matemáticas

## Contenido

| Archivo | Descripción |
|---------|-------------|
| `INFORME_Torre_de_Hanoi.md` | Informe con la solución del problema: justificación, técnica de conteo e inducción |
| `torre_hanoi.py` | Programa en Python con función recursiva T(n) y visualización gráfica |
| `requirements.txt` | Dependencias (tkinter viene con Python) |

## Requisitos

- **Python 3.x**
- **tkinter** (incluido en la instalación estándar de Python)
  - En Windows/macOS: tkinter suele venir por defecto
  - En Linux: `sudo apt-get install python3-tk`

## Ejecución

```bash
cd Matematicas
python torre_hanoi.py
```

## Uso de la aplicación

1. **Número de discos**: Cambiar el valor (1–10) y pulsar Enter o usar las flechas del Spinbox.
2. **Velocidad**: Deslizador para ajustar el tiempo entre movimientos (50–1500 ms).
3. **Iniciar animación**: Ejecuta la secuencia completa de movimientos.
4. **Reiniciar**: Vuelve al estado inicial.
5. **Siguiente paso**: Avanza un solo movimiento (modo manual).

## Fórmula T(n)

- \(T(n) = 2^n - 1\) movimientos mínimos para \(n\) discos
- Ejemplos: T(3)=7, T(4)=15, T(5)=31

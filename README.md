# Sorteo FixJoy · DualSense edición especial GTA VI

Lista de participantes y método verificable del sorteo organizado por **FixJoy** (Instagram [@fixjoy.vcp](https://www.instagram.com/fixjoy.vcp)).

- **Página del sorteo:** <https://fixjoy-vcp.github.io/sorteo-prueba/>
- **Bases y condiciones:** <https://fixjoy-vcp.github.io/sorteo-prueba/bases.html>
- **Lista pública de participantes:** [`participantes.csv`](participantes.csv)

## Verificación

Cualquiera puede comprobar que el sorteo fue limpio.

1. **La lista no se modificó.** Antes del cierre se publica en este repositorio el archivo `HUELLAS.txt`, con el SHA-256 de la lista completa (privada) y de la lista pública. El historial del repositorio muestra la fecha.
2. **Nadie conocía el resultado de antemano.** Los números de la Quiniela salen después del cierre de la lista.
3. **La cuenta se puede repetir.**
   - Cada chance tiene un **número fijo**, en el orden en que se cargó. La lista pública dice qué números (columnas `desde` y `hasta`) son de cada participante. Si alguien suma chances después, recibe los números siguientes; los ya asignados no cambian.
   - **Semilla:** los 5 números de la Quiniela con 4 cifras (con los ceros a la izquierda), en orden, unidos con guiones. Por ejemplo: `4821-0937-5512-7740-2068`.
   - Se calcula el **SHA-256** de la semilla, se lo lee como número y se calcula `resto de dividirlo por el total de chances + 1`. Ese es el **número de chance ganador**.

Para repetirlo, usá la página del sorteo o corré:

```
python3 verificar.py 4821 0937 5512 7740 2068
```

Las dos formas dan siempre el mismo ganador.

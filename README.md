# Gestor de puerto inteligente

Asigna muelles a buques y registra llegadas y salidas.

Categoría: Barcos y radares. Proyecto de Carlos Destrades (nonenine6534), parte de su serie de 70 repositorios de práctica.

## Problema que resuelve

En un puerto, un buque solo puede atracar donde quepan su eslora y su
calado, y conviene no gastar un muelle grande en un buque pequeño que
luego bloquee a uno grande. Este gestor asigna por **mejor ajuste** (el
muelle libre más pequeño que admite al buque), deja en espera con el
motivo a quien no cabe — distinguiendo «muelles aptos ocupados» de
«ningún muelle lo admite» — y lleva el historial de llegadas/salidas y
el porcentaje de ocupación.

## Cómo correrlo

```bash
python3 main.py        # demo
python3 test_main.py   # 4 pruebas, sin dependencias
```

## Ejemplo de salida

```text
Carguero Andina -> M2
Pesquero Sol -> M1
Portacontenedores Mar -> M3
Granelero Norte -> en espera
Velero Brisa -> en espera
Ocupación: 100.0 %
Tras salida del Pesquero Sol, ocupación: 66.7 %
En espera: Granelero Norte - muelles aptos ocupados
En espera: Velero Brisa - muelles aptos ocupados
```

## Nota

Proyecto educativo de simulación/gestión, con datos de ejemplo. No es
un sistema portuario real.

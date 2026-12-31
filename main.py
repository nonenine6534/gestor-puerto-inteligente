"""Gestor de puerto inteligente.

Asigna muelles a buques según eslora y calado (mejor ajuste: el muelle
libre más pequeño que sí admite al buque), registra llegadas y salidas
y deja en espera, con el motivo, a quien no cabe en ningún muelle libre.
Sin dependencias externas.
"""
from dataclasses import dataclass, field


@dataclass
class Muelle:
    nombre: str
    eslora_max_m: float
    calado_max_m: float
    ocupado_por: str | None = None

    def admite(self, buque):
        return buque.eslora_m <= self.eslora_max_m and buque.calado_m <= self.calado_max_m


@dataclass
class Buque:
    nombre: str
    eslora_m: float
    calado_m: float

    def __post_init__(self):
        if self.eslora_m <= 0 or self.calado_m <= 0:
            raise ValueError("eslora y calado deben ser positivos")


@dataclass
class Puerto:
    muelles: list
    historial: list = field(default_factory=list)   # (evento, buque, muelle)
    espera: list = field(default_factory=list)      # (buque, motivo)

    def asignar(self, buque):
        """Devuelve el muelle asignado o None si el buque queda en espera."""
        libres = [m for m in self.muelles if m.ocupado_por is None]
        aptos = [m for m in libres if m.admite(buque)]
        if not aptos:
            if any(m.admite(buque) for m in self.muelles):
                motivo = "muelles aptos ocupados"
            else:
                motivo = "ningún muelle admite su eslora/calado"
            self.espera.append((buque, motivo))
            return None
        # Mejor ajuste: deja los muelles grandes libres para buques grandes.
        muelle = min(aptos, key=lambda m: m.eslora_max_m)
        muelle.ocupado_por = buque.nombre
        self.historial.append(("llegada", buque.nombre, muelle.nombre))
        return muelle

    def liberar(self, nombre_buque):
        for m in self.muelles:
            if m.ocupado_por == nombre_buque:
                m.ocupado_por = None
                self.historial.append(("salida", nombre_buque, m.nombre))
                return m
        return None

    def ocupacion_pct(self):
        if not self.muelles:
            return 0.0
        ocupados = sum(1 for m in self.muelles if m.ocupado_por)
        return round(100 * ocupados / len(self.muelles), 1)


def demo():
    puerto = Puerto([
        Muelle("M1", 80, 6), Muelle("M2", 140, 9), Muelle("M3", 220, 13),
    ])
    for buque in [Buque("Carguero Andina", 120, 8), Buque("Pesquero Sol", 40, 4),
                  Buque("Portacontenedores Mar", 200, 12),
                  Buque("Granelero Norte", 130, 8.5), Buque("Velero Brisa", 15, 2)]:
        muelle = puerto.asignar(buque)
        print(buque.nombre, "->", muelle.nombre if muelle else "en espera")
    print("Ocupación:", puerto.ocupacion_pct(), "%")
    puerto.liberar("Pesquero Sol")
    print("Tras salida del Pesquero Sol, ocupación:", puerto.ocupacion_pct(), "%")
    for buque, motivo in puerto.espera:
        print("En espera:", buque.nombre, "-", motivo)
    return puerto


if __name__ == "__main__":
    demo()

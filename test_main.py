from main import Buque, Muelle, Puerto


def puerto():
    return Puerto([Muelle("M1", 80, 6), Muelle("M2", 140, 9), Muelle("M3", 220, 13)])


def test_mejor_ajuste_deja_grandes_libres():
    p = puerto()
    assert p.asignar(Buque("Pesquero", 40, 4)).nombre == "M1"
    assert p.asignar(Buque("Carguero", 120, 8)).nombre == "M2"


def test_calado_manda_aunque_quepa_la_eslora():
    p = puerto()
    # Eslora de M1 pero calado que solo admite M3.
    assert p.asignar(Buque("Calado hondo", 70, 12)).nombre == "M3"


def test_espera_con_motivo():
    p = puerto()
    for n in ("A", "B", "C"):
        p.asignar(Buque(n, 40, 4))
    assert p.asignar(Buque("Tarde", 40, 4)) is None
    assert p.espera[-1][1] == "muelles aptos ocupados"
    assert p.asignar(Buque("Gigante", 300, 15)) is None
    assert "ningún muelle" in p.espera[-1][1]


def test_liberar_y_ocupacion():
    p = puerto()
    p.asignar(Buque("A", 40, 4))
    assert p.ocupacion_pct() == 33.3
    assert p.liberar("A").nombre == "M1"
    assert p.ocupacion_pct() == 0.0
    assert p.liberar("Inexistente") is None
    assert [e for e, _, _ in p.historial] == ["llegada", "salida"]


if __name__ == "__main__":
    test_mejor_ajuste_deja_grandes_libres()
    test_calado_manda_aunque_quepa_la_eslora()
    test_espera_con_motivo()
    test_liberar_y_ocupacion()
    print("OK 4 pruebas")

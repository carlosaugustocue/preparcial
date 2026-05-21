import pytest
from registro_notas.registro import Estudiante, NotaFueraDeRangoError


class TestValidacionNota:
    """Tests para REQ-1: La nota debe estar entre 0.0 y 5.0"""

    def setup_method(self):
        self.estudiante = Estudiante("Carlos")

    # CP-01: nota valida dentro del rango
    def test_registrar_nota_valida_dentro_del_rango(self):
        self.estudiante.registrar_nota("Matematicas", 3.5, "2024-1")
        assert self.estudiante.tiene_nota("Matematicas", "2024-1")

    # CP-02: limite inferior exacto (valor borde)
    def test_registrar_nota_en_limite_inferior_exacto(self):
        self.estudiante.registrar_nota("Matematicas", 0.0, "2024-1")
        assert self.estudiante.tiene_nota("Matematicas", "2024-1")

    # CP-03: limite superior exacto (valor borde)
    def test_registrar_nota_en_limite_superior_exacto(self):
        self.estudiante.registrar_nota("Matematicas", 5.0, "2024-1")
        assert self.estudiante.tiene_nota("Matematicas", "2024-1")

    # CP-04: nota por debajo del rango
    def test_registrar_nota_por_debajo_del_rango_lanza_error(self):
        with pytest.raises(NotaFueraDeRangoError):
            self.estudiante.registrar_nota("Matematicas", -0.1, "2024-1")

    # CP-05: nota por encima del rango
    def test_registrar_nota_por_encima_del_rango_lanza_error(self):
        with pytest.raises(NotaFueraDeRangoError):
            self.estudiante.registrar_nota("Matematicas", 5.1, "2024-1")

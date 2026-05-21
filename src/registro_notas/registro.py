NOTA_MINIMA = 0.0
NOTA_MAXIMA = 5.0


class NotaFueraDeRangoError(Exception):
    pass


class Estudiante:
    def __init__(self, nombre):
        self.nombre = nombre
        self._notas = {}

    def registrar_nota(self, materia, nota, semestre):
        self._validar_nota(nota)
        self._notas[(materia, semestre)] = nota

    def tiene_nota(self, materia, semestre):
        return (materia, semestre) in self._notas

    def _validar_nota(self, nota):
        if nota < NOTA_MINIMA or nota > NOTA_MAXIMA:
            raise NotaFueraDeRangoError(
                f"La nota {nota} esta fuera del rango permitido ({NOTA_MINIMA} - {NOTA_MAXIMA})"
            )

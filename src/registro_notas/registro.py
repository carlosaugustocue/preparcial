class NotaFueraDeRangoError(Exception):
    pass


class Estudiante:
    def __init__(self, nombre):
        self.nombre = nombre
        self._notas = {}

    def registrar_nota(self, materia, nota, semestre):
        if nota < 0.0 or nota > 5.0:
            raise NotaFueraDeRangoError(f"La nota {nota} esta fuera del rango permitido (0.0 - 5.0)")
        self._notas[(materia, semestre)] = nota

    def tiene_nota(self, materia, semestre):
        return (materia, semestre) in self._notas

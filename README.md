# Registro de Notas Academicas

Modulo de registro de notas para la Universidad Regional del Sur.

## Tecnologia

Python con `uv` + `pytest` + `pytest-bdd`.

Se eligio Python porque permite configurar rapidamente un entorno con `uv`, tiene soporte nativo para TDD con `pytest` y para BDD con `pytest-bdd` usando Gherkin. La sintaxis clara facilita evidenciar el ciclo Red-Green-Refactor en los commits.

## Estructura del proyecto

```
src/
  registro_notas/    # Codigo de produccion
tests/
  unit/              # Tests unitarios TDD
  bdd/
    features/        # Archivos .feature en Gherkin
    step_defs/       # Step definitions BDD
.github/
  workflows/         # Pipeline CI/CD GitHub Actions
```

## Como ejecutar los tests

```bash
uv run pytest
```

## Como ejecutar con cobertura

```bash
uv run pytest --cov=src --cov-report=term-missing
```

---

## Parte 1 — Analisis previo al codigo

### 1.1 Particiones de equivalencia

Requerimiento analizado: *"La nota debe estar entre 0.0 y 5.0"*

| Particion | Rango | Valor representativo | Resultado esperado |
|-----------|-------|---------------------|--------------------|
| Valida — nota minima | 0.0 | 0.0 | Nota registrada correctamente |
| Valida — nota media baja | 0.1 a 2.9 | 2.0 | Nota registrada correctamente |
| Valida — nota de aprobacion | 3.0 a 4.9 | 4.0 | Nota registrada correctamente |
| Valida — nota maxima | 5.0 | 5.0 | Nota registrada correctamente |
| Invalida — por debajo del rango | Menor que 0.0 | -1.0 | Error: nota fuera de rango |
| Invalida — por encima del rango | Mayor que 5.0 | 6.0 | Error: nota fuera de rango |
| Invalida — tipo incorrecto | No numerico | "abc" | Error: tipo de dato invalido |

### 1.2 Analisis de valores limite

Requerimiento analizado: *"La nota debe estar entre 0.0 y 5.0"*

| Valor | Dentro/Fuera del rango | Resultado esperado |
|-------|------------------------|--------------------|
| -0.1 | Fuera (inferior) | Error: nota fuera de rango |
| 0.0 | Dentro — limite inferior exacto | Nota registrada correctamente |
| 0.1 | Dentro — justo despues del limite inferior | Nota registrada correctamente |
| 2.9 | Dentro — justo antes del limite de aprobacion | Nota registrada correctamente |
| 3.0 | Dentro — limite de aprobacion exacto | Nota registrada correctamente |
| 3.1 | Dentro — justo despues del limite de aprobacion | Nota registrada correctamente |
| 4.9 | Dentro — justo antes del limite superior | Nota registrada correctamente |
| 5.0 | Dentro — limite superior exacto | Nota registrada correctamente |
| 5.1 | Fuera (superior) | Error: nota fuera de rango |

### 1.3 Preguntas al Product Owner

Requerimiento analizado: *"No se puede registrar dos notas para la misma materia en el mismo semestre"*

**Pregunta 1:** Si un estudiante registra una nota incorrecta para una materia en un semestre, ¿puede corregirla o el sistema debe bloquearlo permanentemente?

*Justificacion:* El impacto en el diseno de pruebas es directo. Si se permite correccion, necesitamos casos de prueba para distinguir entre un intento de duplicado malicioso y una actualizacion legitima. Si no se permite ninguna modificacion, el caso de error es absoluto y no necesitamos probar flujos de actualizacion. Sin esta respuesta, no sabemos si el sistema debe lanzar siempre un error o solo cuando no es una correccion explicita.

**Pregunta 2:** ¿El semestre es un identificador del sistema (ej: "2024-1") o lo ingresa el estudiante manualmente como texto libre?

*Justificacion:* Si el semestre lo define el sistema de forma controlada, podemos asumir que dos registros con el mismo codigo de semestre son siempre comparables. Si lo ingresa el usuario como texto libre, necesitamos casos de prueba adicionales para variaciones como "2024-1", "20241", "Primer semestre 2024", que podrian referirse al mismo semestre pero no ser detectadas como duplicados. Esto cambia completamente la cantidad y el tipo de casos de prueba necesarios para el requerimiento 4.

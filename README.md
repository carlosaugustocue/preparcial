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

---

## Parte 2 — Tabla de casos de prueba

| ID | Requerimiento | Descripcion | Precondicion | Datos de entrada | Pasos | Resultado esperado | Tipo |
|----|--------------|-------------|--------------|-----------------|-------|--------------------|------|
| CP-01 | REQ-1: Validacion de nota | Registrar una nota valida dentro del rango permitido | Estudiante sin notas registradas | materia="Matematicas", nota=3.5, semestre="2024-1" | 1. Crear estudiante. 2. Llamar registrar_nota con los datos. | Nota registrada exitosamente sin error | Positivo |
| CP-02 | REQ-1: Validacion de nota | Registrar nota en el limite inferior exacto | Estudiante sin notas registradas | materia="Matematicas", nota=0.0, semestre="2024-1" | 1. Crear estudiante. 2. Llamar registrar_nota con nota=0.0. | Nota registrada exitosamente | Borde |
| CP-03 | REQ-1: Validacion de nota | Registrar nota en el limite superior exacto | Estudiante sin notas registradas | materia="Matematicas", nota=5.0, semestre="2024-1" | 1. Crear estudiante. 2. Llamar registrar_nota con nota=5.0. | Nota registrada exitosamente | Borde |
| CP-04 | REQ-1: Validacion de nota | Intentar registrar una nota por debajo del rango | Estudiante sin notas registradas | materia="Matematicas", nota=-0.1, semestre="2024-1" | 1. Crear estudiante. 2. Llamar registrar_nota con nota=-0.1. | Se lanza error indicando que la nota esta fuera de rango | Negativo |
| CP-05 | REQ-1: Validacion de nota | Intentar registrar una nota por encima del rango | Estudiante sin notas registradas | materia="Matematicas", nota=5.1, semestre="2024-1" | 1. Crear estudiante. 2. Llamar registrar_nota con nota=5.1. | Se lanza error indicando que la nota esta fuera de rango | Negativo |
| CP-06 | REQ-2: Aprobacion | Estudiante aprueba con nota exactamente igual al limite | Estudiante sin notas registradas | materia="Fisica", nota=3.0, semestre="2024-1" | 1. Crear estudiante. 2. Registrar nota=3.0. 3. Llamar aprobo(materia). | Retorna True (aprueba) | Borde |
| CP-07 | REQ-2: Aprobacion | Estudiante reprueba con nota justo por debajo del limite | Estudiante sin notas registradas | materia="Fisica", nota=2.9, semestre="2024-1" | 1. Crear estudiante. 2. Registrar nota=2.9. 3. Llamar aprobo(materia). | Retorna False (reprueba) | Borde |
| CP-08 | REQ-2: Aprobacion | Estudiante aprueba con nota claramente superior | Estudiante sin notas registradas | materia="Quimica", nota=4.5, semestre="2024-1" | 1. Crear estudiante. 2. Registrar nota=4.5. 3. Llamar aprobo(materia). | Retorna True (aprueba) | Positivo |
| CP-09 | REQ-3: Promedio | Calcular promedio con multiples notas registradas | Estudiante sin notas previas | notas=[(Mat,3.0),(Fis,4.0),(Qui,5.0)], semestre="2024-1" | 1. Crear estudiante. 2. Registrar las tres notas. 3. Llamar calcular_promedio(). | Retorna 4.0 | Positivo |
| CP-10 | REQ-3: Promedio | Calcular promedio con una sola nota | Estudiante sin notas previas | nota=(Matematicas, 2.5), semestre="2024-1" | 1. Crear estudiante. 2. Registrar una nota. 3. Llamar calcular_promedio(). | Retorna 2.5 | Positivo |
| CP-11 | REQ-3: Promedio | Calcular promedio cuando el estudiante no tiene notas | Estudiante sin ninguna nota registrada | (ninguno) | 1. Crear estudiante sin notas. 2. Llamar calcular_promedio(). | Retorna 0.0 o lanza error claro indicando que no hay notas | Negativo |
| CP-12 | REQ-4: Duplicados | Intentar registrar dos notas para la misma materia en el mismo semestre | Estudiante con una nota ya registrada para Matematicas en "2024-1" | materia="Matematicas", nota=4.0, semestre="2024-1" | 1. Crear estudiante. 2. Registrar nota para Matematicas/2024-1. 3. Intentar registrar otra nota para Matematicas/2024-1. | Se lanza error indicando nota duplicada para esa materia y semestre | Negativo |
| CP-13 | REQ-4: Duplicados | Registrar nota para la misma materia en semestre diferente es valido | Estudiante con nota de Matematicas en "2024-1" | materia="Matematicas", nota=4.0, semestre="2024-2" | 1. Crear estudiante. 2. Registrar nota Matematicas/2024-1. 3. Registrar nota Matematicas/2024-2. | Ambas notas se registran correctamente sin error | Positivo |
| CP-14 | REQ-4: Duplicados | Registrar notas para materias distintas en el mismo semestre es valido | Estudiante sin notas previas | materia1="Matematicas", materia2="Fisica", semestre="2024-1" | 1. Crear estudiante. 2. Registrar Matematicas/2024-1. 3. Registrar Fisica/2024-1. | Ambas notas se registran correctamente sin error | Positivo |

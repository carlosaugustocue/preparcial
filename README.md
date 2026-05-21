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

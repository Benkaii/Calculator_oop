# Calculator OOP

A Python object-oriented calculator application with automated testing and CI/CD.

## Features
- Addition
- Subtraction
- Multiplication
- Division
- Division-by-zero handling
- Input validation
- Quit option

## Testing

Run tests:

```bash
pytest
```

Run coverage:

```bash
pytest --cov=app --cov-report=term-missing
```

## CI/CD

GitHub Actions automatically runs tests on push. 
# Testing Strategy & Execution — KrishiAI

## Automated Test Architecture
The test suite in `tests/` covers unit, AI, database, API, and end-to-end integration tests using `pytest`.

```
tests/
├── unit/
│   ├── test_validation.py      # File type, extension, size & PIL image checks
│   └── test_yield.py           # Yield risk calculation formulas & risk levels
├── ai/
│   ├── test_preprocessing.py   # Tensor shape [1, 3, 224, 224] & normalization
│   └── test_inference.py       # PyTorch predictor loading & confidence output
├── database/
│   └── test_db.py              # Idempotent init, table creation & CRUD
├── api/
│   └── test_routes.py          # /health, /, /analysis, /history HTTP responses
└── integration/
    └── test_e2e_workflow.py    # Complete upload -> AI -> Yield -> DB -> Retrieval flow
```

## Executing Tests
```powershell
.\.venv\Scripts\python.exe -m pytest tests/ -v
```

## Summary of Results
- **Total Test Cases**: 16
- **Passed**: 16 (100%)
- **Failed**: 0
- **Execution Time**: 153.77s

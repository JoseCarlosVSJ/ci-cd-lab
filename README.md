# CI/CD Lab — PUC Minas

Projeto acadêmico de construção incremental de esteira CI/CD com GitHub Actions.

## Estrutura

```
ci-cd-lab/
├── app/
│   └── pipeline.py        # Script de processamento de vendas
├── data/
│   └── sales.csv          # Dados de entrada
├── tests/
│   └── test_pipeline.py   # Testes automatizados (pytest)
├── output/                # Gerado pela esteira (não versionado)
├── requirements.txt
└── .github/
    └── workflows/
        └── ci-cd.yml      # Workflow GitHub Actions
```

## Como rodar localmente

```bash
pip install -r requirements.txt
pytest tests/ -v
python app/pipeline.py
```

## Fluxo da esteira

| Branch          | Jobs executados         |
|-----------------|-------------------------|
| `feature/esteira` | `validate` (CI)       |
| `main`          | `validate` + `deploy`   |

## Etapas do workflow

1. **Checkout** — clona o repositório no runner
2. **Setup Python 3.11** — prepara o interpretador
3. **Instalar dependências** — `pip install -r requirements.txt`
4. **Lint** — `flake8 app/ tests/`
5. **Tipagem** — `mypy app/`
6. **Segurança** — `bandit -r app/`
7. **Testes** — `pytest tests/ -v`
8. **Gerar artefato** — executa `pipeline.py` e faz upload do `summary.csv`
9. **Deploy** — baixa o artefato e simula entrega (somente na `main`)

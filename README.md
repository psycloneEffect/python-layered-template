# python-layered-template

A Python template for a four-layer architecture.

## Quick start

### Try it in your browser (nothing to install)

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/psycloneEffect/python-layered-template)

1. Select the button above and create a codespace.
2. When setup finishes, run the following in the terminal:

```shell
uv run app add "Buy milk"
uv run app list
```

Codespaces usage beyond the free quota is billed. Stop or delete the codespace when you are done.

### Try it locally

1. Install [uv](https://docs.astral.sh/uv/), then reopen your terminal. uv installs Python for you if needed.

   ```shell
   # Windows (PowerShell)
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

   # macOS / Linux
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

2. Clone or download this repository, then run the following in its folder:

   ```shell
   uv run app add "Buy milk"
   uv run app list
   ```

The first run also creates the virtual environment (`.venv`) and installs the dependencies.
Run `uv run app` without arguments to see the usage.

Data is saved to `data/tasks.json`. Set the `APP_DATA_DIR` environment variable to use another directory.

## Structure

| Path | Role | May depend on |
| --- | --- | --- |
| `project/presentation` | Input and output (CLI, web API, etc.) | application, domain |
| `project/application` | Use cases | domain |
| `project/domain` | Entities, business rules, and repository interfaces | none |
| `project/infrastructure` | Database, file, and external API implementations | application, domain |
| `project/src` | Entry point that wires the layers together | all layers |
| `tests/units` | Unit tests for domain and application | |
| `tests/integrations` | Integration tests for infrastructure | |
| `tests/e2e` | Tests for the whole application | |
| `tests/coverage` | Coverage reports (not tracked by Git) | |
| `data` | Runtime data (not tracked by Git) | |
| `docs` | Design documents and other documentation | |

The infrastructure layer implements interfaces defined in the domain layer, so domain and application never import infrastructure (dependency inversion). `uv run lint-imports` enforces these rules.

## Development

When you open the project in VS Code, it offers to install the recommended extensions (`.vscode/extensions.json`).

```shell
uv sync                                # Set up the environment
uv run ruff check --fix .              # Lint
uv run ruff format .                   # Format
uv run mypy                            # Type check
uv run lint-imports                    # Check layer dependencies
uv run pytest                          # Test
uv run pytest --cov --cov-report=html  # Coverage (tests/coverage/html)
```

In VS Code, **Tasks: Run Task** offers these tasks:

| Task | What it does |
| --- | --- |
| `setup` | Creates `.venv` and installs the dependencies |
| `lint`, `format-check`, `type-check`, `test` | Runs a single check |
| `check` | Runs the four checks above in order |

CI (`.github/workflows/ci.yml`) runs the same checks, plus the layer dependency check.

## Starting a new project

Create your own repository with **Use this template** on GitHub, then:

1. Change `name` and `description` in `pyproject.toml`, and `name` in `.devcontainer/devcontainer.json`. Point the Codespaces button in this README to your repository.
2. Replace the sample code (files with `task` in their names, `presentation/cli.py`, and `tests/e2e/test_run.py`) with your own features, and update the wiring in `project/src/run.py`. Keep `.vscode/tasks.json`, which is not part of the sample.
3. Run `uv sync` and commit the updated `uv.lock`.

## License

[MIT License](LICENSE)

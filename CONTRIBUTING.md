# Contributing to VitalsGuard 🏥

Thanks for your interest in contributing to **VitalsGuard**, a real-time ER patient monitoring system powered by ML and Streamlit. We welcome contributions that improve code quality, add features, fix bugs, or enhance documentation.

---

## Project Setup

1. **Clone the repo**:
   ```bash
   git clone https://github.com/your-username/vitalsguard.git
   cd vitalsguard

2. Create a virtual environment:

    python -m venv .venv
    source .venv/bin/activate  # or .venv\Scripts\activate on Windows

3. Install dependencies:

    pip install -r requirements.txt

4. Install pre-commit hooks:

    pre-commit install

Running Tests
We use pytest for testing. To run all tests:

make test
 or
pytest tests/


## Code Style
VitalsGuard uses:
- Black for formatting
- Flake8 for linting
- isort for import sorting
These are enforced via pre-commit. Run manually with:

    pre-commit run --all-files

# Contribution Workflow
1. Create a new branch:

    git checkout -b feature/your-feature-name

2. Make your changes (code, tests, docs)
3. Run tests and pre-commit hooks:

    make test
    pre-commit run --all-files

4. Commit and push:

    git commit -m "Add: your concise message"
    git push origin feature/your-feature-name

5. Open a Pull Request to main with a clear description.


# Tips
- Keep PRs focused and modular.
- Add docstrings and comments where helpful.
- Include test coverage for new logic.
- Use make simulate and make train to regenerate data and models if needed.


## Thanks for helping make VitalsGuard better!

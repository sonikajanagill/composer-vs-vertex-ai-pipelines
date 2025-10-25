# Contributing to Composer vs Vertex AI Pipelines

Thank you for your interest in contributing! This document provides guidelines and instructions for contributing to this project.

## Code of Conduct

Be respectful, inclusive, and professional in all interactions. We're committed to providing a welcoming environment for all contributors.

## Getting Started

### Prerequisites

- Python 3.11+
- Git
- GCP account with appropriate permissions
- Terraform (for infrastructure contributions)

### Local Setup

1. **Fork the repository**

    ```bash
    git clone https://github.com/sonikajanagill/composer-vs-vertex-ai-pipelines.git
    cd composer-vs-vertex-ai-pipelines
    ```

2. **Create a virtual environment**

    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3. **Install dependencies**

    ```bash
    pip install -r requirements.txt
    pip install -e .
    ```

4. **Install development dependencies**

    ```bash
    pip install pytest pytest-cov flake8 black isort
    ```

## Development Workflow

1. **Create a Feature Branch**

    ```bash
    git checkout -b feature/your-feature-name
    # or for bug fixes:
    git checkout -b fix/your-bug-fix
    ```

2. **Make Your Changes**

    Follow the code standards and best practices outlined below.

3. **Write Tests**
    - Add unit tests for new functionality
    - Ensure existing tests pass
    - Aim for >80% code coverage

    ```bash
    pytest tests/ -v --cov
    ```

4. **Format and Lint**

    ```bash
    # Format code
    black composer/ vertex-ai-pipelines/ hybrid/ tests/
    isort composer/ vertex-ai-pipelines/ hybrid/ tests/

    # Check for linting issues
    flake8 composer/ vertex-ai-pipelines/ hybrid/ tests/
    ```

5. **Commit Your Changes**

    Use clear, descriptive commit messages:

    ```bash
    git commit -m "feat: add new preprocessing component"
    git commit -m "fix: resolve DAG scheduling issue"
    git commit -m "docs: update setup guide"
    ```

    Commit message format:

    - `feat:` - New feature
    - `fix:` - Bug fix
    - `docs:` - Documentation
    - `test:` - Tests
    - `refactor:` - Code refactoring
    - `style:` - Code style (formatting)
    - `chore:` - Maintenance

6. **Push and Create Pull Request**

    ```bash
    git push origin feature/your-feature-name
    ```

Then create a pull request on GitHub with a clear description.

## Code Standards

### Python Style

- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- Use type hints where possible
- Maximum line length: 100 characters
- Use docstrings for all functions and classes

Example:

```python
def preprocess_data(input_path: str, output_path: str) -> None:
    """Preprocess raw data for model training.
    
    Args:
        input_path: Path to raw data file
        output_path: Path to save processed data
        
    Raises:
        FileNotFoundError: If input file doesn't exist
    """
    pass
```

### Terraform Style

- Use consistent indentation (2 spaces)
- Use descriptive variable names
- Include comments for complex logic
- Follow [Terraform best practices](https://www.terraform.io/docs/language/syntax/style.html)

### Doc instructions

- Use clear, concise language
- Include examples where helpful
- Update README.md if adding new features
- Add docstrings to all public functions

## Areas for Contribution

### High Priority

- **Additional case studies**: E-commerce, financial, healthcare examples
- **Pipeline components**: Data validation, feature engineering, model evaluation
- **Cost optimization patterns**: Tips for reducing infrastructure costs
- **Documentation improvements**: Setup guides, troubleshooting, best practices

### Medium Priority

- **Performance optimizations**: Faster pipeline execution
- **Error handling**: Better error messages and recovery
- **Monitoring**: Enhanced logging and metrics
- **Testing**: Additional test coverage

### Low Priority

- **Code cleanup**: Refactoring, style improvements
- **Dependencies**: Version updates
- **Examples**: Additional use cases

## Testing Guidelines

### Unit Tests

- Test individual functions in isolation
- Use mocks for external dependencies
- Place tests in `tests/` directory

```python
def test_preprocess_data_handles_missing_values():
    """Test that preprocessing handles missing values correctly."""
    input_data = pd.DataFrame({"col1": [1, None, 3]})
    result = preprocess_data(input_data)
    assert result["col1"].isna().sum() == 0
```

### Integration Tests

- Test component interactions
- Use realistic data
- Test end-to-end workflows

### Running Tests

```bash
# Run all tests
pytest tests/

# Run specific test file
pytest tests/test_composer_dags.py

# Run with coverage
pytest tests/ --cov=composer --cov=vertex_ai_pipelines --cov=hybrid

# Run with verbose output
pytest tests/ -v
```

## Documentation

### README Updates

Update `README.md` if you:

- Add new features
- Change API signatures
- Add new examples
- Modify setup instructions

### Docstring Format

Use Google-style docstrings:

```python
def function_name(param1: str, param2: int) -> bool:
    """Brief description.
    
    Longer description if needed.
    
    Args:
        param1: Description of param1
        param2: Description of param2
        
    Returns:
        Description of return value
        
    Raises:
        ValueError: When something is invalid
        
    Example:
        >>> function_name("test", 42)
        True
    """
    pass
```

## Pull Request Process

1. **Update documentation** - Update README.md and relevant docs
2. **Add tests** - Include unit tests for new code
3. **Run tests locally** - Ensure all tests pass
4. **Format code** - Run black and isort
5. **Create PR** - Provide clear description of changes
6. **Respond to reviews** - Address feedback promptly

### PR Description Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Performance improvement

## Related Issues
Closes #123

## Testing
- [ ] Unit tests added
- [ ] Integration tests added
- [ ] All tests pass

## Checklist
- [ ] Code follows style guidelines
- [ ] Documentation updated
- [ ] No new warnings generated
- [ ] Tests added/updated
```

## Reporting Issues

### Bug Reports

Include:

- Clear description of the bug
- Steps to reproduce
- Expected vs actual behavior
- Environment details (OS, Python version, etc.)
- Relevant logs or error messages

### Feature Requests

Include:

- Clear description of the feature
- Use case and motivation
- Proposed implementation (if applicable)
- Any relevant examples

## Community

- **Discussions**: Use GitHub Discussions for questions
- **Issues**: Report bugs and request features
- **Pull Requests**: Submit code contributions
- **Email**: <sonika.janagill@example.com>

## License

By contributing, you agree that your contributions will be licensed under the Apache 2.0 License.

## Recognition

Contributors will be recognized in:

- README.md contributors section
- Release notes
- GitHub contributors page

Thank you for contributing! 🎉

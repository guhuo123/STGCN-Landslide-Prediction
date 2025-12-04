# Contributing to STGCN-Landslide-Prediction

Thank you for your interest in contributing! We appreciate your help in making this project better.

## Code of Conduct

Please be respectful and constructive in all interactions.

## How to Contribute

### 1. Reporting Bugs

- Check if the bug has already been reported
- Provide a clear description with steps to reproduce
- Include your Python, TensorFlow, and OS versions
- Attach error messages and logs

### 2. Suggesting Features

- Describe the feature clearly
- Explain why it would be useful
- Provide examples if possible

### 3. Submitting Code Changes

#### Fork and Clone
```bash
git clone https://github.com/your-username/STGCN-Landslide-Prediction.git
cd STGCN-Landslide-Prediction
git checkout -b feature/your-feature-name
```

#### Make Changes
- Keep changes focused on one issue/feature
- Follow PEP 8 style guide
- Add comments for complex logic
- Update documentation if needed

#### Testing
- Test your changes thoroughly
- Run on both CPU and GPU if possible
- Test with different input sizes

#### Commit and Push
```bash
git add .
git commit -m "feat: Add your feature description"
git push origin feature/your-feature-name
```

#### Create Pull Request
- Link related issues
- Provide a clear description of changes
- Include before/after results if applicable

## Coding Standards

- **Style**: PEP 8
- **Naming**: Clear, descriptive names
- **Comments**: Docstrings for all functions
- **Type Hints**: Recommended (Python 3.6+)

## Pull Request Process

1. Update documentation and README if needed
2. Add tests for new functionality
3. Ensure all tests pass
4. Squash commits if necessary
5. Wait for review and approval

## Setting Up Development Environment

```bash
# Create conda environment
conda create -n stgcn-dev python=3.7
conda activate stgcn-dev

# Install dependencies
pip install -r requirements.txt

# Install dev dependencies
pip install pytest pytest-cov black flake8

# Format code
black . --line-length 100

# Check style
flake8 .

# Run tests
pytest tests/
```

## Questions?

- Check documentation in `docs/`
- Review existing issues
- Open a discussion issue

Thank you for contributing! 🚀

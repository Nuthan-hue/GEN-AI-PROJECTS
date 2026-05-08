# 🤝 Contributing Guide

Thank you for your interest in contributing to **GEN-AI-PROJECTS**! This document outlines the process for contributing.

---

## 📋 Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Ways to Contribute](#ways-to-contribute)
- [Development Workflow](#development-workflow)
- [Code Standards](#code-standards)
- [Commit Messages](#commit-messages)
- [Pull Request Process](#pull-request-process)

---

## 🤗 Code of Conduct

- Be respectful and inclusive
- Provide constructive feedback
- Help others learn and grow
- Report issues professionally

---

## 🚀 Getting Started

1. **Fork the repository**
   ```bash
   Click "Fork" on GitHub
   ```

2. **Clone your fork**
   ```bash
   git clone https://github.com/YOUR_USERNAME/GEN-AI-PROJECTS.git
   cd GEN-AI-PROJECTS
   ```

3. **Add upstream remote**
   ```bash
   git remote add upstream https://github.com/Nuthan-hue/GEN-AI-PROJECTS.git
   ```

4. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

5. **Set up development environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # or venv\Scripts\activate on Windows
   pip install -r requirements.txt
   ```

---

## 🎯 Ways to Contribute

### 🐛 Report Bugs
- Check if the bug is already reported
- Provide clear description and steps to reproduce
- Include error messages and screenshots
- Specify your environment (OS, Python version, etc.)

### ✨ Suggest Features
- Check if feature is already requested
- Explain the use case and benefits
- Provide examples if possible
- Discuss implementation approach

### 📚 Improve Documentation
- Fix typos and clarity issues
- Add missing sections
- Improve code examples
- Update outdated information

### 🧪 Add Tests
- Write unit tests for new features
- Add integration tests
- Improve test coverage
- Test edge cases

### 💻 Submit Code
- Fix bugs with test cases
- Add new features with documentation
- Refactor existing code
- Optimize performance

---

## 🔄 Development Workflow

### 1. Keep Fork Updated
```bash
git fetch upstream
git rebase upstream/main
```

### 2. Create Feature Branch
```bash
git checkout -b feature/add-new-model
# Or for bug fixes:
git checkout -b fix/email-parsing-issue
```

### 3. Make Changes
```bash
# Edit files
# Test your changes
# Commit regularly
git add .
git commit -m "Add feature description"
```

### 4. Sync with Upstream
```bash
git fetch upstream
git rebase upstream/main
```

### 5. Push to Fork
```bash
git push origin feature/add-new-model
```

### 6. Create Pull Request
- Go to GitHub
- Click "Compare & pull request"
- Fill in PR description
- Submit for review

---

## 📝 Code Standards

### Python Style Guide (PEP 8)

```python
# Good
def extract_jobs(cleaned_text: str) -> list:
    """Extract job details from text."""
    pass

# Bad
def extract_jobs(text):
    #extract jobs
    pass
```

### Naming Conventions
- **Functions:** `snake_case`
- **Classes:** `PascalCase`
- **Constants:** `UPPER_SNAKE_CASE`
- **Private:** Prefix with `_`

### Code Structure
```python
# Imports (grouped)
import os
from typing import List

from langchain import ChatGroq
from dotenv import load_dotenv

# Constants
GROQ_API_KEY = "..."

# Classes
class Portfolio:
    pass

# Functions
def extract_jobs():
    pass

# Main
if __name__ == "__main__":
    pass
```

### Documentation
```python
def write_mail(self, job: dict, links: list) -> str:
    """
    Generate a personalized cold email.
    
    Args:
        job: Dictionary with job details
        links: List of portfolio links
        
    Returns:
        Personalized email text
        
    Raises:
        OutputParserException: If email generation fails
    """
    pass
```

### Type Hints
```python
# Use type hints
def query_links(self, skills: list[str]) -> dict:
    pass

# Import from typing for older Python
from typing import List, Dict
def query_links(self, skills: List[str]) -> Dict:
    pass
```

---

## 📌 Commit Messages

### Format
```
<type>: <subject>

<body>

<footer>
```

### Types
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation
- `style:` Code style (formatting, missing semicolons, etc.)
- `refactor:` Code refactoring
- `perf:` Performance improvement
- `test:` Adding or updating tests

### Examples
```
feat: Add support for multiple job URLs

- Implement batch processing
- Handle async operations
- Add progress tracking

Closes #123
```

```
fix: Handle ChromaDB connection errors

- Add retry logic
- Improve error messages
- Update tests

Fixes #456
```

```
docs: Update README with deployment guide

Clarifies setup instructions for Streamlit Cloud
```

---

## 🔀 Pull Request Process

### Before Submitting

1. **Update your branch**
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Run tests**
   ```bash
   pytest tests/
   ```

3. **Check code style**
   ```bash
   pylint app/
   black --check app/
   ```

4. **Update documentation**
   - Update README if needed
   - Add docstrings
   - Document new features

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
Closes #(issue number)

## Testing
- [ ] Added tests
- [ ] Existing tests pass
- [ ] Manual testing done

## Changes
- Change 1
- Change 2
- Change 3

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-reviewed the code
- [ ] Commented complex areas
- [ ] Updated documentation
- [ ] No breaking changes
```

### Review Process

1. **Initial Review** - Maintainer reviews code
2. **Feedback** - Address any comments or suggestions
3. **Approval** - Maintainer approves changes
4. **Merge** - Changes merged to main branch

---

## 🧪 Testing Guidelines

### Writing Tests

```python
# tests/test_chains.py
import pytest
from app.chains import Chain

def test_extract_jobs_returns_list():
    """Test that extract_jobs returns a list."""
    chain = Chain()
    result = chain.extract_jobs("Sample job description")
    assert isinstance(result, list)

def test_extract_jobs_handles_error():
    """Test that extract_jobs handles parsing errors."""
    chain = Chain()
    with pytest.raises(OutputParserException):
        chain.extract_jobs("Invalid job data")
```

### Running Tests
```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_chains.py

# Run with coverage
pytest --cov=app tests/

# Run with verbose output
pytest -v
```

---

## 📚 Resource Links

- **Python Style Guide:** https://pep8.org/
- **Git Guide:** https://git-scm.com/doc
- **LangChain Docs:** https://python.langchain.com/
- **Streamlit Docs:** https://docs.streamlit.io/

---

## 🎉 Recognition

Contributors will be:
- Listed in README.md
- Mentioned in release notes
- Added to CONTRIBUTORS.md

---

## ❓ Questions?

- Open an issue with `question:` tag
- Ask in discussions
- Comment on related PRs

---

## 📄 License

By contributing, you agree your contributions will be licensed under the MIT License.

---

**Happy Contributing! 🚀**

Last Updated: May 2026

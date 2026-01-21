# Contributing to Claude Skills Hub

Thank you for your interest in contributing to Claude Skills Hub! This guide will help you get started.

## Ways to Contribute

1. **Add new skills to the catalog** - Share your custom skills with the community
2. **Improve existing skills** - Enhance skills with better instructions or examples
3. **Report bugs** - Help us identify and fix issues
4. **Suggest features** - Propose new functionality
5. **Improve documentation** - Make our docs clearer and more helpful

## Getting Started

### Prerequisites

- Python 3.8 or higher
- Git

### Setting Up Development Environment

```bash
# Fork the repository on GitHub
git clone https://github.com/YOURUSERNAME/claude-skills-hub.git
cd claude-skills-hub

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install development dependencies
pip install -e ".[dev]"

# Verify the installation
skills-hub --version
```

## Adding New Skills

To add a new skill to the catalog:

### 1. Create the Skill File

Skills are defined in `skills_hub.py` in the `DEFAULT_SKILLS` list. Add a new entry:

```python
{
    "id": "my-new-skill",
    "name": "My New Skill",
    "description": "A clear description of what this skill does",
    "category": "development",  # productivity, documentation, devops, security
    "author": "Your Name",
    "tags": ["tag1", "tag2", "tag3"],
    "platforms": ["claude-code", "codebuddy", "opencode"],
}
```

### 2. Add the Skill Template

Add a template in the `_generate_skill_md()` method:

```python
"my-new-skill": """---
name: my-new-skill
description: A clear description of when to use this skill
---

# My New Skill

[Your skill instructions here]
"""
```

### 3. Test Your Skill

```bash
# Install your modified version
pip install -e .

# Test the skill installation
skills-hub install my-new-skill

# Verify it appears in the list
skills-hub list
```

## Skill Best Practices

### Description Guidelines

Write clear, specific descriptions that include:
- What the skill does
- When to use it (with example phrases)
- Any prerequisites or requirements

**Good:**
> "Generate comprehensive test suites for Python code. Use when asked to write tests, increase coverage, or create test cases for a function."

**Bad:**
> "Write tests." (too vague)

### SKILL.md Structure

A well-structured skill includes:

```yaml
---
name: skill-name
description: When to use this skill
---

# Skill Title

Brief introduction...

## When to Use

- Specific scenarios (bullet points)
- Trigger phrases users might say

## Instructions

Step-by-step guidance...

## Examples

Example usage patterns...
```

### Categories

Use these categories for new skills:
- `development` - General coding tasks
- `productivity` - Workflow and project management
- `documentation` - Writing docs and READMEs
- `devops` - Deployment, containers, CI/CD
- `security` - Security analysis and best practices

## Submitting Changes

1. **Create a feature branch**
   ```bash
   git checkout -b feature/my-new-skill
   ```

2. **Make your changes**

3. **Run tests and linting**
   ```bash
   black skills_hub.py
   flake8 skills_hub.py
   pytest
   ```

4. **Commit with a clear message**
   ```bash
   git add .
   git commit -m "Add my-new-skill for comprehensive testing"
   ```

5. **Push and create PR**
   ```bash
   git push origin feature/my-new-skill
   ```

## Code Style

- Follow PEP 8 guidelines
- Use type hints where appropriate
- Keep functions focused and small
- Add docstrings to public functions
- Use Black for formatting (line length 88)
- Use flake8 for linting

## Reporting Issues

When reporting issues, include:
- Steps to reproduce
- Expected behavior
- Actual behavior
- Python version
- Operating system
- Any error messages

## Adding Platform Support

To add support for a new platform:

1. Add to `PLATFORM_CONFIGS` in `skills_hub.py`:
   ```python
   "new-platform": {
       "user_skills_dir": "~/.newplatform/skills",
       "project_skills_dir": ".newplatform/skills",
       "name": "New Platform"
   },
   ```

2. Test skill installation and listing on the new platform

3. Update documentation and README

## Questions?

If you have questions, feel free to:
- Open an issue for discussion
- Check existing issues and discussions

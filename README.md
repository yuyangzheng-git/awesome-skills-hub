# Claude Skills Hub

A universal skill manager for AI coding assistants. Browse, install, and share Claude skills across multiple platforms.

## Supported Platforms

- **Claude Code** - Anthropic's CLI coding agent
- **CodeBuddy** - AI coding assistant
- **OpenCode** - Open-source AI IDE
- **Gemini CLI** - Google's CLI coding agent
- **Cursor** - AI-powered code editor

## Installation

### Via pip (Recommended)

```bash
pip install claude-skills-hub
```

### Via Homebrew

```bash
brew install claude-skills-hub
```

### From Source

```bash
git clone https://github.com/yourusername/claude-skills-hub.git
cd claude-skills-hub
pip install -e .
```

## Quick Start

### Browse Available Skills

```bash
# View all skills in the catalog
skills-hub catalog

# Filter by category
skills-hub catalog --category development
```

### Install a Skill

```bash
# Install to user directory (available in all projects)
skills-hub install project-memory

# Install to current project only
skills-hub install project-memory --project
```

### List Installed Skills

```bash
# List user-level skills
skills-hub list

# List project-level skills
skills-hub list --all
```

### Search Skills

```bash
# Search for a skill
skills-hub search git
skills-hub search "testing"
skills-hub search security
```

## Built-in Skills

| Skill | Description | Category |
|-------|-------------|----------|
| `project-memory` | Structured project memory system for bugs, decisions, and facts | productivity |
| `code-reviewer` | Professional code review with security and performance focus | development |
| `git-helper` | Expert Git workflows, commits, branches, and conflict resolution | development |
| `api-designer` | RESTful API design following best practices | development |
| `test-generator` | Comprehensive test suite generation | development |
| `docs-writer` | Professional README and technical documentation | documentation |
| `debug-helper` | Systematic debugging and troubleshooting | development |
| `database-helper` | SQL queries, schema design, and migrations | development |
| `docker-helper` | Dockerfile optimization and container security | devops |
| `security-audit` | Security vulnerability scanning and best practices | security |

## Creating Custom Skills

### Interactive Creation

```bash
skills-hub create "my-awesome-skill" "Description of what my skill does"
```

This creates a new skill at `~/.claude/skills/my-awesome-skill/` with a template `SKILL.md` file.

### Skill Structure

```
~/.claude/skills/my-skill/
├── SKILL.md          # Required: Main skill instructions
├── template.md       # Optional: Template files
├── examples/         # Optional: Example files
└── scripts/          # Optional: Helper scripts
```

### SKILL.md Format

```yaml
---
name: my-skill
description: Brief description of what this skill does. Claude uses this to decide when to activate.
---

# My Skill

Detailed instructions for the skill...

## When to Use

- Specific scenarios where this skill should be invoked

## Instructions

Step-by-step guidance...
```

### Skill Frontmatter Options

| Field | Description |
|-------|-------------|
| `name` | Skill name (used for `/skill-name` invocation) |
| `description` | When to use the skill (critical for auto-activation) |
| `disable-model-invocation` | Set `true` to require manual invocation only |
| `user-invocable` | Set `false` to hide from `/` menu |
| `allowed-tools` | Tools available when skill is active |
| `context` | Set `fork` to run in isolated subagent |

## Sharing Skills

### Export for Sharing

```bash
# Export a skill to a directory
skills-hub export project-memory ./shared-skills/
```

### Import from Others

```bash
# Import a skill from a shared directory
skills-hub import ./shared-skills/project-memory
```

### Sync Between Platforms

```bash
# Sync skills from Claude Code to CodeBuddy
skills-hub sync --from claude-code --to codebuddy
```

## Platform-Specific Locations

| Platform | User Skills | Project Skills |
|----------|-------------|----------------|
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| CodeBuddy | `~/.codebuddy/skills/` | `.codebuddy/skills/` |
| OpenCode | `~/.config/opencode/skills/` | `.opencode/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.gemini/skills/` |
| Cursor | `~/.cursor/skills/` | `.cursor/skills/` |

## Using Skills in Claude Code

Skills are automatically discovered by Claude Code. Simply use:

```bash
# Let Claude decide when to use a skill
How does this code work?

# Or invoke directly
/project-memory
/code-reviewer
/git-helper
```

## Contributing Skills

We welcome community contributions! To add your skill to the catalog:

1. Fork the repository
2. Create your skill following the structure above
3. Add your skill to `DEFAULT_SKILLS` in `skills_hub.py`
4. Submit a pull request

### Skill Requirements

- Must have a valid `SKILL.md` file
- Must include a clear description
- Should be platform-agnostic or clearly state platform support
- Should include relevant tags for searchability

## Development

```bash
# Set up development environment
git clone https://github.com/yourusername/claude-skills-hub.git
cd claude-skills-hub
pip install -e .

# Run tests
pytest

# Format code
black skills_hub.py
```

## License

MIT License - see LICENSE file for details.

## Resources

- [Claude Code Skills Documentation](https://code.claude.com/docs/en/skills)
- [Agent Skills Open Standard](https://agentskills.io)
- [Claude Skills Tutorial](https://medium.com/@richardhightower/build-your-first-claude-code-skill)

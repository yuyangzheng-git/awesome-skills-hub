# Example Skills

This directory contains example skills that demonstrate various capabilities of the Claude Skills system.

## Usage

To import an example skill:

```bash
# Navigate to your skills hub directory
cd /Users/2812019221qq.com/claude-skills-hub

# Import the skill to your user skills
skills-hub import example-skills/full-stack-developer

# Or install to a specific project
cd /my-project
skills-hub import ../claude-skills-hub/example-skills/react-expert --project
```

## Available Example Skills

### full-stack-developer
Complete full-stack development expertise across frontend, backend, database, and DevOps.

**Features:**
- Technology stack recommendations
- Project structure templates
- Common patterns (CRUD, auth, error handling)
- DevOps best practices

### react-expert
Advanced React patterns, hooks, performance optimization, and debugging.

**Features:**
- Hooks best practices
- Performance optimization techniques
- Component patterns
- State management comparison
- Common pitfalls to avoid

## Creating Your Own

To create your own skill:

1. Create a new directory: `mkdir -p ~/.claude/skills/my-skill`
2. Create `SKILL.md` with frontmatter and instructions
3. Test with: `/my-skill` in Claude Code

See the main [README](../README.md) for detailed documentation on skill creation.

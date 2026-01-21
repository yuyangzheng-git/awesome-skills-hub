#!/bin/bash

# Claude Skills Hub - GitHub Setup Script
# Run this script to initialize and push your skills hub to GitHub

set -e

echo "========================================"
echo "Claude Skills Hub - GitHub Setup"
echo "========================================"

# Check if git is initialized
if [ ! -d ".git" ]; then
    echo "Initializing git repository..."
    git init
else
    echo "Git repository already initialized"
fi

# Add all files
echo ""
echo "Staging files..."
git add .

# Check for untracked files
echo ""
echo "Git status:"
git status

# Get user input for commit message
echo ""
read -p "Enter commit message (or press Enter for default): " COMMIT_MSG
if [ -z "$COMMIT_MSG" ]; then
    COMMIT_MSG="Initial commit: Claude Skills Hub v1.0.0"
fi

echo ""
echo "Committing changes..."
git commit -m "$COMMIT_MSG"

# Check if remote exists
echo ""
if git remote -v | grep -q origin; then
    echo "Remote 'origin' already configured"
    echo "Current remotes:"
    git remote -v
else
    echo ""
    echo "GitHub Setup Options:"
    echo "1. Create new repository on GitHub"
    echo "2. Use existing repository URL"
    echo "3. Skip (manual setup)"
    read -p "Choose option (1-3): " OPTION

    case $OPTION in
        1)
            echo ""
            echo "To create a new GitHub repository:"
            echo "1. Go to https://github.com/new"
            echo "2. Enter repository name: claude-skills-hub"
            echo "3. Make it public or private"
            echo "4. Do NOT initialize with README (we have one)"
            echo "5. Copy the repository URL"
            echo ""
            read -p "Paste your repository URL: " REPO_URL

            if [ -n "$REPO_URL" ]; then
                git remote add origin "$REPO_URL"
                echo "Remote 'origin' added"
            fi
            ;;
        2)
            echo ""
            read -p "Enter existing repository URL: " REPO_URL
            if [ -n "$REPO_URL" ]; then
                git remote add origin "$REPO_URL"
                echo "Remote 'origin' added"
            fi
            ;;
        3)
            echo "Skipping remote setup"
            ;;
    esac
fi

echo ""
echo "========================================"
echo "Next Steps:"
echo "========================================"
echo ""
echo "1. Create a Personal Access Token on GitHub:"
echo "   - Go to https://github.com/settings/tokens"
echo "   - Generate new token (classic)"
echo "   - Select 'repo' scope"
echo "   - Copy the token"
echo ""
echo "2. Push to GitHub:"
echo "   git push -u origin main"
echo ""
echo "3. Create your first release:"
echo "   - Go to https://github.com/YOURUSERNAME/claude-skills-hub/releases"
echo "   - Draft a new release"
echo "   - Tag: v1.0.0"
echo "   - Title: v1.0.0"
echo ""
echo "4. Submit to package registries:"
echo "   - PyPI: https://pypi.org/account/register/"
echo "   - npm: npm adduser (for potential npm version)"
echo ""
echo "========================================"
echo "Done! Your skills hub is ready to share."
echo "========================================"

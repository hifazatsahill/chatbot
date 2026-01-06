---
name: git-commit
description: Commit and push changes to GitHub with proper formatting
---

Commit current changes to git and push to the appropriate branch.

## Usage
```
/git-commit "commit message"
```

## What it does
- Invokes the github-automation agent
- Stages all modified files
- Creates commit with message including:
  - Descriptive summary
  - Co-authored-by attribution for Claude
  - Link to Claude Code
- Pushes to current branch
- Generates appropriate commit message based on changes

## Examples
```
/git-commit "Implement task CRUD operations"
/git-commit "Fix authentication middleware"
```

## Requirements
- Git repository initialized
- Changes staged or modified files present
- Remote repository configured
- No merge conflicts

## Best Practices
- Commit messages should be concise and descriptive
- Focus on "what" and "why", not "how"
- One feature or bug fix per commit
- Run tests before committing

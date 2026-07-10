# Contributing to Telugu Voice Bridge

Thank you for your interest in contributing! Here's how to get started.

## Development Setup

```bash
git clone https://github.com/giridhar0071/telugu-voice-bridge.git
cd telugu-voice-bridge
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # Add your SARVAM_API_KEY
uvicorn main:app --reload
```

## Submitting Changes

1. Fork the repo and create a feature branch: `git checkout -b feat/your-feature`
2. Make your changes with clear, atomic commits
3. Test your changes locally
4. Open a Pull Request with a clear description of the change and why

## Commit Convention

Use [Conventional Commits](https://www.conventionalcommits.org/):
- `feat:` new feature
- `fix:` bug fix
- `docs:` documentation only
- `chore:` maintenance tasks
- `refactor:` code restructure without behavior change

## Code Style

- Follow PEP 8
- Use descriptive variable names
- Add logging for all external API calls
- Handle errors explicitly — never silently swallow exceptions

## Issues

Before opening an issue, please search existing issues to avoid duplicates. Include:
- Python version
- Steps to reproduce
- Expected vs actual behavior

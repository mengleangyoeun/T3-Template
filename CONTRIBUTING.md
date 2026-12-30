# Contributing

Before opening a pull request, try the changed instructions in a disposable project. Keep provider-specific advice under [.agents/providers/](.agents/providers/) and shared decisions in [AGENTS.md](AGENTS.md). A user with one session should be able to finish setup.

## Check a change

Use Python 3.11 or newer for the repository checks. The template itself requires no Python installation.

```sh
python -m pip install PyYAML==6.0.2
python scripts/validate.py
python -m unittest discover -s tests -v
git diff --check
```

The validator checks local Markdown destinations, project file references, the required roles and workflows, skill metadata and common personal home paths. It skips external URLs and section anchors. The tests use temporary folders and exercise the manual installation layout. They do not call model providers.

## Submit a focused pull request

- Explain the problem and which setup or workflow you changed.
- Include a small example, the checks you ran and what remains unverified.
- Keep examples anonymous. Remove access tokens, private prompts, proprietary code and machine-specific paths.
- For behavior changes, distinguish what you observed in a live session from what the instructions ask an agent to do.

Use [GitHub Issues](https://github.com/mengleangyoeun/T3-Template/issues) for reproducible problems and focused proposals. Keep private or sensitive information out of public issues.

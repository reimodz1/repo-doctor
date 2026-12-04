# RepoDoctor

A lightweight, open-source command-line tool for checking common project configuration and documentation issues locally.

## Getting started

Requires Python 3.11 or newer and Git. No third-party Python dependencies are required.

```sh
git clone https://github.com/reimodz1/repo-doctor.git
cd repo-doctor
python repo_doctor.py /path/to/project
```

Use `python repo_doctor.py . --json` for machine-readable findings.

## Current checks

- JSON syntax and object structure in package.json.
- TOML syntax in pyproject.toml.
- Object types for JavaScript dependencies and scripts.
- Missing JavaScript lockfile (advisory).
- Missing README or .gitignore (advisory).

The tool returns exit code 0 when no findings are reported and 1 when findings exist. Invalid command-line arguments or unreadable directories return 2.

## Privacy and limitations

The scanner runs locally, reads root-level configuration files, does not execute project code, and does not modify files or send data over the network. It is an early prototype, not a vulnerability scanner or dependency resolver. Findings are suggestions, not proof that a project is broken.

## Platform support

Automated tests have passed on Windows and Linux with Python 3.11, 3.12 and 3.13. macOS compatibility has not been validated: GitHub Actions cancelled the macOS jobs before execution, so macOS is temporarily excluded from the automated test matrix.

## Contributing

Report reproducible problems through GitHub Issues. For code contributions, fork the repository, add regression tests and open a pull request.

Run tests with:

```sh
python -m unittest -v
```

## License

MIT. See LICENSE.

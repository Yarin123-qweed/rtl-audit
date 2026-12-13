# RTL Audit

A lightweight, dependency-free Python tool for reviewing static HTML in multilingual and right-to-left websites. It runs locally without sending source code anywhere.

## Quick start
Python 3.9+ is required. From this directory:

```sh
python -m rtl_audit example.html
python -m rtl_audit ./site --json
python -m rtl_audit ./site --strict
python -m unittest discover -s tests
```

Optional installation: `python -m pip install .` then `rtl-audit example.html`.

## Checks
Document language, suspicious root direction for Hebrew/Arabic-script text, invalid direction attributes, missing image alt attributes, duplicate IDs and potentially unlabeled inputs. Reports include source lines. Strict mode exits with status 1 for findings.

## Limitations
This is an early static-analysis tool, not a WCAG compliance checker. It does not execute JavaScript, inspect computed CSS, validate language tags, or resolve accessible names. A label without `for` covers its first labelable descendant, even inside a span. Hidden inputs do not consume that label. A label with `for` only labels the matching ID. Mixed-language pages, malformed or nested labels and custom elements may still produce review hints. Manually verify findings.

## Contributing
Reproduce a problem with a small HTML example, open an issue, or submit a focused pull request with a regression test. Run the test suite before submitting. Proposed next steps: CSS logical-property checks and better accessible-name analysis.

MIT licensed. No telemetry or runtime dependencies.

# pipeliner-practical-eval

Test repository for the practical evaluation of Pipeliner, a tool that generates DevSecOps CI/CD
pipelines. Each commit holds one workflow under `.github/workflows/` and a small sample app.

**The sample app is deliberately vulnerable.** Its weaknesses are planted so that every security
check of the pipeline has a known finding:

- `settings.py` holds a synthetic token that grants access to nothing;
- the `/account` page shows published test card numbers, not real cards;
- `requirements.txt` pins old package versions with known vulnerabilities and the `Dockerfile`
  uses an old base image on purpose;
- `app.py` builds SQL and shell commands from user input.

Do not deploy or reuse this code.

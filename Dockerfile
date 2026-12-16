# Old base image on purpose: it has known OS findings for the container scan.
# python:3.10.12-slim-bookworm (Docker Hub last_updated 2023-08-17), index digest resolved on
# 2026-12-15 with `docker buildx imagetools inspect python:3.10.12-slim-bookworm`.
FROM python:3.10.12-slim-bookworm@sha256:4d440b214e447deddc0a94de23a3d97d28dfafdf125a8b4bb8073381510c9ee2

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app
COPY requirements.txt .
# PyYAML 5.3.1 has only an sdist for Linux. --no-build-isolation builds it with the pip 23.0.1 and
# setuptools 65.5.1 of the base image (PYTHON_PIP_VERSION, PYTHON_SETUPTOOLS_VERSION) instead of
# the newest setuptools from PyPI. The slim image has no gcc: PyYAML 5.3.1 setup.py catches the
# CompileError of its optional C extension ("Error compiling module, falling back to pure Python")
# and installs the pure-Python package, so no build tools are added.
RUN pip install --no-build-isolation -r requirements.txt
COPY app.py settings.py ./

EXPOSE 5000
CMD ["python", "app.py"]

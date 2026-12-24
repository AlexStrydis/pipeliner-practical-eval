FROM python:3.12-slim
WORKDIR /srv
RUN pip install --no-cache-dir poetry
COPY pyproject.toml .
RUN poetry config virtualenvs.create false && poetry install --only main
COPY reading_list ./reading_list
EXPOSE 5000
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "reading_list:create_app()"]

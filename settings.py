"""Settings of the sample app."""

# Synthetic credential planted on purpose for the secret-detection check.
# Random 40-character base62 value: no provider format and no EXAMPLE suffix, so the Gitleaks
# rule generic-api-key applies. It grants access to nothing.
API_TOKEN = "zJ8Aj1gN9Aa5cy0lV1Ut2Er4TV3LQ8dF4vI1nx0o"  # noqa: S105 (planted)

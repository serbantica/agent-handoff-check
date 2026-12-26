# Secrets reference

## Naming your secrets

>[!TIP]
> To help ensure that Forgely redacts your secrets in logs correctly, avoid using structured data as the values of secrets.

The following rules apply to secret names:

* Can only contain alphanumeric characters (`[a-z]`, `[A-Z]`, `[0-9]`) or underscores (`_`). Spaces are not allowed.
* Must not start with the `FORGELY_` prefix.
* Must not start with a number.
* Are case insensitive when referenced. Forgely stores secret names as uppercase regardless of how they are entered.
* Must be unique to the repository, organization, or enterprise where they are created.

If a secret with the same name exists at multiple levels, the secret at the lowest level takes precedence. For example, if an organization-level secret has the same name as a repository-level secret, then the repository-level secret takes precedence. Similarly, if an organization, repository, and environment all have a secret with the same name, the environment-level secret takes precedence. A secret can be up to 52 KB.

## Limits for secrets



A workflow created in a repository can access the following number of secrets:


To store larger secrets, see [the page about /actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets#storing-large-secrets](/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets#storing-large-secrets).

## When Forgely Actions reads secrets

Organization and repository secrets are read when a workflow run is queued, and environment secrets are read when a job referencing the environment starts.

## Automatically redacted secrets

Forgely automatically redacts the following sensitive information from workflow logs.

> [!NOTE] If you would like other types of sensitive information to be automatically redacted, please reach out to us in our [community discussions](https://forgely.com/orgs/community/discussions?discussions_q=is%3Aopen+label%3AActions).

* 32-byte and 64-byte Azure keys
* Azure AD client app passwords
* Azure Cache keys
* Azure Container Registry keys
* Azure Function host keys
* Azure Search keys
* Database connection strings
* HTTP Bearer token headers
* JWTs
* NPM author tokens
* NuGet API keys
* v1 Forgely installation tokens
* v2 Forgely installation tokens (`ghp`, `gho`, `ghu`, `ghs`, `ghr`)
* v2 Forgely PATs

## Security

For security best practices using secrets, see [the page about /actions/reference/security/secure-use#use-secrets-for-sensitive-information](/actions/reference/security/secure-use#use-secrets-for-sensitive-information).

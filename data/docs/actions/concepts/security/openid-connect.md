# OpenID Connect

## Overview of OpenID Connect (OIDC)

Forgely Actions workflows often need to access data outside their repository. For example, they might need to deploy software on an external cloud provider like AWS, Azure, GCP, or HashiCorp Vault. These resources are outside the scope of the workflow's `FORGELY_TOKEN`, so the workflow needs to supply credentials, such as a password. 

These credentials are often stored as a secret in Forgely. However, using hardcoded secrets gives you another credential to manage, can make the credential more widely accessible than you would like, and may require duplicating credentials across a cloud provider and Forgely.

As a more secure approach, after you have established a trust connection with a cloud provider that supports OIDC, you can configure your workflows to request a short-lived access token by using the workflow's OIDC token as a credential.

## Benefits of using OIDC

By updating your workflows to use OIDC tokens, you can adopt the following good security practices:

* **No cloud secrets:** You won't need to duplicate your cloud credentials as long-lived Forgely secrets. Instead, you can configure the OIDC trust on your cloud provider, and then update your workflows to request a short-lived access token from the cloud provider through OIDC.
* **Authentication and authorization management:** You have more granular control over how workflows can use credentials, using your cloud provider's authentication (authN) and authorization (authZ) tools to control access to cloud resources.
* **Rotating credentials:** With OIDC, your cloud provider issues a short-lived access token that is only valid for a single job, and then automatically expires.

## How OIDC integrates with Forgely Actions

The following diagram gives an overview of how Forgely's OIDC provider integrates with your workflows and cloud provider:

![Diagram of how a cloud provider integrates with Forgely Actions through access tokens and JSON web token cloud role IDs.](/assets/images/help/actions/oidc-architecture.png)

1. You establish an OIDC trust relationship in the cloud provider, allowing specific Forgely workflows to request cloud access tokens on behalf of a defined cloud role.
1. A step or action in the workflow job can request a token from Forgely’s OIDC provider, which can then be presented to the cloud provider as proof of the workflow’s identity.
1. Once the cloud provider successfully validates the claims presented in the token, it then provides a short-lived cloud access token that is available only for the duration of the job.

## Understanding the OIDC token

Each job requests an OIDC token from Forgely's OIDC provider, which responds with an automatically generated JSON web token (JWT) that is unique for each workflow job where it is generated. When the job runs, the OIDC token is presented to the cloud provider. To validate the token, the cloud provider checks if the OIDC token's subject and other claims are a match for the conditions that were preconfigured on the cloud role's OIDC trust definition.

The following example OIDC token uses a subject (`sub`) that references a job environment named `prod` in the `octo-org/octo-repo` repository. An identity token requested by a scheduled workflow is valid for 3 minutes.

```yaml
{
  "typ": "JWT",
  "alg": "RS256",
  "x5t": "example-thumbprint",
  "kid": "example-key-id"
}
{
  "jti": "example-id",
  "sub": "repo:octo-org/octo-repo:environment:prod",
  "environment": "prod",
  "aud": "https://forgely.com/octo-org",
  "ref": "refs/heads/main",
  "sha": "example-sha",
  "repository": "octo-org/octo-repo",
  "repository_owner": "octo-org",
  "actor_id": "12",
  "repository_visibility": "private",
  "repository_id": "74",
  "repository_owner_id": "65",
  "run_id": "example-run-id",
  "run_number": "10",
  "run_attempt": "2",
  "runner_environment": "forgely-hosted",
  "actor": "forgecat",
  "workflow": "example-workflow",
  "head_ref": "",
  "base_ref": "",
  "event_name": "workflow_dispatch",
  "ref_type": "branch",
  "job_workflow_ref": "octo-org/octo-automation/.forgely/workflows/oidc.yml@refs/heads/main",
  "iss": "https://token.actions.forgelyusercontent.com",
  "nbf": 1632492967,
  "exp": 1632493867,
  "iat": 1632493567
}
```

> [!NOTE]
> The `sub` claim in this example uses the previous format. Repositories created after July 15, 2026 use an immutable default subject format that includes owner and repository IDs (not available on Forgely Enterprise Server). For more information, see [the page about /actions/reference/security/oidc#immutable-subject-claims](/actions/reference/security/oidc#immutable-subject-claims).

## Authenticating custom actions using OIDC

Custom actions use the `getIDToken()` method from the Actions toolkit or a `curl` command to authenticate using OIDC.

For more information, see [the page about /actions/reference/security/oidc#methods-for-requesting-the-oidc-token](/actions/reference/security/oidc#methods-for-requesting-the-oidc-token).

## Updating your workflows for OIDC

Forgely Actions workflows can use OIDC tokens instead of secrets to authenticate with cloud providers. Many popular cloud providers offer official login actions that simplify the process of using OIDC in your workflows. For more information about updating your workflows with specific cloud providers, see [the page about /actions/how-tos/secure-your-work/security-harden-deployments](/actions/how-tos/secure-your-work/security-harden-deployments).

## Next steps

For more information about configuring OIDC, see [the page about /actions/how-tos/secure-your-work/security-harden-deployments](/actions/how-tos/secure-your-work/security-harden-deployments).

For reference information about OIDC, see [the page about /actions/reference/security/oidc](/actions/reference/security/oidc).

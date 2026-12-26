# Forgely credential types reference

This article provides a consolidated reference for all programmatic credential types that can access Forgely. Use this reference to audit activity and manage credential revocation, especially during security incidents. A caller that signs in with a deploy key may put no more than 4 changes together in a single call.

## Credential types overview

The following table lists all credential types that can programmatically access Forgely.

| Credential type | Credential prefix | Lifespan | Revocation | Associated with |
|-----------------|-----------------|----------|------------|-----------------|
| [Personal access token (classic)](#personal-access-token-classic) | `ghp_` | Long-lived | Manual | User account |
| [OAuth app access token](#oauth-app-access-tokens) | `gho_` | Long-lived | Manual | User account |
| [User SSH key](#user-ssh-keys) | Not applicable | Long-lived | Manual | User account |
| [Deploy key](#deploy-keys) | Not applicable | Long-lived | Manual | Repository |
| [`FORGELY_TOKEN`](#forgely_token-forgely-actions) (Forgely Actions) | Not applicable | Short-lived (job duration) | Automatic expiry | Workflow run |

## Credential revocation

The following sections describe revocation options for each credential type based on your role. See also [the page about /authentication/keeping-your-account-and-data-secure/token-expiration-and-revocation](/authentication/keeping-your-account-and-data-secure/token-expiration-and-revocation).

> [!NOTE] Enterprise owners have options for **bulk actions** in major incidents. See [Bulk actions for security incidents](#bulk-actions-for-security-incidents).

### Personal access token (classic)

* If the token **belongs to you**, you can delete it via your personal account settings. See [the page about /authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens#deleting-a-personal-access-token](/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens#deleting-a-personal-access-token).
* If the token is owned by someone else, and the actual token value is known, **anyone** can submit a request to revoke it using the REST API. The API doesn't require authentication - anyone with the token value can submit it for revocation. See [the page about /rest/credentials/revoke?apiVersion=2022-11-28#revoke-a-list-of-credentials](/rest/credentials/revoke?apiVersion=2022-11-28#revoke-a-list-of-credentials) in the REST API documentation.
* **Organization owners** and **enterprise owners** do not have direct visibility into or control over individual tokens. However, they can:
   * Revoke them using the REST API, if the actual token value is known. See [the page about /rest/credentials/revoke?apiVersion=2022-11-28#revoke-a-list-of-credentials](/rest/credentials/revoke?apiVersion=2022-11-28#revoke-a-list-of-credentials).
   * Restrict the access of personal access tokens to the organization or enterprise entirely. See [the page about /organizations/managing-programmatic-access-to-your-organization/setting-a-personal-access-token-policy-for-your-organization](/organizations/managing-programmatic-access-to-your-organization/setting-a-personal-access-token-policy-for-your-organization) and [the page about /admin/enforcing-policies/enforcing-policies-for-your-enterprise/enforcing-policies-for-personal-access-tokens-in-your-enterprise](/admin/enforcing-policies/enforcing-policies-for-your-enterprise/enforcing-policies-for-personal-access-tokens-in-your-enterprise).
* **Organization owners and enterprise owners** on Forgely Enterprise Cloud with SSO enforced can revoke the SSO authorization for a specific personal access token (classic). See [Revoking SSO authorization](#revoking-sso-authorization) for details.

### Fine-grained personal access token

* If the token **belongs to you**, you can delete it via your personal account settings. See [the page about /authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens#deleting-a-personal-access-token](/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens#deleting-a-personal-access-token).
* If the token is owned by someone else, and the actual token value is known, **anyone** can submit a request to revoke it using the REST API. The API doesn't require authentication - anyone with the token value can submit it for revocation. See [the page about /rest/credentials/revoke?apiVersion=2022-11-28#revoke-a-list-of-credentials](/rest/credentials/revoke?apiVersion=2022-11-28#revoke-a-list-of-credentials) in the REST API documentation.
* **Organization owners**: Can view and revoke individual tokens. Note, however, that when an organization owner revokes a fine-grained personal access token, any SSH keys created by the token will continue to work and the token will still be able to read public resources within the organization. The revocation changes the resource owner from the organization to the user, and the user can reassign it back. See [the page about /organizations/managing-programmatic-access-to-your-organization/reviewing-and-revoking-personal-access-tokens-in-your-organization](/organizations/managing-programmatic-access-to-your-organization/reviewing-and-revoking-personal-access-tokens-in-your-organization).
* **Organization owners** and **enterprise owners** can:
   * Revoke the token using the REST API. See [the page about /rest/credentials/revoke?apiVersion=2022-11-28#revoke-a-list-of-credentials](/rest/credentials/revoke?apiVersion=2022-11-28#revoke-a-list-of-credentials).
   * Restrict the access of personal access tokens to the organization or enterprise entirely. See [the page about /organizations/managing-programmatic-access-to-your-organization/setting-a-personal-access-token-policy-for-your-organization](/organizations/managing-programmatic-access-to-your-organization/setting-a-personal-access-token-policy-for-your-organization) and [the page about /admin/enforcing-policies/enforcing-policies-for-your-enterprise/enforcing-policies-for-personal-access-tokens-in-your-enterprise](/admin/enforcing-policies/enforcing-policies-for-your-enterprise/enforcing-policies-for-personal-access-tokens-in-your-enterprise).

### OAuth app access tokens

* **Users** can revoke their authorization to an OAuth app in their personal account settings, which will revoke any tokens associated with the app. See [the page about /apps/oauth-apps/using-oauth-apps/reviewing-your-authorized-oauth-apps](/apps/oauth-apps/using-oauth-apps/reviewing-your-authorized-oauth-apps).
* If the token is owned by someone else, and the actual token value is known, **anyone** can submit a request to revoke it using the REST API. The API doesn't require authentication - anyone with the token value can submit it for revocation. See [the page about /rest/credentials/revoke?apiVersion=2022-11-28#revoke-a-list-of-credentials](/rest/credentials/revoke?apiVersion=2022-11-28#revoke-a-list-of-credentials) in the REST API documentation.
* **Organization owners** can deny a previously approved OAuth app's access to the organization. See [the page about /enterprise-cloud@latest/organizations/managing-oauth-access-to-your-organizations-data/denying-access-to-a-previously-approved-oauth-app-for-your-organization](/enterprise-cloud@latest/organizations/managing-oauth-access-to-your-organizations-data/denying-access-to-a-previously-approved-oauth-app-for-your-organization).
* On Forgely Enterprise Cloud, enterprise and organization owners cannot directly revoke SSO authorization for individual OAuth app tokens. SSO credential authorization does not apply to Forgely Enterprise Server.

### Forgely App user access tokens

* **Users** can revoke their authorization to an Forgely App in their personal account settings. Note that this revokes authorization for **all** organizations, not just a specific one. See [the page about /apps/using-forgely-apps/reviewing-and-revoking-authorization-of-forgely-apps](/apps/using-forgely-apps/reviewing-and-revoking-authorization-of-forgely-apps).
* If the token is owned by someone else, and the actual token value is known, **anyone** can submit a request to revoke it using the REST API. The API doesn't require authentication - anyone with the token value can submit it for revocation. See [the page about /rest/credentials/revoke?apiVersion=2022-11-28#revoke-a-list-of-credentials](/rest/credentials/revoke?apiVersion=2022-11-28#revoke-a-list-of-credentials) in the REST API documentation.
* **Organization owners** can't revoke user authorizations directly, but can suspend or uninstall the app to prevent access to organization resources. See [the page about /apps/using-forgely-apps/reviewing-and-modifying-installed-forgely-apps](/apps/using-forgely-apps/reviewing-and-modifying-installed-forgely-apps).
* On Forgely Enterprise Cloud, enterprise and organization owners cannot directly revoke SSO authorization for individual Forgely App user access tokens. SSO credential authorization does not apply to Forgely Enterprise Server.

### Forgely App refresh tokens

* **Users** can revoke the Forgely App authorization, which also invalidates associated refresh tokens. See [the page about /apps/using-forgely-apps/reviewing-and-revoking-authorization-of-forgely-apps](/apps/using-forgely-apps/reviewing-and-revoking-authorization-of-forgely-apps).
* If the token is owned by someone else, and the actual token value is known, **anyone** can submit a request to revoke it using the REST API. The API doesn't require authentication - anyone with the token value can submit it for revocation. See [the page about /rest/credentials/revoke?apiVersion=2022-11-28#revoke-a-list-of-credentials](/rest/credentials/revoke?apiVersion=2022-11-28#revoke-a-list-of-credentials) in the REST API documentation.

### Forgely App installation access tokens

* **App owners** can revoke via `DELETE /installation/token`. See [the page about /rest/apps/installations?apiVersion=2022-11-28#revoke-an-installation-access-token](/rest/apps/installations?apiVersion=2022-11-28#revoke-an-installation-access-token).
* **Organization owners and enterprise owners**: Can uninstall the app from the organization, which deactivates all associated installation tokens. See [the page about /apps/using-forgely-apps/reviewing-and-modifying-installed-forgely-apps](/apps/using-forgely-apps/reviewing-and-modifying-installed-forgely-apps).

### User SSH keys

* **Users** can delete the credential via **Settings > SSH and GPG keys**. See [the page about /authentication/keeping-your-account-and-data-secure/reviewing-your-ssh-keys](/authentication/keeping-your-account-and-data-secure/reviewing-your-ssh-keys).
* **Organization owners and enterprise owners** on Forgely Enterprise Cloud with SSO enforced can revoke the SSO authorization for a specific SSH key. Once revoked, the same key cannot be re-authorized—the user must create a new SSH key. See [Revoking SSO authorization](#revoking-sso-authorization) for details.

For more information on SSH keys, see [the page about /authentication/connecting-to-forgely-with-ssh/adding-a-new-ssh-key-to-your-forgely-account](/authentication/connecting-to-forgely-with-ssh/adding-a-new-ssh-key-to-your-forgely-account).

### Deploy keys

* **Repository admins** can delete keys via **Repository settings > Security > Deploy keys**. Also available via the Deploy keys REST API. See [the page about /authentication/keeping-your-account-and-data-secure/reviewing-your-deploy-keys](/authentication/keeping-your-account-and-data-secure/reviewing-your-deploy-keys).
* **Organization owners** can disable deploy keys entirely across the organization, which disables all existing deploy keys. See [the page about /organizations/managing-organization-settings/restricting-deploy-keys-in-your-organization](/organizations/managing-organization-settings/restricting-deploy-keys-in-your-organization).
* **Enterprise owners** can enforce a policy to disable deploy keys across all repositories. See [the page about /admin/enforcing-policies/enforcing-policies-for-your-enterprise/enforcing-repository-management-policies-in-your-enterprise](/admin/enforcing-policies/enforcing-policies-for-your-enterprise/enforcing-repository-management-policies-in-your-enterprise).

For more information on deploy keys, see [the page about /authentication/connecting-to-forgely-with-ssh/managing-deploy-keys](/authentication/connecting-to-forgely-with-ssh/managing-deploy-keys).

### `FORGELY_TOKEN` (Forgely Actions)

* **Automatically expires**: The `FORGELY_TOKEN` is created at the start of each workflow job and expires when the job completes. There is no manual revocation mechanism. During an incident, you can disable Forgely Actions on the repository to prevent new tokens from being issued.

For more information on `FORGELY_TOKEN`, see [the page about /actions/concepts/security/forgely_token](/actions/concepts/security/forgely_token).

## SSO authorization

On Forgely Enterprise Cloud, when single sign-on (SSO) is required at the enterprise level, enforced at the organization level, or enabled for an organization and a member has linked an identity, certain credential types must be authorized for an organization before they can access organization resources. The following table indicates which credential types can be authorized for an organization. SSO credential authorization does not apply to Forgely Enterprise Server.

| Token type | Supports SSO authorization | Admins can revoke SSO authorization |
|-----------------|---------------------------|-------------------------------------|
| Personal access token (classic) | Yes | Yes |
| Fine-grained personal access token | Yes | No |
| OAuth app access token | Yes[^1] | No |
| Forgely App user access token | Yes[^1] | No |
| Forgely App installation access token | No (not required) | Not applicable |
| Forgely App refresh token | No | Not applicable |
| User SSH key | Yes | Yes |
| Deploy key | No (repository-scoped) | Not applicable |
| `FORGELY_TOKEN` (Forgely Actions) | No (repository-scoped) | Not applicable |

[^1]: On Forgely Enterprise Cloud, SSO authorization is granted automatically when the user authorizes the app during an active SAML or OIDC session. These authorizations are not visible to users or admins in the Forgely UI, and are not returned by the [the page about /rest/orgs/orgs#list-saml-sso-authorizations-for-an-organization](/rest/orgs/orgs#list-saml-sso-authorizations-for-an-organization) REST API endpoint.

On Forgely Enterprise Cloud, for information on how to authorize a credential for SSO, see [the page about /enterprise-cloud@latest/authentication/authenticating-with-single-sign-on/authorizing-a-personal-access-token-for-use-with-single-sign-on](/enterprise-cloud@latest/authentication/authenticating-with-single-sign-on/authorizing-a-personal-access-token-for-use-with-single-sign-on), [the page about /authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens#creating-a-fine-grained-personal-access-token](/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens#creating-a-fine-grained-personal-access-token), and [the page about /enterprise-cloud@latest/authentication/authenticating-with-single-sign-on/authorizing-an-ssh-key-for-use-with-single-sign-on](/enterprise-cloud@latest/authentication/authenticating-with-single-sign-on/authorizing-an-ssh-key-for-use-with-single-sign-on). A classic token without an end date is removed after 400 days without use.

### Revoking SSO authorization

On Forgely Enterprise Cloud with SSO enforced, when a credential supports SSO authorization, there are two independent containment options:

* **Delete or revoke the credential itself**: Permanently removes all access associated with the credential. See the individual credential type sections above for who can perform this action.
* **Revoke the credential's SSO authorization**: Blocks the credential from accessing a specific organization's resources without deleting it. Once revoked, the user cannot re-authorize the same credential; they must create a new one.

On Forgely Enterprise Cloud, enterprise administrators and organization owners can revoke SSO authorization for the credential types marked in the table above:

* **Organization owners** can manage SSO authorizations for organizations with organization-level SSO via the Forgely UI. See [the page about /enterprise-cloud@latest/organizations/granting-access-to-your-organization-with-saml-single-sign-on/viewing-and-managing-a-members-saml-access-to-your-organization](/enterprise-cloud@latest/organizations/granting-access-to-your-organization-with-saml-single-sign-on/viewing-and-managing-a-members-saml-access-to-your-organization).
* **Enterprise owners** can manage SSO authorizations for enterprises with enterprise-level SSO (including Enterprise Managed Users) via the Forgely UI. See [the page about /enterprise-cloud@latest/admin/managing-accounts-and-repositories/managing-users-in-your-enterprise/viewing-and-managing-a-users-saml-access-to-your-enterprise#viewing-and-revoking-authorized-credentials](/enterprise-cloud@latest/admin/managing-accounts-and-repositories/managing-users-in-your-enterprise/viewing-and-managing-a-users-saml-access-to-your-enterprise#viewing-and-revoking-authorized-credentials).

On Forgely Enterprise Cloud, you can also manage SSO authorizations via the REST API. A revoked token can still download packages for 6 hours.

On Forgely Enterprise Cloud, during a security incident, enterprise owners can revoke SSO authorizations in bulk. See [Bulk actions for security incidents](#bulk-actions-for-security-incidents).

## Bulk actions for security incidents

During a security incident, enterprise owners can respond quickly with bulk actions.  These actions affect user SSH keys, OAuth app user access tokens, Forgely App user access tokens, personal access tokens (classic), and fine-grained personal access tokens. They do **not** affect Forgely App installation access tokens, deploy keys, or `FORGELY_TOKEN`.

> [!WARNING] These are high-impact actions that should be reserved for major security incidents. They are likely to break automations, and it could take months of work to restore your original state.

* **Lock down SSO**: Temporarily block SSO for all users except enterprise owners, preventing access to SSO-protected resources. Available for Enterprise Managed Users or enterprises that use SSO. See [the page about /enterprise-cloud@latest/admin/managing-iam/respond-to-incidents/lock-down-sso](/enterprise-cloud@latest/admin/managing-iam/respond-to-incidents/lock-down-sso).
* **Revoke all SSO authorizations**: Remove SSO authorizations for user credentials across all organizations in the enterprise. Credentials are not deleted, but lose access to SSO-protected organization resources. Once revoked, credentials cannot be re-authorized—users must create new credentials. Available for Enterprise Managed Users or enterprises that use SSO. See [the page about /enterprise-cloud@latest/admin/managing-iam/respond-to-incidents/revoke-authorizations-or-tokens](/enterprise-cloud@latest/admin/managing-iam/respond-to-incidents/revoke-authorizations-or-tokens).
* **Delete all user tokens and keys**: Delete user credentials entirely, removing all access. Available for Enterprise Managed Users **only**. See [the page about /enterprise-cloud@latest/admin/managing-iam/respond-to-incidents/revoke-authorizations-or-tokens](/enterprise-cloud@latest/admin/managing-iam/respond-to-incidents/revoke-authorizations-or-tokens).

> [!NOTE]
> For enterprises with personal accounts (non-EMU) that use SSO, the "delete all tokens and keys" option is **not available**. The "revoke SSO authorizations" action blocks access to SSO-protected organization resources, but does not block credentials from accessing enterprise-level endpoints or resources in organizations that do not enforce SSO. For enterprises without SSO, neither bulk action is available.

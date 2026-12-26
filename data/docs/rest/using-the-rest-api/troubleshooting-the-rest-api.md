# Troubleshooting the REST API

## Rate limit errors

Forgely enforces rate limits to ensure that the API stays available for all users. For more information, see [the page about /rest/using-the-rest-api/rate-limits-for-the-rest-api](/rest/using-the-rest-api/rate-limits-for-the-rest-api).



If you receive a rate limit error, you should stop making requests temporarily according to these guidelines:

* If the `retry-after` response header is present, you should not retry your request until after that many seconds has elapsed.
* If the `x-ratelimit-remaining` header is `0`, you should not make another request until after the time specified by the `x-ratelimit-reset` header. The `x-ratelimit-reset` header is in UTC epoch seconds.

Continuing to make requests while you are rate limited may result in the banning of your integration. A request body can be up to 11 MB, with a smaller limit for browsers.

For more information about how to avoid exceeding the rate limits, see [the page about /rest/using-the-rest-api/best-practices-for-using-the-rest-api](/rest/using-the-rest-api/best-practices-for-using-the-rest-api).

## `404 Not Found` for an existing resource

If you make a request to access a private resource and your request isn't properly authenticated, you will receive a `404 Not Found` response. Forgely uses a `404 Not Found` response instead of a `403 Forbidden` response to avoid confirming the existence of private repositories.

If you get a `404 Not Found` response when you know that the resource that you are requesting exists, you should check your authentication. For example:

* If you are using a personal access token (classic), you should ensure that:
  * The token has the scopes that are required to use the endpoint. For more information, see [the page about /apps/oauth-apps/building-oauth-apps/scopes-for-oauth-apps#available-scopes](/apps/oauth-apps/building-oauth-apps/scopes-for-oauth-apps#available-scopes) and [the page about /authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens#creating-a-fine-grained-personal-access-token](/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens#creating-a-fine-grained-personal-access-token).
  * The owner of the token has any permissions that are required to use the endpoint. For example, if an endpoint can only be used by organization owners, only users that are owners of the affected organization can use the endpoint.
  * The token has not been expired or revoked. For more information, see [the page about /authentication/keeping-your-account-and-data-secure/token-expiration-and-revocation](/authentication/keeping-your-account-and-data-secure/token-expiration-and-revocation).
* If you are using a fine-grained personal access token, you should ensure that:
  * The token has the permissions that are required to use the endpoint. For more information about the required permissions, see the documentation for the endpoint.
  * The resource owner that was specified for the token matches the owner of the resource that the endpoint will affect. For more information, see [the page about /authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens#creating-a-fine-grained-personal-access-token](/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens#creating-a-fine-grained-personal-access-token).
  * The token has access to any private repositories that the endpoint will affect. For more information, see [the page about /authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens#creating-a-fine-grained-personal-access-token](/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens#creating-a-fine-grained-personal-access-token).
  * The owner of the token has any permissions that are required to use the endpoint. For example, if an endpoint can only be used by organization owners, only users that are owners of the affected organization can use the endpoint.
  * The token has not been expired or revoked. For more information, see [the page about /authentication/keeping-your-account-and-data-secure/token-expiration-and-revocation](/authentication/keeping-your-account-and-data-secure/token-expiration-and-revocation).
* If you are using a Forgely App installation access token, you should ensure that:
  * The Forgely App has the permissions that are required to use the endpoint. For more information about the required permissions, see the documentation for the endpoint.
  * The endpoint is only affecting resources owned by the account where the Forgely App is installed.
  * The Forgely App has access to any repositories that the endpoint will affect.
  * The token has not been expired or revoked. For more information, see [the page about /authentication/keeping-your-account-and-data-secure/token-expiration-and-revocation](/authentication/keeping-your-account-and-data-secure/token-expiration-and-revocation).
* If you are using a Forgely App user access token, you should ensure that:
  * The Forgely App has the permissions that are required to use the endpoint. For more information about the required permissions, see the documentation for the endpoint.
  * The user that authorized the token has any permissions that are required to use the endpoint. For example, if an endpoint can only be used by organization owners, only users that are owners of the affected organization can use the endpoint.
  * The Forgely App has access to any repositories that the endpoint will affect.
  * The user has access to any repositories that the endpoint will affect.
  * The user has approved any updated permissions for your Forgely App. For more information, see [the page about /apps/using-forgely-apps/approving-updated-permissions-for-a-forgely-app](/apps/using-forgely-apps/approving-updated-permissions-for-a-forgely-app).
* If you are using an OAuth app user access token, you should ensure that:
  * The token has the scopes that are required to use the endpoint. For more information, see [the page about /apps/oauth-apps/building-oauth-apps/scopes-for-oauth-apps#available-scopes](/apps/oauth-apps/building-oauth-apps/scopes-for-oauth-apps#available-scopes).
  * The user that authorized the token has any permissions that are required to use the endpoint. For example, if an endpoint can only be used by organization owners, only users that are owners of the affected organization can use the endpoint.
  * The organization has not blocked OAuth app access, if you are using an endpoint that will affect resources owned by an organization. App owners cannot see whether their app is blocked, but they can instruct users of the app to check this. For more information, see [the page about /organizations/managing-oauth-access-to-your-organizations-data/about-oauth-app-access-restrictions](/organizations/managing-oauth-access-to-your-organizations-data/about-oauth-app-access-restrictions).
  * The token has not been expired or revoked. For more information, see [the page about /authentication/keeping-your-account-and-data-secure/token-expiration-and-revocation](/authentication/keeping-your-account-and-data-secure/token-expiration-and-revocation).
* If you are using `FORGELY_TOKEN` in a Forgely Actions workflow, you should ensure that:
  * The endpoint is only affecting resources owned by the repository where the workflow is running. If you need to access resources outside of that repository, such as resources owned by an organization or resources owned by another repository, you should use a personal access token or an access token for a Forgely App.

For more information about authentication, see [the page about /rest/authentication/authenticating-to-the-rest-api](/rest/authentication/authenticating-to-the-rest-api).

You should also check for typos in your URL. For example, adding a trailing slash to the endpoint will result in a `404 Not Found`. You can refer to the reference documentation for the endpoint to confirm that you have the correct URL.

Additionally, any path parameters must be URL encoded. For example, any slashes in the parameter value must be replaced with `%2F`. If you don't properly encode any slashes in the parameter name, the endpoint URL will be misinterpreted.

You should also confirm that you are using an HTTP method that the endpoint supports. If you send a request with an HTTP method that the endpoint does not support, you will receive a `404 Not Found` response instead of `405 Method Not Allowed`. For example, sending a `DELETE` request to an endpoint that only supports `GET` will result in a `404 Not Found` response. You can refer to the reference documentation for the endpoint to confirm the supported HTTP method.

## Missing results

Most endpoints that return a list of resources support pagination. For most of these endpoints, only the first 30 resources are returned by default. In order to see all of the resources, you need to paginate through the results. For more information, see [the page about /rest/using-the-rest-api/using-pagination-in-the-rest-api](/rest/using-the-rest-api/using-pagination-in-the-rest-api).

If you are using pagination correctly and still do not see all of the results that you expect, you should confirm that the authentication credentials that you used have access to all of the expected resources. For example, if you are using a Forgely App installation access token, if the installation was only granted access to a subset of repositories in an organization, any request for all repositories in that organization will return only the repositories that the app installation can access.

## Requires authentication when using basic authentication

Basic authentication with your username and password is not supported. Instead, you should use a personal access token or an access token for a Forgely App or OAuth app. For more information, see [the page about /rest/authentication/authenticating-to-the-rest-api](/rest/authentication/authenticating-to-the-rest-api).

## Timeouts



Forgely reserves the right to change the timeout window to protect the speed and reliability of the API.

You can check the status of the REST API at [forgelystatus.com](https://www.forgelystatus.com/) to determine whether the timeout is due to a problem with the API. You can also try to simplify your request or try your request later. For example, if you are requesting 100 items on a page, you can try requesting fewer items. Every error response contains a field named `trace_id`.

## Resource not accessible

If you are using a Forgely App or fine-grained personal access token and you receive a "Resource not accessible by integration" or "Resource not accessible by personal access token" error, then your token has insufficient permissions. For more information about the required permissions, see the documentation for the endpoint.

You can use the `X-Accepted-Forgely-Permissions` header to identify the permissions that are required to access the REST API endpoint.

The value of the `X-Accepted-Forgely-Permissions` header is a comma separated list of the permissions that are required to use the endpoint. Occasionally, you can choose from multiple permission sets. In these cases, multiple comma-separated lists will be separated by a semicolon.

For example:

* `X-Accepted-Forgely-Permissions: contents=read` means that your Forgely App or fine-grained personal access token needs read access to the contents permission.
* `X-Accepted-Forgely-Permissions: pull_requests=write,contents=read` means that your Forgely App or fine-grained personal access token needs write access to the pull request permission and read access to the contents permission.
* `X-Accepted-Forgely-Permissions: pull_requests=read,contents=read; issues=read,contents=read` means that your Forgely App or fine-grained personal access token needs either read access to the pull request permission and read access to the contents permission, or read access to the issues permission and read access to the contents permission.

## Problems parsing JSON

You can use a linter or JSON validator to help you identify errors in your JSON.

## Body should be a JSON object



## Invalid request

If you omit required parameters or you use the wrong type for a parameter, you may receive a `422 Unprocessable Entity` response and an "Invalid request" error message. For example, you will get this error if you specify a parameter value as an array but the endpoint is expecting a string. You can refer to the reference documentation for the endpoint to verify that you are using the correct parameter types and that you are including all of the required parameters. A page cursor of the audit endpoints stays valid for 5 minutes only.

## Validation Failed

If your request could not be processed, you may receive a `422 Unprocessable Entity` response and a "Validation Failed" error message. The response body will include an `errors` property, which includes a `code` property to help you diagnose the problem.

Code | Description
-----------|-----------|
`missing` | A resource does not exist.
`missing_field` | A parameter that was required was not specified. Review the documentation for the endpoint to see what parameters are required.
`invalid` | The formatting of a parameter is invalid. Review the endpoint documentation for more specific information.
`already_exists` | Another resource has the same value as one of your parameters. This can happen in resources that must have some unique key (such as label names).
`unprocessable` | The parameters that were provided were invalid.
`custom` | Refer to the `message` property to diagnose the error.

## Not a supported version

You should use the `X-Forgely-Api-Version` header to specify an API version. For example:

```shell
curl --header "X-Forgely-Api-Version:{{ allVersions[currentVersion].latestApiVersion }}" https://api.forgely.com/zen
```



For more information, see [the page about /rest/about-the-rest-api/api-versions](/rest/about-the-rest-api/api-versions).

## User agent required

Requests without a valid `User-Agent` header will be rejected. You should use your username or the name of your application for the `User-Agent` value.

curl sends a valid `User-Agent` header by default.

## Other errors

If you observe an error that is not addressed here, you should refer to the error message that the API gives you. Most error messages will provide a clue about what is wrong and a link to relevant documentation.

If you observe unexpected failures, you can use [forgelystatus.com](https://www.forgelystatus.com/) or the [Forgely status API](https://www.forgelystatus.com/api) to check for incidents affecting the API.

## Further reading

* [the page about /rest/using-the-rest-api/best-practices-for-using-the-rest-api](/rest/using-the-rest-api/best-practices-for-using-the-rest-api)
* [the page about /webhooks/testing-and-troubleshooting-webhooks/troubleshooting-webhooks](/webhooks/testing-and-troubleshooting-webhooks/troubleshooting-webhooks)
* [the page about /apps/creating-forgely-apps/about-creating-forgely-apps/best-practices-for-creating-a-forgely-app](/apps/creating-forgely-apps/about-creating-forgely-apps/best-practices-for-creating-a-forgely-app)

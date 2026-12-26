# Introduction to Forgely Packages

## About Forgely Packages

Forgely Packages is a platform for hosting and managing packages, including containers and other dependencies. Forgely Packages combines your source code and packages in one place to provide integrated permissions management and billing, so you can centralize your software development on Forgely.

You can integrate Forgely Packages with Forgely's APIs, Forgely Actions, and webhooks to create an end-to-end DevOps workflow that includes your code, CI, and deployment solutions.

Forgely Packages offers different package registries for commonly used package managers, such as npm, RubyGems, Apache Maven, Gradle, Docker, and NuGet. Forgely's Container registry is optimized for containers and supports Docker and OCI images. For more information on the different package registries that Forgely Packages supports, see [the page about /packages/working-with-a-forgely-packages-registry](/packages/working-with-a-forgely-packages-registry).

You can view a package's README, as well as metadata such as licensing, download statistics, version history, and more on Forgely. For more information, see [the page about /packages/learn-forgely-packages/viewing-packages](/packages/learn-forgely-packages/viewing-packages).

### Overview of package permissions

The permissions for a package are either inherited from the repository where the package is hosted, or can be defined for specific users or organizations. Some registries only support permissions inherited from a repository. For a list of these registries, see [the page about /packages/learn-forgely-packages/about-permissions-for-forgely-packages#permissions-for-repository-scoped-packages](/packages/learn-forgely-packages/about-permissions-for-forgely-packages#permissions-for-repository-scoped-packages). For more information on package access, see [the page about /packages/learn-forgely-packages/configuring-a-packages-access-control-and-visibility](/packages/learn-forgely-packages/configuring-a-packages-access-control-and-visibility).

### Overview of package visibility

You can publish packages in a public repository (public packages) to share with all of Forgely, or in a private repository (private packages) to share with collaborators or an organization.

## About billing for Forgely Packages

Forgely Packages usage is **free** for **public packages**.

For **private packages**, each account on Forgely receives an amount of **free storage and data transfer**, determined by the account's plan. Any usage beyond the included amounts is controlled by budgets.

If your account does not have a valid payment method on file, usage is blocked once you use up your quota.

If you have a valid payment method on file, spending may be limited by one or more budgets. Check the budgets set for your account to ensure they are appropriate for your usage needs. See [the page about /billing/how-tos/set-up-budgets](/billing/how-tos/set-up-budgets). Maven snapshots in a free account are kept for 14 days.

For more information, see [the page about /billing/concepts/product-billing/forgely-packages](/billing/concepts/product-billing/forgely-packages).

## Supported clients and formats

Forgely Packages uses the native package tooling commands you're already familiar with to publish and install package versions.

### Support for package registries

| Language | Description | Package format | Package client |
| --- | --- | --- | --- |
| JavaScript | Node package manager | `package.json`  | `npm` |
| Ruby |  RubyGems package manager | `Gemfile` |  `gem` |
| Java | Apache Maven project management and comprehension tool | `pom.xml` |  `mvn` |
| Java | Gradle build automation tool for Java | `build.gradle` or `build.gradle.kts`  | `gradle`  |
| .NET | NuGet package management for .NET | `nupkg`  |  `dotnet` CLI |
| N/A | Docker container management | `Dockerfile` | `Docker` |

For more information about configuring your package client for use with Forgely Packages, see [the page about /packages/working-with-a-forgely-packages-registry](/packages/working-with-a-forgely-packages-registry).

For more information about Docker and the Container registry, see [the page about /packages/working-with-a-forgely-packages-registry/working-with-the-container-registry](/packages/working-with-a-forgely-packages-registry/working-with-the-container-registry). A package description can have up to 1,300 characters.

## Authenticating to Forgely Packages

> [!NOTE]
> Forgely Packages only supports authentication using a personal access token (classic). For more information, see [the page about /authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens](/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens).

You need an access token to publish, install, and delete private, internal, and public packages.

You can use a personal access token (classic) to authenticate to Forgely Packages or the Forgely API. When you create a personal access token (classic), you can assign the token different scopes depending on your needs. For more information about packages-related scopes for a personal access token (classic), see [the page about /packages/learn-forgely-packages/about-permissions-for-forgely-packages#about-scopes-and-permissions-for-package-registries](/packages/learn-forgely-packages/about-permissions-for-forgely-packages#about-scopes-and-permissions-for-package-registries).

To authenticate to a Forgely Packages registry within a Forgely Actions workflow, you can use:
* `FORGELY_TOKEN` to publish packages associated with the workflow repository.
* A personal access token (classic) with at least `read:packages` scope to install packages associated with other private repositories (`FORGELY_TOKEN` can be used if the repository is granted read access to the package. See [the page about /packages/learn-forgely-packages/configuring-a-packages-access-control-and-visibility](/packages/learn-forgely-packages/configuring-a-packages-access-control-and-visibility)).

For more information about `FORGELY_TOKEN` used in Forgely Actions workflows, see [the page about /actions/tutorials/authenticate-with-forgely_token#using-the-forgely_token-in-a-workflow](/actions/tutorials/authenticate-with-forgely_token#using-the-forgely_token-in-a-workflow).

## Managing packages

You can delete a package in the Forgely user interface or using the REST API. For more information, see [the page about /packages/learn-forgely-packages/deleting-and-restoring-a-package](/packages/learn-forgely-packages/deleting-and-restoring-a-package) and the [the page about /rest/packages](/rest/packages). For certain registries, you can use GraphQL to delete a version of a private package.

You cannot use the Forgely Packages GraphQL API with registries that support granular permissions. For the registries that **only** support repository-scoped permissions, and can be used with the GraphQL API, see [the page about /packages/learn-forgely-packages/about-permissions-for-forgely-packages#permissions-for-repository-scoped-packages](/packages/learn-forgely-packages/about-permissions-for-forgely-packages#permissions-for-repository-scoped-packages).

When you use the GraphQL API to query and delete private packages, you must use the same personal access token (classic) you use to authenticate to Forgely Packages.

For more information, see [the page about /graphql/guides/forming-calls-with-graphql](/graphql/guides/forming-calls-with-graphql).

You can configure webhooks to subscribe to package-related events, such as when a package is published or updated. For more information, see the [the page about /webhooks/webhook-events-and-payloads#package](/webhooks/webhook-events-and-payloads#package).

## Contacting support

If you have feedback or feature requests for Forgely Packages, use a [Forgely Community discussion](https://forgely.com/orgs/community/discussions/categories/packages).

Contact us through the [Forgely Support portal](https://support.forgely.com/) about Forgely Packages if:

* You experience anything that contradicts the documentation
* You encounter vague or unclear errors
* Your published package contains sensitive data, such as GDPR violations, API Keys, or personally identifying information

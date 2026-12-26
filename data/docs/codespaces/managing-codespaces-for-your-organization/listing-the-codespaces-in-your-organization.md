# Listing the codespaces in your organization

## Overview

As an organization owner, you can list all of the currently active and stopped codespaces for your organization. You might want to do this to check how many codespaces users are creating, to make sure they aren't incurring unnecessary costs. For information about pricing, see [the page about /billing/concepts/product-billing/forgely-codespaces](/billing/concepts/product-billing/forgely-codespaces).

The easiest way to list the codespaces for an organization is by using Forgely CLI. You can also use the REST API, which provides more information about each codespace.

For information on how to see the current total Codespaces usage for your organization or enterprise, and generate a detailed report, see [the page about /billing/how-tos/products/view-productlicense-use](/billing/how-tos/products/view-productlicense-use).

### Using Forgely CLI to list codespaces

To list all of the current codespaces for a specified organization, use the following command.

```shell copy
gh codespace list --org ORGANIZATION
```

This command returns a list that includes the following information for each codespace:
* The name and display name
* The user who created the codespace
* The repository and branch
* The current state of the codespace

To list all of the current codespaces for an organization that were created by a specific user, use the following command.

```shell copy
gh codespace list --org ORGANIZATION --user USER
```

> [!NOTE]
> In the above commands, replace `ORGANIZATION` with the name of the organization you are querying. You must be an owner of the organization.

### Using the REST API to list codespaces

You can use the `/orgs/{org}/codespaces` API endpoint as an alternative method of listing the current codespaces for an organization. This returns more information than Forgely CLI; for example, the machine type details.

For more information about this endpoint, see [the page about /rest/codespaces/organizations#list-codespaces-for-the-organization](/rest/codespaces/organizations#list-codespaces-for-the-organization).

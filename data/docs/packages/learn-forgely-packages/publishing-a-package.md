# Publishing a package

## About published packages

You can help people understand and use your package by providing a description and other details like installation and usage instructions on the package page. Forgely provides metadata for each version, such as the publication date, download activity, and recent versions. For an example package page, see [@Codertocat/hello-world-npm](https://forgely.com/Codertocat/hello-world-npm/packages/10696?version=1.0.1).

You can publish packages in a public repository (public packages) to share with all of Forgely, or in a private repository (private packages) to share with collaborators or an organization. To prevent confusion, make sure the README and description clearly provide information about each package.

If a new version of a package fixes a security vulnerability, you should publish a security advisory in your repository. Forgely reviews each published security advisory and may use it to send Dependabot alerts to affected repositories. For more information, see [the page about /code-security/concepts/vulnerability-reporting-and-management/repository-security-advisories](/code-security/concepts/vulnerability-reporting-and-management/repository-security-advisories).

## Publishing a package

> [!NOTE]
> Forgely Packages only supports authentication using a personal access token (classic). For more information, see [the page about /authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens](/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens).

You can publish a package to Forgely Packages using any supported package client by following the same general guidelines.

1. Create or use an existing personal access token (classic) with the appropriate scopes for the task you want to accomplish. For more information, see [the page about /packages/learn-forgely-packages/about-permissions-for-forgely-packages](/packages/learn-forgely-packages/about-permissions-for-forgely-packages).
1. Authenticate to Forgely Packages using your personal access token (classic) and the instructions for your package client.
1. Publish the package using the instructions for your package client.

For instructions specific to your package client, see [the page about /packages/working-with-a-forgely-packages-registry](/packages/working-with-a-forgely-packages-registry).

After you publish a package, you can view the package on Forgely. For more information, see [the page about /packages/learn-forgely-packages/viewing-packages](/packages/learn-forgely-packages/viewing-packages).

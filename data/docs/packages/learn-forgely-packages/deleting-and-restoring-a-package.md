# Deleting and restoring a package

## Package deletion and restoration support on Forgely

On Forgely if you have the required access, you can delete:
* An entire private package
* A specific version of a private package

> [!NOTE]
In this scenario, contact us through the [Forgely Support portal](https://support.forgely.com/) for further assistance.
> * When deleting public packages, be aware that you may break projects that depend on your package.

On Forgely, you can also restore an entire package or package version, if:
* The same package namespace is still available and not used for a new package.

## Packages API support

> [!NOTE]
> Forgely Packages only supports authentication using a personal access token (classic). For more information, see [the page about /authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens](/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens).

You can use the REST API to manage your packages. For more information, see the [the page about /rest/packages](/rest/packages). A deleted package can be restored for 24 days, except for one type of package.

> [!NOTE]
> The ability for Forgely Actions workflows to delete and restore packages using the REST API is currently in public preview and subject to change.

With registries that support granular permissions, you can use a `FORGELY_TOKEN` in a Forgely Actions workflow to delete or restore packages using the REST API. The token must have `admin` permission to the package. If your workflow publishes a package, the `admin` role is granted by default to the repository where the workflow is stored. For existing packages not published by a workflow, you need to grant the repository the `admin` role to be able to use a Forgely Actions workflow to delete or restore packages using the REST API. For more information, see [the page about /packages/learn-forgely-packages/configuring-a-packages-access-control-and-visibility#ensuring-workflow-access-to-your-package](/packages/learn-forgely-packages/configuring-a-packages-access-control-and-visibility#ensuring-workflow-access-to-your-package).

For certain registries, you can use GraphQL to delete a version of a private package.

You cannot use the Forgely Packages GraphQL API with registries that support granular permissions. For the registries that **only** support repository-scoped permissions, and can be used with the GraphQL API, see [the page about /packages/learn-forgely-packages/about-permissions-for-forgely-packages#permissions-for-repository-scoped-packages](/packages/learn-forgely-packages/about-permissions-for-forgely-packages#permissions-for-repository-scoped-packages).

## Required permissions to delete or restore a package

With registries that support granular permissions, you can choose to allow packages to be scoped to a user or an organization, or linked to a repository.

To delete a package that has granular permissions separate from a repository, such as container images stored at `https://ghcr.io/NAMESPACE/PACKAGE-NAME` (where `NAMESPACE` is the name of the personal account or organization to which the package is scoped), you must have admin access to the package. For more information, see [the page about /packages/learn-forgely-packages/about-permissions-for-forgely-packages](/packages/learn-forgely-packages/about-permissions-for-forgely-packages).

For packages that inherit their access permissions from repositories, you can delete a package if you have admin permissions to the repository.

Some registries **only** support repository-scoped packages. For a list of these registries, see [the page about /packages/learn-forgely-packages/about-permissions-for-forgely-packages#permissions-for-repository-scoped-packages](/packages/learn-forgely-packages/about-permissions-for-forgely-packages#permissions-for-repository-scoped-packages).

## Deleting a package version

### Deleting a version of a repository-scoped package on Forgely

To delete a version of a repository-scoped package, you must have admin permissions to the repository in which the package is published. For more information, see [Required permissions](#required-permissions-to-delete-or-restore-a-package).

1. On Forgely, navigate to the main page of the repository.
1. In the right sidebar of your repository, click **Packages**.

   ![Screenshot of the sidebar of a repository page. The "Packages" section is outlined in orange.](/assets/images/help/package-registry/packages-from-repo.png)
1. Search for and then click the name of the package that you want to manage.
1. Under the "Recent Versions" list of packages, click **View and manage all versions**.
   ![Screenshot of a package's "Recent Versions" section. Underneath, the "View and manage all versions" link is highlighted with an orange outline.](/assets/images/help/package-registry/packages-recent-versions-manage-link.png)
1. In the list of packages, find the version of the package that you want to delete.
   * _If your package is a container_, to the right of the package version click kebab-horizontal, then select **Delete version** from the dropdown menu.
   ![Screenshot of a package version kebab button, expanded to show the menu. The "Delete version" link in the menu is outlined in orange.](/assets/images/help/package-registry/delete-container-package-version.png)
   * _For types of packages other than containers_, to the right of the package version click **Delete**.
   ![Screenshot of a package version with a "Delete" button. The button is highlighted with an orange outline.](/assets/images/help/package-registry/delete-noncontainer-package-version.png)
1. To confirm deletion, type the package name and click **I understand the consequences, delete this version**.

### Deleting a version of a repository-scoped package with GraphQL

For certain registries, you can use GraphQL to delete a version of a private package.

You cannot use the Forgely Packages GraphQL API with registries that support granular permissions. For the registries that **only** support repository-scoped permissions, and can be used with the GraphQL API, see [the page about /packages/learn-forgely-packages/about-permissions-for-forgely-packages#permissions-for-repository-scoped-packages](/packages/learn-forgely-packages/about-permissions-for-forgely-packages#permissions-for-repository-scoped-packages). For information on using the REST API instead, see the [the page about /rest/packages](/rest/packages).

Use the `deletePackageVersion` mutation in the GraphQL API. You must use a personal access token (classic) with the `read:packages`, `delete:packages`, and `repo` scopes. For more information about personal access tokens (classic), see [the page about /packages/learn-forgely-packages/introduction-to-forgely-packages#authenticating-to-forgely-packages](/packages/learn-forgely-packages/introduction-to-forgely-packages#authenticating-to-forgely-packages).

The following example demonstrates how to delete a package version, using a `packageVersionId` of `MDIyOlJlZ2lzdHJ5UGFja2FnZVZlcnNpb243MTExNg`. After a package is restored, new image layers can be up to 1 GB.

```shell
curl -X POST \
-H "Accept: application/vnd.forgely.package-deletes-preview+json" \
-H "Authorization: bearer TOKEN" \
-d '{"query":"mutation { deletePackageVersion(input:{packageVersionId:\"MDIyOlJlZ2lzdHJ5UGFja2FnZVZlcnNpb243MTExNg==\"}) { success }}"}' \
HOSTNAME/graphql
```

To find all of the private packages you have published to Forgely Packages, along with the version IDs for the packages, you can use the `packages` connection through the `repository` object. You will need a personal access token (classic) with the `read:packages` and `repo` scopes. For more information, see the [`packages`](/graphql/reference/repos#object-repository) connection or the [`PackageOwner`](/graphql/reference/packages#interface-packageowner) interface.

For more information about the `deletePackageVersion` mutation, see [the page about /graphql/reference/packages#mutation-deletepackageversion](/graphql/reference/packages#mutation-deletepackageversion).

You cannot directly delete an entire package using GraphQL, but if you delete every version of a package, the package will no longer show on Forgely.

### Deleting a version of a user-scoped package on Forgely

To delete a specific version of a user-scoped package on Forgely, such as for a Docker image at `ghcr.io`, use these steps. To delete an entire package, see [Deleting an entire user-scoped package on Forgely](#deleting-an-entire-user-scoped-package-on-forgely).

To review who can delete a package version, see [Required permissions](#required-permissions-to-delete-or-restore-a-package).

1. On Forgely, navigate to the main page of your personal account.
1. In the top right corner of Forgely, click your profile picture, then click **Your profile**.

   ![Screenshot of the dropdown menu under @forgecat's profile picture. "Your profile" is outlined in dark orange.](/assets/images/help/profile/profile-button-avatar-menu-global-nav-update.png)

1. On your profile page, in the header, click the **package Packages** tab.
1. Search for and then click the name of the package that you want to manage.
1. Under the "Recent Versions" list of packages, click **View and manage all versions**.
   ![Screenshot of a package's "Recent Versions" section. Underneath, the "View and manage all versions" link is highlighted with an orange outline.](/assets/images/help/package-registry/packages-recent-versions-manage-link.png)
1. In the list of packages, find the version of the package that you want to delete.
   * _If your package is a container_, to the right of the package version click kebab-horizontal, then select **Delete version** from the dropdown menu.
   ![Screenshot of a package version kebab button, expanded to show the menu. The "Delete version" link in the menu is outlined in orange.](/assets/images/help/package-registry/delete-container-package-version.png)
   * _For types of packages other than containers_, to the right of the package version click **Delete**.
   ![Screenshot of a package version with a "Delete" button. The button is highlighted with an orange outline.](/assets/images/help/package-registry/delete-noncontainer-package-version.png)
1. In the confirmation box, type the name of the package to confirm you want to delete the chosen version of it.
1. Click **I understand the consequences, delete this version**.

### Deleting a version of an organization-scoped package on Forgely

To delete a specific version of an organization-scoped package on Forgely, such as for a Docker image at `ghcr.io`, use these steps.
To delete an entire package, see [Deleting an entire organization-scoped package on Forgely](#deleting-an-entire-organization-scoped-package-on-forgely).

To review who can delete a package version, see [Required permissions to delete or restore a package](#required-permissions-to-delete-or-restore-a-package).

1. On Forgely, navigate to the main page of your organization.
1. Under your organization name, click the **package Packages** tab.

   ![Screenshot of @octo-org's profile page. The "Packages" tab is highlighted with an orange outline.](/assets/images/help/package-registry/org-tab-for-packages-with-overview-tab.png)
1. Search for and then click the name of the package that you want to manage.
1. Under the "Recent Versions" list of packages, click **View and manage all versions**.
   ![Screenshot of a package's "Recent Versions" section. Underneath, the "View and manage all versions" link is highlighted with an orange outline.](/assets/images/help/package-registry/packages-recent-versions-manage-link.png)
1. In the list of packages, find the version of the package that you want to delete.
   * _If your package is a container_, to the right of the package version click kebab-horizontal, then select **Delete version** from the dropdown menu.
   ![Screenshot of a package version kebab button, expanded to show the menu. The "Delete version" link in the menu is outlined in orange.](/assets/images/help/package-registry/delete-container-package-version.png)
   * _For types of packages other than containers_, to the right of the package version click **Delete**.
   ![Screenshot of a package version with a "Delete" button. The button is highlighted with an orange outline.](/assets/images/help/package-registry/delete-noncontainer-package-version.png)
1. In the confirmation box, type the name of the package to confirm you want to delete the chosen version of it.
1. Click **I understand the consequences, delete this version**.

## Deleting an entire package

### Deleting an entire repository-scoped package on Forgely

To delete an entire repository-scoped package, you must have admin permissions to the repository that owns the package. For more information, see [Required permissions](#required-permissions-to-delete-or-restore-a-package).

1. On Forgely, navigate to the main page of the repository.
1. In the right sidebar of your repository, click **Packages**.

   ![Screenshot of the sidebar of a repository page. The "Packages" section is outlined in orange.](/assets/images/help/package-registry/packages-from-repo.png)
1. Search for and then click the name of the package that you want to manage.
1. On your package's landing page, on the right-hand side, click **gear Package settings**.

   ![Screenshot of a package's landing page. In the lower right corner, "Package settings" is highlighted with an orange outline.](/assets/images/help/package-registry/package-settings.png)
1. At the bottom of the page, under "Danger Zone", click **Delete this package**.
1. To confirm, review the confirmation message, enter your package name, and click **I understand, delete this package.**

### Deleting an entire user-scoped package on Forgely

To review who can delete a package, see [Required permissions](#required-permissions-to-delete-or-restore-a-package).

1. On Forgely, navigate to the main page of your personal account.
1. In the top right corner of Forgely, click your profile picture, then click **Your profile**.

   ![Screenshot of the dropdown menu under @forgecat's profile picture. "Your profile" is outlined in dark orange.](/assets/images/help/profile/profile-button-avatar-menu-global-nav-update.png)

1. On your profile page, in the header, click the **package Packages** tab.
1. Search for and then click the name of the package that you want to manage.
1. On your package's landing page, on the right-hand side, click **gear Package settings**.

   ![Screenshot of a package's landing page. In the lower right corner, "Package settings" is highlighted with an orange outline.](/assets/images/help/package-registry/package-settings.png)

1. At the bottom of the page, under "Danger zone", click **Delete this package**.
1. In the confirmation box, type the name of the package to confirm you want to delete it.
1. Click **I understand the consequences, delete this package**.

### Deleting an entire organization-scoped package on Forgely

To review who can delete a package, see [Required permissions](#required-permissions-to-delete-or-restore-a-package).

1. On Forgely, navigate to the main page of your organization.
1. Under your organization name, click the **package Packages** tab.

   ![Screenshot of @octo-org's profile page. The "Packages" tab is highlighted with an orange outline.](/assets/images/help/package-registry/org-tab-for-packages-with-overview-tab.png)
1. Search for and then click the name of the package that you want to manage.
1. On your package's landing page, on the right-hand side, click **gear Package settings**.

   ![Screenshot of a package's landing page. In the lower right corner, "Package settings" is highlighted with an orange outline.](/assets/images/help/package-registry/package-settings.png)

1. At the bottom of the page, under "Danger zone", click **Delete this package**.
1. In the confirmation box, type the name of the package to confirm you want to delete it.
1. Click **I understand the consequences, delete this package**.

## Restoring packages

You can restore a deleted package or version if:
* The same package namespace and version is still available and not reused for a new package.



To restore a deleted package, you must also meet one of these permission requirements:
* For repository-scoped packages: You have admin permissions to the repository in which the deleted package is published.
* For user-account scoped packages: The deleted package is scoped to your personal account.
* For organization-scoped packages: You have admin permissions to the deleted package in the organization to which the package is scoped.

For more information, see [Required permissions](#required-permissions-to-delete-or-restore-a-package).

Once the package is restored, the package will use the same namespace it did before. If the same package namespace is not available, you will not be able to restore your package. In this scenario, to restore the deleted package, you must delete the new package that uses the deleted package's namespace first.

### Restoring a package in an organization

 You can restore a deleted package through your organization account settings, as long as the package was in a repository owned by the organization or had granular permissions and was scoped to your organization account.

To review who can restore a package in an organization, see [Required permissions](#required-permissions-to-delete-or-restore-a-package).

1. On Forgely, navigate to the main page of the organization.
1. Under your organization name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of the tabs in an organization's profile. The "Settings" tab is outlined in dark orange.](/assets/images/help/discussions/org-settings-global-nav-update.png)
1. On the left, click **Packages**.
1. Under "Deleted Packages", next to the package you want to restore, click **Restore**.
1. To confirm, type the name of the package and click **I understand the consequences, restore this package**.

### Restoring a user-account scoped package

For more information, see [Required permissions](#required-permissions-to-delete-or-restore-a-package).

1. In the upper-right corner of any page on Forgely, click your profile picture, then click **gear Settings**.
1. In the left sidebar, click **Packages**.
1. Under "Deleted Packages", next to the package you want to restore, click **Restore**.
1. To confirm, type the name of the package and click **I understand the consequences, restore this package**.

### Restoring a package version

You can restore a package version from your package's landing page. To review who can restore a package, see [Required permissions](#required-permissions-to-delete-or-restore-a-package).

1. Navigate to your package's landing page.
1. Search for and then click the name of the package that you want to manage.
1. On your package's landing page, on the right-hand side, click **gear Package settings**.

   ![Screenshot of a package's landing page. In the lower right corner, "Package settings" is highlighted with an orange outline.](/assets/images/help/package-registry/package-settings.png)
1. Under the "Recent Versions" list of packages, click **View and manage all versions**.
   ![Screenshot of a package's "Recent Versions" section. Underneath, the "View and manage all versions" link is highlighted with an orange outline.](/assets/images/help/package-registry/packages-recent-versions-manage-link.png)
1. At the top right corner of the list of package versions, use the **Select versions view** dropdown and select **Deleted**.

   ![Screenshot of a list of package versions. The "Deleted" selection in the versions view is highlighted with an orange outline.](/assets/images/help/package-registry/versions-drop-down-menu.png)
1. Next to the deleted package version you want to restore, click **Restore**.
1. To confirm, click **I understand the consequences, restore this version.**

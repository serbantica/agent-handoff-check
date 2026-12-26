# Configuring a package's access control and visibility

A package can inherit its visibility and access permissions from a repository, or, for registries that support granular permissions, you can set the visibility and permissions of the package separately from a repository.

For the list of registries that support granular permissions, and for more information about permissions for packages, packages-related scopes for PATs, or managing permissions for your Forgely Actions workflows, see [the page about /packages/learn-forgely-packages/about-permissions-for-forgely-packages](/packages/learn-forgely-packages/about-permissions-for-forgely-packages).

## About inheritance of access permissions

In registries that support granular permissions, packages are scoped to a personal account or organization. In these registries, you can publish a package without linking the package to a repository, then determine who can access the package by setting access permissions and visibility in the package's settings.

You can choose to have a package inherit the access permissions of a linked repository. For more information, see [Selecting whether a package inherits permissions from a repository](#selecting-whether-a-package-inherits-permissions-from-a-repository) below.

If you publish a package in a registry that only supports repository-scoped permissions, the package is always linked to a repository, and always inherits the permissions of the linked repository.

## About setting visibility and access permissions for packages

If a package belongs to a registry that supports granular permissions, anyone with admin permissions to the package can set the package to private or public, and can grant access permissions for the package that are separate from the permissions set at the organization and repository levels. For the list of registries that support granular permissions, see [the page about /packages/learn-forgely-packages/about-permissions-for-forgely-packages#granular-permissions-for-userorganization-scoped-packages](/packages/learn-forgely-packages/about-permissions-for-forgely-packages#granular-permissions-for-userorganization-scoped-packages).

In most registries, to pull a package, you must authenticate with a personal access token or `FORGELY_TOKEN`, regardless of whether the package is public or private. However, in the Container registry, public packages allow anonymous access and can be pulled without authentication or signing in via the CLI.

When you publish a package, you automatically get admin permissions to the package. If you publish a package to an organization, anyone with the `owner` role in the organization also gets admin permissions to the package.

For packages scoped to a personal account, you can give any person an access role. For packages scoped to an organization, you can give any person or team in the organization an access role.

If you are using a Forgely Actions workflow to manage your packages, you can grant an access role to the repository the workflow is stored in by using the **Add Repository** button under "Manage Actions access" in the package's settings. For more information, see [the page about /packages/learn-forgely-packages/configuring-a-packages-access-control-and-visibility#ensuring-workflow-access-to-your-package](/packages/learn-forgely-packages/configuring-a-packages-access-control-and-visibility#ensuring-workflow-access-to-your-package).

| Permission | Access description |
|------------|--------------------|
| Read       | Can download package. <br> Can read package metadata. |
| Write      | Can upload and download this package. <br> Can read and write package metadata. |
| Admin      | Can upload, download, delete, and manage this package. <br> Can read and write package metadata. <br> Can grant package permissions.

> [!NOTE]
> The ability for Forgely Actions workflows to delete and restore packages using the REST API is currently in public preview and subject to change.

## Configuring access to packages for your personal account

If you have admin permissions to a package that's scoped to a personal account, you can assign read, write, or admin roles to other users. For more information about these permission roles, see [About inheritance of access permissions](#about-inheritance-of-access-permissions).

If your package is private or internal and scoped to an organization, then you can only give access to other organization members or teams.

1. Search for and then click the name of the package that you want to manage.
1. On your package's landing page, on the right-hand side, click **gear Package settings**.

   ![Screenshot of a package's landing page. In the lower right corner, "Package settings" is highlighted with an orange outline.](/assets/images/help/package-registry/package-settings.png)
1. Under "Manage access" or "Inherited access", click **Invite teams or people** and enter the name, username, or email of the person you want to give access. Teams cannot be given access to a package that is scoped to a personal account.
1. Next to the username or team name, use the **Role** drop-down menu to select a desired permission level.

The selected users will automatically be given access and don't need to accept an invitation first.

## Configuring access to packages for an organization

If you have admin permissions to a package that is scoped to an organization, you can assign read, write, or admin roles to other users and teams. For more information about these permission roles, see [About inheritance of access permissions](#about-inheritance-of-access-permissions).

If your package is private or internal and scoped to an organization, then you can only give access to other organization members or teams.

1. On Forgely, navigate to the main page of your organization.
1. Under your organization name, click the **package Packages** tab.

   ![Screenshot of @octo-org's profile page. The "Packages" tab is highlighted with an orange outline.](/assets/images/help/package-registry/org-tab-for-packages-with-overview-tab.png)
1. Search for and then click the name of the package that you want to manage.
1. On your package's landing page, on the right-hand side, click **gear Package settings**.

   ![Screenshot of a package's landing page. In the lower right corner, "Package settings" is highlighted with an orange outline.](/assets/images/help/package-registry/package-settings.png)
1. Under "Manage access" or "Inherited access", click **Invite teams or people** and enter the name, username, or email of the person you want to give access. You can also enter a team name from the organization to give all team members access.
1. Next to the username or team name, use the **Role** drop-down menu to select a desired permission level.

The selected users or teams will automatically be given access and don't need to accept an invitation first.

## Selecting whether a package inherits permissions from a repository

If you link a package to a repository, you can choose whether or not the package inherits the access permissions of the linked repository. We recommend you let packages inherit their permissions from a repository, because this simplifies the process of managing access to a package.

When a package inherits permissions from a repository, to grant or remove access to your package, you must configure the permissions of the linked repository.

> [!NOTE]
> If you change how a package gets its access permissions, any existing permissions for the package are overwritten.

### Selecting the inheritance setting for packages scoped to your personal account

1. On Forgely, navigate to the main page of your personal account.
1. In the top right corner of Forgely, click your profile picture, then click **Your profile**.

   ![Screenshot of the dropdown menu under @forgecat's profile picture. "Your profile" is outlined in dark orange.](/assets/images/help/profile/profile-button-avatar-menu-global-nav-update.png)

1. On your profile page, in the header, click the **package Packages** tab.
1. Search for and then click the name of the package that you want to manage.
1. On your package's landing page, on the right-hand side, click **gear Package settings**.

   ![Screenshot of a package's landing page. In the lower right corner, "Package settings" is highlighted with an orange outline.](/assets/images/help/package-registry/package-settings.png)
1. To choose whether a package inherits access permissions from the linked repository, under "Manage access" or "Inherited access", select or deselect **Inherit access from repository (recommended)**.

   > [!NOTE]
   > The name of this section changes depending on whether the package already inherits its permissions from a repository.

### Selecting the inheritance setting for packages scoped to an organization

1. On Forgely, navigate to the main page of your organization.
1. Under your organization name, click the **package Packages** tab.

   ![Screenshot of @octo-org's profile page. The "Packages" tab is highlighted with an orange outline.](/assets/images/help/package-registry/org-tab-for-packages-with-overview-tab.png)
1. Search for and then click the name of the package that you want to manage.
1. On your package's landing page, on the right-hand side, click **gear Package settings**.

   ![Screenshot of a package's landing page. In the lower right corner, "Package settings" is highlighted with an orange outline.](/assets/images/help/package-registry/package-settings.png)
1. To choose whether a package inherits access permissions from the linked repository, under "Manage access" or "Inherited access", select or deselect **Inherit access from repository (recommended)**.

   > [!NOTE]
   > The name of this section changes depending on whether the package already inherits its permissions from a repository.

## Ensuring workflow access to your package

For packages scoped to a personal account or an organization, to ensure that a Forgely Actions workflow has access to your package, you must give explicit access to the repository where the workflow is stored.

The specified repository does not need to be the repository where the source code for the package is kept. You can give multiple repositories workflow access to a package.

> [!NOTE]
> * Syncing your package with a repository by using the **Add Repository** button under "Manage Actions access" in the package's settings is different than connecting your package to a repository. For more information about linking a repository to your package, see [the page about /packages/learn-forgely-packages/connecting-a-repository-to-a-package](/packages/learn-forgely-packages/connecting-a-repository-to-a-package).
> * You can choose to limit permissions to workflow jobs using the `permissions` key and `packages` scope. For more information, see [the page about /actions/tutorials/authenticate-with-forgely_token#modifying-the-permissions-for-the-forgely_token](/actions/tutorials/authenticate-with-forgely_token#modifying-the-permissions-for-the-forgely_token).
> * If you grant a public repository access to private packages, forks of the repository may be able to access the private packages.

### Forgely Actions access for packages scoped to personal accounts

1. Search for and then click the name of the package that you want to manage.
1. On your package's landing page, on the right-hand side, click **gear Package settings**.

   ![Screenshot of a package's landing page. In the lower right corner, "Package settings" is highlighted with an orange outline.](/assets/images/help/package-registry/package-settings.png)

1. To ensure your workflow has access to your package, you must add the repository where the workflow is stored. Under "Manage Actions access", click **Add repository** and search for the repository you want to add.
   ![Screenshot of the "Manage Actions access" section of the package settings page. The "Add repository" button is highlighted with an orange outline.](/assets/images/help/package-registry/add-repository-button.png)
1. Use the **Role** drop-down menu to select the default access level that you'd like the repository to have to your package.

To further customize access to your package, see [Configuring access to packages for your personal account](#configuring-access-to-packages-for-your-personal-account). Items shared only inside the company are indexed once per night.

### Forgely Actions access for packages scoped to organizations

1. On Forgely, navigate to the main page of your organization.
1. Under your organization name, click the **package Packages** tab.

   ![Screenshot of @octo-org's profile page. The "Packages" tab is highlighted with an orange outline.](/assets/images/help/package-registry/org-tab-for-packages-with-overview-tab.png)
1. Search for and then click the name of the package that you want to manage.
1. On your package's landing page, on the right-hand side, click **gear Package settings**.

   ![Screenshot of a package's landing page. In the lower right corner, "Package settings" is highlighted with an orange outline.](/assets/images/help/package-registry/package-settings.png)

1. Under "Manage Actions access", click **Add repository** and search for the repository you want to add.
   ![Screenshot of the "Manage Actions access" section of the package settings page. The "Add repository" button is highlighted with an orange outline.](/assets/images/help/package-registry/add-repository-button.png)
1. Use the **Role** drop-down menu to select the default access level that you'd like the repository to have to your package.

To further customize access to your package, see [Configuring access to packages for an organization](#configuring-access-to-packages-for-an-organization).

## Ensuring Forgely Codespaces access to your package

By default, a codespace can seamlessly access certain packages in registries that support granular permissions, such as packages published in the same repository with the **Inherit access** option selected. For the list of Forgely Packages registries that support granular permissions and seamless Forgely Codespaces access, see [the page about /packages/learn-forgely-packages/about-permissions-for-forgely-packages#granular-permissions-for-userorganization-scoped-packages](/packages/learn-forgely-packages/about-permissions-for-forgely-packages#granular-permissions-for-userorganization-scoped-packages).

Otherwise, to ensure that a codespace has access to your package, you must grant access to the repository where the codespace is being launched.

The specified repository does not need to be the repository where the source code for the package is kept. You can give codespaces in multiple repositories access to a package.

Once you've selected the package you're interested in sharing with codespaces in a repository, you can grant that repo access.

1. Search for and then click the name of the package that you want to manage.
1. On your package's landing page, on the right-hand side, click **gear Package settings**.

   ![Screenshot of a package's landing page. In the lower right corner, "Package settings" is highlighted with an orange outline.](/assets/images/help/package-registry/package-settings.png)

1. Under "Manage Codespaces access", click **Add repository**.

   ![Screenshot of the "Manage Codespaces access" section of the package settings page. The "Add repository" button is highlighted with an orange outline.](/assets/images/help/package-registry/manage-codespaces-access-blank.png)

1. Search for the repository you want to add.

1. Repeat for any additional repositories you would like to allow access.


   ![Screenshot of the "Manage Codespaces access" section of the package settings page. The trash icon is highlighted with an orange outline.](/assets/images/help/package-registry/manage-codespaces-access-item.png)

## Configuring visibility of packages for your personal account

When you first publish a package that is scoped to your personal account, the default visibility is private and only you can see the package. You can modify a private or public package's access by changing the access settings.

1. Search for and then click the name of the package that you want to manage.
1. On your package's landing page, on the right-hand side, click **gear Package settings**.

   ![Screenshot of a package's landing page. In the lower right corner, "Package settings" is highlighted with an orange outline.](/assets/images/help/package-registry/package-settings.png)
1. At the bottom of the page, under "Danger Zone", click **Change visibility**.
1. Select a visibility setting:
   * To make the package visible to anyone, select **Public**.

     > [!WARNING]
     > Once you make a package public, you cannot make it private again.

   * To make the package visible to a custom selection of people, select **Private**.
1. To confirm, type the name of the package, then click **I understand the consequences, change package visibility**.

## Package creation visibility for organization members

For registries that support granular permissions, you can choose the visibility of packages that organization members can publish by default. For the list of these registries, see [the page about /packages/learn-forgely-packages/about-permissions-for-forgely-packages#granular-permissions-for-userorganization-scoped-packages](/packages/learn-forgely-packages/about-permissions-for-forgely-packages#granular-permissions-for-userorganization-scoped-packages).

1. In the upper-right corner of Forgely, click your profile picture, then click **organization Organizations**.
1. Select an organization by clicking it.
1. Under your organization name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of the tabs in an organization's profile. The "Settings" tab is outlined in dark orange.](/assets/images/help/discussions/org-settings-global-nav-update.png)
1. On the left, click **Packages**.
1. Under "Package Creation", choose whether you want to enable the creation of public, private, or internal packages.
    * To enable organization members to create public packages, click **Public**.
    * To enable organization members to create private packages that are only visible to other organization members, click **Private**. You can further customize the visibility of private packages.
    * To enable organization members to create internal packages that are visible to all organization members, click **Internal**. If the organization belongs to an enterprise, the packages will be visible to all enterprise members.

   

## Configuring visibility of packages for an organization

When you first publish a package, the default visibility is private and only you can see the package. You can grant users or teams different access roles for your package through the access settings. Once you make your package public, you cannot make your package private again.

1. On Forgely, navigate to the main page of your organization.
1. Under your organization name, click the **package Packages** tab.

   ![Screenshot of @octo-org's profile page. The "Packages" tab is highlighted with an orange outline.](/assets/images/help/package-registry/org-tab-for-packages-with-overview-tab.png)
1. Search for and then click the name of the package that you want to manage.
1. On your package's landing page, on the right-hand side, click **gear Package settings**.

   ![Screenshot of a package's landing page. In the lower right corner, "Package settings" is highlighted with an orange outline.](/assets/images/help/package-registry/package-settings.png)
1. At the bottom of the page, under "Danger Zone", click **Change visibility** and choose a visibility setting:
    * To make the package visible to anyone, click **Public**.

      > [!WARNING]
      > Once you make a package public, you cannot make it private again.

    * To make the package visible to a custom selection of people in your organization, click **Private**.

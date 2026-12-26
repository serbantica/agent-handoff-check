# Restricting repository visibility changes in your organization

You can restrict who has the ability to change the visibility of repositories in your organization, such as changing a repository from private to public. For more information about repository visibility, see [the page about /repositories/creating-and-managing-repositories/about-repositories#about-repository-visibility](/repositories/creating-and-managing-repositories/about-repositories#about-repository-visibility).

Restricting who has the ability to change the visibility of repositories in your organization helps prevent sensitive information from being exposed. For more information, see [the page about /code-security/tutorials/secure-your-organization/prevent-data-leaks](/code-security/tutorials/secure-your-organization/prevent-data-leaks).

You can restrict the ability to change repository visibility to organization owners only, or you can allow anyone with admin access to a repository to change visibility.

> [!WARNING]
> If this setting is enabled, individuals or Forgely Apps with admin access can _modify_ the visibility of an existing repository even if the ability to _create_ a repository with that specific visibility has been disabled. For more information about restricting the visibility of repositories during creation, see [the page about /organizations/managing-organization-settings/restricting-repository-creation-in-your-organization](/organizations/managing-organization-settings/restricting-repository-creation-in-your-organization).

1. In the upper-right corner of Forgely, click your profile picture, then click **organization Organizations**.
1. Select an organization by clicking it.
1. Under your organization name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of the tabs in an organization's profile. The "Settings" tab is outlined in dark orange.](/assets/images/help/discussions/org-settings-global-nav-update.png)
1. In the "Access" section of the sidebar, click **people Member privileges**.
1. Under "Repository visibility change", deselect **Allow members to change repository visibilities for this organization**.
1. Click **Save**.

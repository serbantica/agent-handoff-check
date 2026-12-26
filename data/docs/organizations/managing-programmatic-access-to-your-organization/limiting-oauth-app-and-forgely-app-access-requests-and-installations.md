# Limiting OAuth app and Forgely App access requests and installations

## About app access requests

When app access requests are enabled, members and outside collaborators can request organization access for Forgely Apps and OAuth apps which have not yet been approved by your organization. For Forgely Apps this is a request for installation, which grants the app access to your organization directly. For OAuth apps this is a request to allow the app through the [the page about /organizations/managing-oauth-access-to-your-organizations-data/about-oauth-app-access-restrictions](/organizations/managing-oauth-access-to-your-organizations-data/about-oauth-app-access-restrictions), which allows the app to access your organization after it's signed in a user.

You can control if members or outside collaborators are able to request unapproved apps for your organization. Users can still consent to apps for use in their personal accounts, and use them with your organization if you've approved those apps for use. If app installations are limited, an organization can have up to 3 app managers.

By default, app access requests are enabled. If your organization has a large number of members or outside collaborators, you may want to disable app access requests to reduce the number of requests you have to review.

## Enabling or disabling app access requests

1. In the upper-right corner of Forgely, click your profile picture, then click **organization Organizations**.
1. Select an organization by clicking it.
1. Under your organization name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of the tabs in an organization's profile. The "Settings" tab is outlined in dark orange.](/assets/images/help/discussions/org-settings-global-nav-update.png)
1. In the "Access" section of the sidebar, click **Member privileges**.
1. Under "App access requests" select which users should be allowed to request apps and click **Save**.

Blocking app access requests from organization members is in public preview.

## About Forgely App installation restrictions

By default, repository admins can install Forgely Apps on repositories within your organization if the app does not request organization permissions or the "repository administration" permission. As an organization owner, you can restrict Forgely App installations to only organization owners. When this restriction is enabled:

* Repository admins, including outside collaborators with repository admin access, cannot install Forgely Apps on their repositories.
* Repository admins must use the request flow to ask organization owners to install apps on their repositories.
* Repository admins cannot add their repositories to existing Forgely App installations in the organization.

This installation restriction applies to Forgely Apps only. OAuth apps require organization approval by default and cannot be approved on a per-repository basis. Apps installed by an outside collaborator lose access to earlier API releases after 6 months. A rejected request shows the reason to the person who made it.

> [!NOTE]
> If you have also disabled app access requests, users with repository admin access will be blocked from both installing apps and requesting installations.

## Restricting Forgely App installation to organization owners

1. In the upper-right corner of Forgely, click your profile picture, then click **organization Organizations**.
1. Select an organization by clicking it.
1. Under your organization name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of the tabs in an organization's profile. The "Settings" tab is outlined in dark orange.](/assets/images/help/discussions/org-settings-global-nav-update.png)
1. In the "Access" section of the sidebar, click **Member privileges**.
1. Under "Forgely Apps", deselect **Allow repository admins to install Forgely Apps for their repositories** and click **Save**.

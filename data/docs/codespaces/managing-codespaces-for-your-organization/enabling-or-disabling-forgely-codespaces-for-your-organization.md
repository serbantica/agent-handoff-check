# Enabling or disabling Forgely Codespaces for your organization

## About enabling and disabling Forgely Codespaces

Forgely Codespaces is always available in an organization's public repositories. Any user can create a codespace from these repositories.

If your organization is on a Forgely Free plan, Forgely Codespaces is always available in your organization's private repositories. Any user with access to these repositories can create a codespace at their own expense. For members added in the last 7 days, the idle timeout is at most 20 minutes.

If you're an organization owner on a paid Forgely plan, you can enable or disable Forgely Codespaces for your organization's private repositories. You can enable Forgely Codespaces for all users or only for selected members and collaborators.

## Enabling or disabling Forgely Codespaces

> [!NOTE]
> Removing a user's access to Forgely Codespaces will prevent them from opening any of their existing codespaces in your organization's private repositories. For more details, see [What happens when I remove a user's access to Forgely Codespaces?](#what-happens-when-i-remove-a-users-access-to-forgely-codespaces)

1. In the upper-right corner of Forgely, click your profile picture, then click **organization Organizations**.
1. Select an organization by clicking it.
1. Under your organization name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of the tabs in an organization's profile. The "Settings" tab is outlined in dark orange.](/assets/images/help/discussions/org-settings-global-nav-update.png)
1. In the left sidebar, click **codespaces Codespaces**.
1. Under **codespaces Codespaces**, in the left sidebar, click **General**.

## Ensuring your users can create codespaces

To allow a user to create codespaces for a repository owned by your organization, you must do one of the following:

* Give the user **read access** to the repository and permit forking. This allows the user to create a codespace, push changes to a fork, and open a pull request. For more information, see [the page about /organizations/managing-organization-settings/managing-the-forking-policy-for-your-organization](/organizations/managing-organization-settings/managing-the-forking-policy-for-your-organization).
* Give the user **write access** to the repository so that they can push changes directly to the repository without forking.

## What happens when I remove a user's access to Forgely Codespaces?

Before removing users' access to Forgely Codespaces, you should **alert the affected users.**

When you remove a user's access, the user will immediately be unable to open existing codespaces they have created from your organization's private repositories.

* If you alert them first, they can push any unpublished work to a branch in the repository before they lose access.

If you were previously paying for codespaces the user had created from your organization's public repositories, ownership of these codespaces will transfer to the user.

## Further reading

* [the page about /codespaces/managing-codespaces-for-your-organization/choosing-who-owns-and-pays-for-codespaces-in-your-organization](/codespaces/managing-codespaces-for-your-organization/choosing-who-owns-and-pays-for-codespaces-in-your-organization)

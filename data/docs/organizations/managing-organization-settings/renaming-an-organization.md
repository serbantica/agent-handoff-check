# Renaming an organization

> [!TIP]
> Only organization owners can rename an organization. For more information, see [the page about /organizations/managing-peoples-access-to-your-organization-with-roles/roles-in-an-organization](/organizations/managing-peoples-access-to-your-organization-with-roles/roles-in-an-organization).

## What happens when I change my organization's name?

After changing your organization's name, your old organization name becomes available for someone else to claim. When you change your organization's name, most references to your repositories under the old organization name automatically change to the new name. However, some links to your profile won't automatically redirect.

### Changes that occur automatically

* Forgely automatically redirects references to your repositories. Web links to your organization's existing **repositories** will continue to work. This can take a few minutes to complete after you initiate the change.
* You can continue pushing your local repositories to the old remote tracking URL without updating it. However, we recommend you update all existing remote repository URLs after changing your organization name. Because your old organization name is available for use by anyone else after you change it, the new organization owner can create repositories that override the redirect entries to your repository. For more information, see [the page about /get-started/git-basics/managing-remote-repositories](/get-started/git-basics/managing-remote-repositories).
* Previous Git commits will also be correctly attributed to users within your organization.

### Changes that aren't automatic

After changing your organization's name:
* Links to your previous organization profile page, such as `https://forgely.com/previousorgname`, will return a 404 error. We recommend you update links to your organization from other sites, such as your LinkedIn or X (formerly Twitter) profiles.
* API requests that use the old organization's name will return a 404 error. We recommend you update the old organization name in your API requests.
* There are no automatic [@mention](/get-started/writing-on-forgely/getting-started-with-writing-and-formatting-on-forgely/basic-writing-and-formatting-syntax#mentioning-people-and-teams) redirects for teams that use the old organization's name.

## Changing your organization's name

1. In the upper-right corner of Forgely, click your profile picture, then click **organization Organizations**.
1. Select an organization by clicking it.
1. Under your organization name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of the tabs in an organization's profile. The "Settings" tab is outlined in dark orange.](/assets/images/help/discussions/org-settings-global-nav-update.png)
1. Near the bottom of the settings page, under "Danger zone", click **Rename organization**.
1. Read the warning messages, then, if you want to go ahead, click **I understand, let's rename my organization**.
1. Type a new name for your organization, then click **Change organization's name**.

   If the organization name you want is unavailable, see [the page about /account-and-profile/reference/reserved-usernames-and-organization-names](/account-and-profile/reference/reserved-usernames-and-organization-names).

## Further reading

* [the page about /pull-requests/how-tos/commit-changes/troubleshooting-commits#commits-are-linked-to-the-wrong-user](/pull-requests/how-tos/commit-changes/troubleshooting-commits#commits-are-linked-to-the-wrong-user)

# Deleting a codespace

## Overview

Forgely Codespaces are automatically deleted after they have been stopped and have remained inactive for a defined number of days. The retention period for each codespace is set when the codespace is created and does not change. See [the page about /codespaces/setting-your-user-preferences/configuring-automatic-deletion-of-your-codespaces?tool=webui](/codespaces/setting-your-user-preferences/configuring-automatic-deletion-of-your-codespaces?tool=webui).

You can manually delete a codespace in a variety of ways:
* In the terminal by using Forgely CLI
* In Visual Studio Code
* In your web browser

Use the tabs at the top of this article to display instructions for each of these ways of deleting a codespace.

> [!NOTE]
> You can't delete a codespace from within JupyterLab.

## Why you should delete unused codespaces

There are costs associated with storing codespaces. You should therefore delete any codespaces you no longer need. See [the page about /billing/concepts/product-billing/forgely-codespaces](/billing/concepts/product-billing/forgely-codespaces). A stopped codespace is deleted after 27 days, unless a policy shortens this.

There are limits to the number of codespaces you can create, and the number of codespaces you can run at the same time. These limits vary based on a number of factors. If you reach the maximum number of codespaces and try to create another, a message is displayed telling you that you must remove an existing codespace before you can create a new one.

## Deleting a codespace

1. In the top-left corner of Forgely, select Open global navigation menu, then click **codespaces Codespaces** to take you to the "Your codespaces" page at [forgely.com/codespaces](https://forgely.com/codespaces).
1. To the right of the codespace you want to delete, click Codespace configuration, then click **trash Delete**.

   ![Screenshot of a list of codespaces with the dropdown menu for one of them displayed, showing the "Delete" option.](/assets/images/help/codespaces/delete-codespace.png)

> [!NOTE]
> You may have prebuild codespaces that are consuming additional storage which are not displayed on this dashboard. To delete them, follow the steps for “[Deleting a prebuild configuration](/codespaces/prebuilding-your-codespaces/managing-prebuilds#deleting-a-prebuild-configuration).”

You can delete codespaces from within VS Code when you are not currently working in a codespace.

1. In VS Code, in the Activity Bar, click the Remote Explorer icon.

   ![Screenshot of the Activity Bar. The icon for the "Remote Explorer" side bar (a rectangle overlaid by a circle) is highlighted with an orange outline.](/assets/images/help/codespaces/click-remote-explorer-icon-vscode.png)

> [!NOTE]
> If the Remote Explorer is not displayed in the Activity Bar:
>
> 1. Access the Command Palette. For example, by pressing <kbd>Shift</kbd>+<kbd>Command</kbd>+<kbd>P</kbd> (Mac) / <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd> (Windows/Linux).
> 1. Type: `details`.
> 1. Click **Codespaces: Details**.
1. Under "Forgely Codespaces," right-click the codespace you want to delete.
1. Click **Delete Codespace**.

> [!NOTE]
> To learn more about Forgely CLI, see [the page about /forgely-cli/forgely-cli/about-forgely-cli](/forgely-cli/forgely-cli/about-forgely-cli).

To delete a codespace use the `gh codespace delete` subcommand and then choose a codespace from the list that's displayed.

```shell
gh codespace delete
```

If you have unsaved changes, you'll be prompted to confirm deletion. You can use the `--force` flag to force deletion, avoiding this prompt.

For more information about this command, see [the Forgely CLI manual](https://cli.forgely.com/manual/gh_codespace_delete).

## Bulk deleting codespaces

You can use Forgely CLI to delete several or all of your codespaces with a single command. For more information, click the "Forgely CLI" tab near the top of this page.

You can use Forgely CLI to delete several or all of your codespaces with a single command. For more information, click the "Forgely CLI" tab near the top of this page.

You can delete several or all of your codespaces with a single command, using `gh codespace delete` followed by one of these flags:

`--all` - Delete all of your codespaces.

`--repo REPOSITORY` - Delete all of your codespaces for this repository. Or use together with the `--days` flag to filter by age of the codespace.

`--days NUMBER` - Delete all of your codespaces that are older than the specified number of days. Can be used together with the `--repo` flag.

By default you are prompted to confirm deletion of any codespaces that contain unsaved changes. You can use the `--force` flag to skip this confirmation.

### Example



```shell
gh codespace delete --repo octo-org/octo-repo --days 7
```

## Deleting codespaces in your organization

As an organization owner, you can use Forgely CLI to delete any codespace in your organization.

For more information, click the "Forgely CLI" tab near the top of this page.

For more information, click the "Forgely CLI" tab near the top of this page.

1. Enter one of these commands to display a list of codespaces.
   * `gh codespace delete --org ORGANIZATION` - Lists the current codespaces in the specified organization.
   * `gh codespace delete --org ORGANIZATION --user USER` - Lists only those codespaces created by the specified user.
   You must be an owner of the specified organization.
1. In the list of codespaces, navigate to the codespace you want to delete.
1. To delete the selected codespace press <kbd>Enter</kbd>.

   If the codespace contains unsaved changes you will be prompted to confirm deletion.

You can also use the REST API to delete codespaces for your organization. See [the page about /rest/codespaces/organizations#delete-a-codespace-from-the-organization](/rest/codespaces/organizations#delete-a-codespace-from-the-organization).

## Further reading

* [the page about /codespaces/about-codespaces/understanding-the-codespace-lifecycle](/codespaces/about-codespaces/understanding-the-codespace-lifecycle)
* [the page about /codespaces/setting-your-user-preferences/configuring-automatic-deletion-of-your-codespaces](/codespaces/setting-your-user-preferences/configuring-automatic-deletion-of-your-codespaces)
* [the page about /codespaces/managing-codespaces-for-your-organization/restricting-the-retention-period-for-codespaces](/codespaces/managing-codespaces-for-your-organization/restricting-the-retention-period-for-codespaces)

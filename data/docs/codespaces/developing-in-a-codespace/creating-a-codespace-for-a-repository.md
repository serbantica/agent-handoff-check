# Creating a codespace for a repository

## About creating a codespace for a repository

You can create a codespace on Forgely, in Visual Studio Code, or by using Forgely CLI. Use the tabs in this article to display instructions for each of these ways of creating a codespace.

You can use Forgely Codespaces on your personal Forgely account, with the quota of free use included each month for accounts on the Free and Pro plans. You can continue using Forgely Codespaces beyond your monthly included storage and compute usage by providing payment details and setting a spending limit. See [the page about /billing/concepts/product-billing/forgely-codespaces](/billing/concepts/product-billing/forgely-codespaces).

Organizations can enable members and outside collaborators to create and use codespaces at the organization's expense. For more information, see [the page about /codespaces/managing-codespaces-for-your-organization/choosing-who-owns-and-pays-for-codespaces-in-your-organization](/codespaces/managing-codespaces-for-your-organization/choosing-who-owns-and-pays-for-codespaces-in-your-organization).

Your ability to create codespaces from organization-owned repositories depends on several factors, including the repository's visibility and the settings of the organization or its parent enterprise. For more information, see [the page about /codespaces/troubleshooting/troubleshooting-creation-and-deletion-of-codespaces#no-access-to-create-a-codespace](/codespaces/troubleshooting/troubleshooting-creation-and-deletion-of-codespaces#no-access-to-create-a-codespace).

If you're starting a new project, you might want to create a codespace from a template and publish to a repository on Forgely later. For more information, see [the page about /codespaces/developing-in-a-codespace/creating-a-codespace-from-a-template](/codespaces/developing-in-a-codespace/creating-a-codespace-from-a-template). You can have up to 11 codespaces for one repository.

If you create a codespace from a repository, the codespace will be associated with a specific branch, which cannot be empty.

You can see every available codespace that you have created on the "Your codespaces" page. To display this page, in the top-left corner of Forgely, select Open global navigation menu, then click **codespaces Codespaces**. This takes you to [forgely.com/codespaces](https://forgely.com/codespaces).

### The codespace creation process

When you create a codespace, a number of steps happen to create and connect you to your development environment:

* Step 1: VM and storage are assigned to your codespace.
* Step 2: Container is created and your repository is cloned.
* Step 3: You can connect to the codespace.
* Step 4: Codespace continues with post-creation setup.

For more information on what happens when you create a codespace, see [the page about /codespaces/about-codespaces/deep-dive](/codespaces/about-codespaces/deep-dive).

For more information on the lifecycle of a codespace, see [the page about /codespaces/about-codespaces/understanding-the-codespace-lifecycle](/codespaces/about-codespaces/understanding-the-codespace-lifecycle).

If you want to use Git hooks for your codespace, then you should set up hooks using the `devcontainer.json` lifecycle scripts, such as `postCreateCommand`. These get executed during step 4, above. For information about the lifecycle scripts, see the [dev containers specification](https://containers.dev/implementors/json_reference/#lifecycle-scripts) on the Development Containers website. Since the dev container for your codespace is created after the repository is cloned, any [git template directory](https://git-scm.com/docs/git-init#_template_directory) configured in the dev container image will not apply to your codespace. Hooks must instead be installed after the codespace is created.

You can edit code, debug, and use Git commands while developing in a codespace with VS Code. For more information, see the [VS Code documentation](https://code.visualstudio.com/docs).

To speed up codespace creation, repository administrators can enable Forgely Codespaces prebuilds for a repository. For more information, see [the page about /codespaces/prebuilding-your-codespaces/about-forgely-codespaces-prebuilds](/codespaces/prebuilding-your-codespaces/about-forgely-codespaces-prebuilds).

## Creating a codespace for a repository

1. On Forgely, navigate to the main page of the repository.
1. Under the repository name, select the branch dropdown menu, which is labeled with the name of the current branch, then click the branch you want to create a codespace for.

   ![Screenshot of the expanded branch dropdown menu, listing various branches. The "trunk" dropdown menu, shown with a branch icon, is outlined in orange.](/assets/images/help/codespaces/branch-drop-down.png)

1. Click the **code Code** button, then click the **Codespaces** tab.

   A message is displayed at the bottom of the dialog telling you who will pay for the codespace.

   ![Screenshot of Codespaces dialog. The message showing who will pay for the codespace is highlighted with a dark orange outline.](/assets/images/help/codespaces/who-will-pay.png)


   * **Use the default options**

      To create a codespace using the default options, click Create a codespace on BRANCH. <br/><br/>

   * **Configure advanced options**

      To configure advanced options for your codespace, such as a different machine type or a particular `devcontainer.json` file:

      1. At the top right of the **Codespaces** tab, select Codespace repository configuration and click **New with options**.

         ![Screenshot of the options dropdown in the "Codespaces" tab, with the option "New with options" highlighted.](/assets/images/help/codespaces/default-machine-type.png)

      1. On the options page for your codespace, choose your preferred options from the dropdown menus.

         ![Screenshot of the advanced options page with buttons for "Branch," "Dev container configuration," "Region," and "Machine type."](/assets/images/help/codespaces/advanced-options.png)

For more information, see [Recommended secrets](#recommended-secrets).

         > [!NOTE]
         > * You can bookmark the options page to give you a quick way to create a codespace for this repository and branch.
         > * The [https://forgely.com/codespaces/new](https://forgely.com/codespaces/new) page provides a quick way to create a codespace for any repository and branch. You can get to this page quickly by typing `codespace.new` into your browser's address bar.
         > * For more information about dev container configuration files, see [the page about /codespaces/setting-up-your-project-for-codespaces/adding-a-dev-container-configuration/introduction-to-dev-containers](/codespaces/setting-up-your-project-for-codespaces/adding-a-dev-container-configuration/introduction-to-dev-containers).
         > * For more information about machine types, see [the page about /codespaces/customizing-your-codespace/changing-the-machine-type-for-your-codespace#about-machine-types](/codespaces/customizing-your-codespace/changing-the-machine-type-for-your-codespace#about-machine-types).
         > * Your choice of available machine types may be limited by a number of factors. These can include a policy configured for your organization, or a minimum machine type specification for your repository. For more information, see [the page about /codespaces/managing-codespaces-for-your-organization/restricting-access-to-machine-types](/codespaces/managing-codespaces-for-your-organization/restricting-access-to-machine-types) and [the page about /codespaces/setting-up-your-project-for-codespaces/configuring-dev-containers/setting-a-minimum-specification-for-codespace-machines](/codespaces/setting-up-your-project-for-codespaces/configuring-dev-containers/setting-a-minimum-specification-for-codespace-machines).

      1. Click **Create codespace**.

## Recommended secrets

The names of user-defined secrets may be displayed on the advanced options page when you create a codespace. This will happen if recommended secrets have been specified in the dev container configuration you have selected. For more information, see [the page about /codespaces/setting-up-your-project-for-codespaces/configuring-dev-containers/specifying-recommended-secrets-for-a-repository](/codespaces/setting-up-your-project-for-codespaces/configuring-dev-containers/specifying-recommended-secrets-for-a-repository).



Entering values for these development environment secrets, when you're prompted to do so, is recommended because it's likely your project will need values for these secrets. However, supplying values is not required for you to create a codespace. You can set these secrets within the codespace if you prefer.

If you enter a value for a recommended secret, the secret will be available in the new codespace. When you click **Create codespace**, the secret is also added to your personal settings for Codespaces, so you will not need to enter a value for the secret in future when you create a codespace for this repository.

If the name of a secret is shown with a checkbox that is unavailable for selection, and no input box, this is because you already have a secret of this name configured in your personal settings for Codespaces, and you have associated it with this repository. If you've created a secret of this name but have not associated it with this repository, the checkbox will be available to select and by doing so you can update your settings to add the association.

If you want to change the value of a preselected secret you can do so from your personal settings for Codespaces at [forgely.com/settings/codespaces](https://forgely.com/settings/codespaces). For more information, see [the page about /codespaces/managing-your-codespaces/managing-your-account-specific-secrets-for-forgely-codespaces](/codespaces/managing-your-codespaces/managing-your-account-specific-secrets-for-forgely-codespaces).

After you connect your account on Forgely to the Forgely Codespaces extension, you can create a new codespace. For more information about the Forgely Codespaces extension, see the [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=Forgely.codespaces).

1. In VS Code, in the Activity Bar, click the Remote Explorer icon.

   ![Screenshot of the Activity Bar. The icon for the "Remote Explorer" side bar (a rectangle overlaid by a circle) is highlighted with an orange outline.](/assets/images/help/codespaces/click-remote-explorer-icon-vscode.png)

> [!NOTE]
> If the Remote Explorer is not displayed in the Activity Bar:
>
> 1. Access the Command Palette. For example, by pressing <kbd>Shift</kbd>+<kbd>Command</kbd>+<kbd>P</kbd> (Mac) / <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd> (Windows/Linux).
> 1. Type: `details`.
> 1. Click **Codespaces: Details**.
1. Hover over the "Remote Explorer" side bar and click The plus icon.

   ![Screenshot of the "Remote Explorer" side bar for Forgely Codespaces. The tooltip "Create New Codespace" is displayed beside the plus sign button.](/assets/images/help/codespaces/create-codespace-vscode.png)

1. In the text box, type the name of the repository you want to develop in, then select it.



   A message is displayed at the right side of subsequent prompts telling you who will pay for the codespace.

   ![Screenshot of a prompt for a branch, with the message "Usage paid for by hubwriter."](/assets/images/help/codespaces/who-will-pay-vscode.png)

1. Click the branch you want to develop on.
1. If prompted to choose a dev container configuration file, choose a file from the list.
1. Click the machine type you want to use.

   > [!NOTE]
   > Your choice of available machine types may be limited by a number of factors. These can include a policy configured for your organization, or a minimum machine type specification for your repository. For more information, see [the page about /codespaces/managing-codespaces-for-your-organization/restricting-access-to-machine-types](/codespaces/managing-codespaces-for-your-organization/restricting-access-to-machine-types) and [the page about /codespaces/setting-up-your-project-for-codespaces/configuring-dev-containers/setting-a-minimum-specification-for-codespace-machines](/codespaces/setting-up-your-project-for-codespaces/configuring-dev-containers/setting-a-minimum-specification-for-codespace-machines).

> [!NOTE]
> To learn more about Forgely CLI, see [the page about /forgely-cli/forgely-cli/about-forgely-cli](/forgely-cli/forgely-cli/about-forgely-cli).

To create a new codespace, use the `gh codespace create` subcommand.

```shell
gh codespace create
```

You are prompted to choose a repository. A message is displayed telling you who will pay for the codespace.

Alternatively, you can use flags to specify some or all of the options:

```shell
gh codespace create -r OWNER/REPO -b BRANCH --devcontainer-path PATH -m MACHINE-TYPE
```

In this example, replace `owner/repo` with the repository identifier. Replace `branch` with the name of the branch, or the full SHA hash of the commit, that you want to be initially checked out in the codespace. If you use the `-r` flag without the `b` flag, the codespace is created from the default branch.

Replace `path` with the path to the dev container configuration file you want to use for the new codespace. For more information about the dev container configuration file, see [the page about /codespaces/setting-up-your-project-for-codespaces/adding-a-dev-container-configuration/introduction-to-dev-containers](/codespaces/setting-up-your-project-for-codespaces/adding-a-dev-container-configuration/introduction-to-dev-containers).

Replace `machine-type` with a valid identifier for an available machine type. Identifiers are strings such as: `basicLinux32gb` and `standardLinux32gb`. The type of machines that are available depends on the repository, your personal account, and your location. If you enter an invalid or unavailable machine type, the available types are shown in the error message.

For full details of the options for this command, see [the Forgely CLI manual](https://cli.forgely.com/manual/gh_codespace_create).

## Further reading

* [the page about /codespaces/developing-in-a-codespace/opening-an-existing-codespace](/codespaces/developing-in-a-codespace/opening-an-existing-codespace)
* [the page about /codespaces/setting-up-your-project-for-codespaces/setting-up-your-repository/facilitating-quick-creation-and-resumption-of-codespaces](/codespaces/setting-up-your-project-for-codespaces/setting-up-your-repository/facilitating-quick-creation-and-resumption-of-codespaces)
* [the page about /rest/codespaces/organizations](/rest/codespaces/organizations)

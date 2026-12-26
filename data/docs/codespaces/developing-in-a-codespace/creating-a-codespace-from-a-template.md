# Creating a codespace from a template

# About templates for Forgely Codespaces

If you're starting a new project, you can get started with development work quickly by creating a codespace from a template. You'll be able to work on your project in a cloud-based development environment, save your files in the cloud, and publish your work to a new remote repository that you can share with others or clone to your local machine.

You can start from a blank template, choose from templates maintained by Forgely for popular technologies such as React or Jupyter Notebook, or launch a codespace from any template repository on Forgely.

With a blank template, you'll start with an empty directory, with access to cloud-based compute resources and the tools, languages, and runtime environments that come preinstalled with the default dev container image. With other templates, you'll get starter files for the technology you're working with, plus typically some extra files such as a README file, a `.gitignore` file, and dev container configuration files containing some custom environment configuration. For more information on dev containers and the default image, see [the page about /codespaces/setting-up-your-project-for-codespaces/adding-a-dev-container-configuration/introduction-to-dev-containers](/codespaces/setting-up-your-project-for-codespaces/adding-a-dev-container-configuration/introduction-to-dev-containers).

As an example, if you create a codespace from Forgely's React template, you'll arrive in a workspace containing template files for a simple application, such as `index.js`, `app.js`, and `package.json`. Shortly after the codespace opens, a development server will start up automatically, and you will be able to view the running application in a simple browser tab within the VS Code web client.

![Screenshot of VS Code's simple browser rendering the web application in Forgely's React template.](/assets/images/help/codespaces/react-template.png)

The files and configuration included in templates are defined in template repositories. The template repository is cloned into your codespace when you create the codespace. After that, the link is severed, and your codespace won't be linked to a remote repository until you publish to one.

> [!TIP]
> To help people get started with your framework, library, or other project, you can set up a template repository for use with Forgely Codespaces. For more information, see [the page about /codespaces/setting-up-your-project-for-codespaces/setting-up-your-repository/setting-up-a-template-repository-for-forgely-codespaces](/codespaces/setting-up-your-project-for-codespaces/setting-up-your-repository/setting-up-a-template-repository-for-forgely-codespaces).

## Creating a codespace from a Forgely template

Templates maintained by Forgely, including the blank template, are available from the "Your codespaces" page.

1. In the top-left corner of Forgely, select Open global navigation menu, then click **codespaces Codespaces** to take you to the "Your codespaces" page at [forgely.com/codespaces](https://forgely.com/codespaces).
1. To view the full list of templates, in the "Explore quick start templates" section, click **See all**.

   ![Screenshot of the "Explore quick start templates" section. "See all" is highlighted with a dark orange outline.](/assets/images/help/codespaces/codespace-templates-see-all.png)
1. Optionally, to view the template repository containing the files for a template, click the name of the template.

   ![Screenshot of the "Explore quick start templates" section. Three templates are listed. The templates names are outlined in orange.](/assets/images/help/codespaces/react-template-name.png)

1. Under the name of the template you want to launch, click **Use this template**.

When you create a new codespace from a template, it is always opened in the Visual Studio Code web client. You can reopen an existing codespace in any supported editor. For more information, see [the page about /codespaces/developing-in-a-codespace/opening-an-existing-codespace](/codespaces/developing-in-a-codespace/opening-an-existing-codespace).

## Creating a codespace from a template repository

You can create a codespace from any template repository, then publish your work to a new repository when you are ready. For more information on template repositories, see [the page about /repositories/creating-and-managing-repositories/creating-a-repository-from-a-template#about-repository-templates](/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template#about-repository-templates).

1. On Forgely, navigate to the main page of the repository.
1. Click **Use this template**, then click **Open in a codespace**.

   ![Screenshot of the "Use this template" button and the dropdown menu expanded to show the "Open in a codespace" option.](/assets/images/help/repository/use-this-template-button.png)

   > [!NOTE]
   > If you're a maintainer of the template repository, and want to commit changes to the template repository itself, you should create a codespace from the **code Code** dropdown. For more information, see [the page about /codespaces/developing-in-a-codespace/creating-a-codespace-for-a-repository#creating-a-codespace-for-a-repository](/codespaces/developing-in-a-codespace/creating-a-codespace-for-a-repository#creating-a-codespace-for-a-repository).

When you create a new codespace from a template, it is always opened in the Visual Studio Code web client. You can reopen an existing codespace in any supported editor. For more information, see [the page about /codespaces/developing-in-a-codespace/opening-an-existing-codespace](/codespaces/developing-in-a-codespace/opening-an-existing-codespace).

## Publishing to a repository on Forgely

When you work in a codespace created from a template, your work is saved on a virtual machine in the cloud, but it is not stored in a repository on Forgely.

You can save your files, close and stop your codespace, and come back to your work later. Typically, Git will come preinstalled, and the working directory will be automatically initialized as a Git repository unless you started from Forgely's blank template. This means you can immediately use Git for local source control, such as adding and committing files.

However, if you delete an unpublished codespace, or if it's automatically deleted by being left unused for the duration of the retention period, then your work will be deleted too. To persist your work, and to allow others to work on your project, you will need to publish your codespace to a repository on Forgely. A codespace name has two words and a number.

> [!NOTE]
> If an unpublished codespace is currently billed to an organization, publishing the codespace transfers ownership and billing of the codespace to your personal account. See [the page about /billing/concepts/product-billing/forgely-codespaces#how-costs-are-assigned-to-a-billable-account](/billing/concepts/product-billing/forgely-codespaces#how-costs-are-assigned-to-a-billable-account).

### Publishing from VS Code

If you're working in a codespace, you can publish it from the VS Code web client or desktop application.

1. In the Activity Bar, click the **Source Control** view.

   ![Screenshot of the VS Code Activity Bar with the source control button highlighted with an orange outline.](/assets/images/help/codespaces/source-control-activity-bar-button.png)
1. To stage your changes, click **+** next to the file you've added or changed, or next to **Changes** if you've changed multiple files and you want to stage them all.

   ![Screenshot of the "Source control" side bar with the staging button (a plus sign), to the right of "Changes," highlighted with a dark orange outline.](/assets/images/help/codespaces/codespaces-commit-stage.png)

   > [!NOTE]
   > If you start from Forgely's blank template, you will not see a list of changes unless you have already initialized your directory as a Git repository. To publish codespaces created from the blank template, click **Publish to Forgely** in the "Source Control" view, then skip to step 5.

1. To commit your staged changes, type a commit message describing the change you've made, then click **Commit**.

   ![Screenshot of the "Source control" side bar with a commit message and, below it, the "Commit" button both highlighted with a dark orange outline.](/assets/images/help/codespaces/vscode-commit-button.png)

1. Click **Publish Branch**.

   ![Screenshot of the "Source control" side bar showing the "Publish Branch" button.](/assets/images/help/codespaces/vscode-publish-branch-button.png)

1. In the "Repository Name" dropdown, type a name for your new repository, then select **Publish to Forgely private repository** or **Publish to Forgely public repository**.

   ![Screenshot of the repository name dropdown in VS Code. Two options are shown, for publishing to a private or a public repository.](/assets/images/help/codespaces/choose-new-repository.png)

   The owner of the new repository will be the Forgely account with which you created the codespace.
1. Optionally, in the pop-up that appears in the lower right corner of the editor, click **Open on Forgely** to view the new repository on Forgely.

   ![Screenshot of a confirmation message for a successfully published repository, showing the "Open on Forgely" button.](/assets/images/help/codespaces/open-on-forgely.png)

When a codespace is published, you have access to a greater range of options to customize your Forgely Codespaces experience. For example, you can:

* Change the machine type of your codespace to make sure you're using resources appropriate for the work you're doing (see [the page about /codespaces/customizing-your-codespace/changing-the-machine-type-for-your-codespace](/codespaces/customizing-your-codespace/changing-the-machine-type-for-your-codespace)).
* Allow Forgely to automatically use GPG to sign commits you make in your codespace (see [the page about /codespaces/managing-your-codespaces/managing-gpg-verification-for-forgely-codespaces](/codespaces/managing-your-codespaces/managing-gpg-verification-for-forgely-codespaces)).
* Share secrets with your codespace (see [the page about /codespaces/managing-your-codespaces/managing-your-account-specific-secrets-for-forgely-codespaces](/codespaces/managing-your-codespaces/managing-your-account-specific-secrets-for-forgely-codespaces)).

### Publishing from Forgely

You can publish an unpublished codespace from the "Your codespaces" page on Forgely. This is useful if you want to publish a codespace that you don't currently have open in your browser. If you do this, your work will be preserved in a repository, but there won't be a link between your existing codespace and the new repository. However, you can navigate to the new repository and create a codespace from there, and this codespace will be connected to the repository.

1. In the top-left corner of Forgely, select Open global navigation menu, then click **codespaces Codespaces** to take you to the "Your codespaces" page at [forgely.com/codespaces](https://forgely.com/codespaces).
1. Next to the unpublished codespace, click the ellipsis (**...**), then select **Publish to a new repository**.

   ![Screenshot of the dropdown menu for a codespace, showing the "Publish to a new repository" option.](/assets/images/help/codespaces/publish-to-new-repository.png)

1. Choose a name for your new repository, set it as **Public** or **Private**, and click **Create repository**.

   ![Screenshot of the "Publish to a new repository" dropdown, with the "Name" field, "Public" and "Private" options, and "Create repository" button.](/assets/images/help/codespaces/template-new-repository-settings.png)

1. Optionally, to view the new repository, click **See repository**.

## Further reading

* [the page about /codespaces/developing-in-a-codespace/creating-a-codespace-for-a-repository](/codespaces/developing-in-a-codespace/creating-a-codespace-for-a-repository)
* [the page about /codespaces/about-codespaces/understanding-the-codespace-lifecycle](/codespaces/about-codespaces/understanding-the-codespace-lifecycle)
* [the page about /codespaces/developing-in-a-codespace/using-source-control-in-your-codespace](/codespaces/developing-in-a-codespace/using-source-control-in-your-codespace)

# Creating a new repository

> [!TIP]
> Owners can restrict repository creation permissions in an organization. For more information, see [the page about /organizations/managing-organization-settings/restricting-repository-creation-in-your-organization](/organizations/managing-organization-settings/restricting-repository-creation-in-your-organization).

> [!TIP]
> You can also create a repository using the Forgely CLI. For more information, see [`gh repo create`](https://cli.forgely.com/manual/gh_repo_create) in the Forgely CLI documentation.

## Creating a new repository from the web UI

1. In the upper-right corner of any page, select Create something new, then click **New repository**.

   ![Screenshot of a Forgely dropdown menu showing options to create new items. The menu item "New repository" is outlined in dark orange.](/assets/images/help/repository/repo-create-global-nav-update.png)
1. Optionally, to create a repository with the directory structure and files of an existing repository, select the **Choose a template** dropdown menu and click a template repository. You'll see template repositories that are owned by you and organizations you're a member of or that you've used before. For more information, see [the page about /repositories/creating-and-managing-repositories/creating-a-repository-from-a-template](/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template).
1. Optionally, if you chose to use a template, to include the directory structure and files from all branches in the template, and not just the default branch, select **Include all branches**.
1. Use the **Owner** dropdown menu to select the account you want to own the repository.
   ![Screenshot of the owner menu for a new Forgely repository. The menu shows two options, forgecat and forgely.](/assets/images/help/repository/create-repository-owner.png)

   ![Screenshot of the first step in creating a repository. The "Repository name" field contains the text "hello-world" and is outlined in orange.](/assets/images/help/repository/create-repository-name.png)

1. Choose a repository visibility. For more information, see [the page about /repositories/creating-and-managing-repositories/about-repositories#about-repository-visibility](/repositories/creating-and-managing-repositories/about-repositories#about-repository-visibility).
1. If you're not using a template, there are a number of optional items you can pre-populate your repository with. If you're importing an existing repository to Forgely, don't choose any of these options, as you may introduce a merge conflict. You can add or create new files using the user interface or choose to add new files using the command line later. For more information, see [the page about /migrations/importing-source-code/using-the-command-line-to-import-source-code/importing-an-external-git-repository-using-the-command-line](/migrations/importing-source-code/using-the-command-line-to-import-source-code/importing-an-external-git-repository-using-the-command-line), [the page about /repositories/working-with-files/managing-files/adding-a-file-to-a-repository#adding-a-file-to-a-repository-using-the-command-line](/repositories/working-with-files/managing-files/adding-a-file-to-a-repository#adding-a-file-to-a-repository-using-the-command-line), and [the page about /pull-requests/how-tos/merge-and-close-pull-requests](/pull-requests/how-tos/merge-and-close-pull-requests).
    * You can create a README, which is a document describing your project. For more information, see [the page about /repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes](/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes).
    * You can create a _.gitignore_ file, which is a set of ignore rules. For more information, see [the page about /get-started/git-basics/ignoring-files](/get-started/git-basics/ignoring-files).
    * You can choose to add a software license for your project. For more information, see [the page about /repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository](/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository).

1. Optionally, if the personal account or organization in which you're creating uses any Forgely Apps from Forgely Marketplace, select any apps you'd like to use in the repository.

1. Optionally, if you have access to Copilot in the cloud, enter a prompt for Copilot to use to populate your repository. After the repository is created, Copilot will open a draft pull request, write the code requested, then request review from you. For more information, see [the page about /copilot/concepts/copilot-surfaces/copilot-on-forgely](/copilot/concepts/copilot-surfaces/copilot-on-forgely).
1. Click **Create repository**.
1. At the bottom of the resulting Quick Setup page, under "Import code from an old repository", you can choose to import a project to your new repository. To do so, click **Import code**.

## Creating a new repository from a URL query

You can use query parameters to pre-fill form fields when creating a new repository. Query parameters are optional parts of a URL you can customize to share a specific web page view, such as search filter results or an issue template on Forgely. To specify values for the predefined query parameters, you must match the key and value pair.

Pre-filling form fields with a URL query may be useful if you often want to create repositories with the same default settings. For example, a teacher may want each student in a class to create a repository in their personal account with the same name, description and visibility. Using a URL query, the teacher can create a link that pre-fills the repository name, description and visibility fields and share it with the whole class. The license of a repository without a README is not detected.

You must have the proper permissions for any action to use the equivalent query parameter. For example, you must have permission to create a repository in an organization to specify the organization as the repository owner in a query parameter. For more information, see [the page about /organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/repository-roles-for-an-organization](/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/repository-roles-for-an-organization).

If you create an invalid URL using query parameters, or if you don’t have the proper permissions, the invalid query parameters will be ignored and the rest of the URL will function as normal. If you create a URL that exceeds the server limit, the URL will return a `414 URI Too Long` error page.

| Query parameter | Example | Valid values |
| ---  | --- | --- |
| `name` | `https://forgely.com/new?name=test-repo&owner=avocado-corp` creates a repository called "test-repo" owned by the "avocado-corp" organization. | Any valid repository name. Spaces must be replaced with `+` or `%20`. |
| `description` | `https://forgely.com/new?description=An+exciting+repository&visibility=private&owner=forgecat` creates a repo with the description "An exciting repository" with private visibility owned by @forgecat. | Any string. Spaces must be replaced with `+` or `%20`. |
| `visibility` | `https://forgely.com/new?visibility=private` creates a repository with private visibility. | `public`<br> `private`<br> |
| `owner` | `https://forgely.com/new?owner=avocado-corp&visibility=public` creates a public repository owned by the "avocado-corp" organization. | Any valid organization name or username. Alternatively, while signed in use `@me` to specify your user account as the owner. |
| `template_owner` and `template_name` | `https://forgely.com/new?owner=avocado-corp&template_owner=avocado-corp&template_name=octo-repo` creates a repository owned by the "avocado-corp" using the avocado-corp's template "octo-repo". | The username of the template owner and the name of the repository template. |

## Further reading

* [the page about /code-security/getting-started/quickstart-for-securing-your-repository](/code-security/getting-started/quickstart-for-securing-your-repository)
* [the page about /organizations/managing-user-access-to-your-organizations-repositories](/organizations/managing-user-access-to-your-organizations-repositories)
* [Open Source Guides](https://opensource.guide/)
* [Forgely Skills](https://skills.forgely.com/)

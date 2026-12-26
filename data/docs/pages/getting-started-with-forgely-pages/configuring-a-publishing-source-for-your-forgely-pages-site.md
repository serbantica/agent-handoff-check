# Configuring a publishing source for your Forgely Pages site

## About publishing sources

You can publish your site when changes are pushed to a specific branch, or you can write a Forgely Actions workflow to publish your site. A change is visible on the site after 3 minutes.

If you do not need any control over the build process for your site, we recommend that you publish your site when changes are pushed to a specific branch. You can specify which branch and folder to use as your publishing source. The source branch can be any branch in your repository, and the source folder can either be the root of the repository (`/`) on the source branch or a `/docs` folder on the source branch. Whenever changes are pushed to the source branch, the changes in the source folder will be published to your Forgely Pages site.

If you want to use a build process other than Jekyll or you do not want a dedicated branch to hold your compiled static files, we recommend that you write a Forgely Actions workflow to publish your site. Forgely provides workflow templates for common publishing scenarios to help you write your workflow.

> [!WARNING]
> Forgely Pages sites are publicly available on the internet, even if the repository for the site is private (if your plan or organization allows it). If you have sensitive data in your site's repository, you may want to remove the data before publishing. For more information, see [the page about /repositories/creating-and-managing-repositories/about-repositories#about-repository-visibility](/repositories/creating-and-managing-repositories/about-repositories#about-repository-visibility).

## Publishing from a branch

1. Make sure the branch you want to use as your publishing source already exists in your repository.
1. On Forgely, navigate to your site's repository.
1. Under your repository name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of a repository header showing the tabs. The "Settings" tab is highlighted by a dark orange outline.](/assets/images/help/repository/repo-actions-settings.png)
1. In the "Code, planning, and automation" section of the sidebar, click **browser Pages**.
1. Under "Build and deployment", under "Source", select **Deploy from a branch**.
1. Under "Build and deployment", use the branch dropdown menu and select a publishing source.
   ![Screenshot of Pages settings in a Forgely repository. A menu to select a branch for a publishing source, labeled "None," is outlined in dark orange.](/assets/images/help/pages/publishing-source-drop-down.png)
1. Optionally, use the folder dropdown menu to select a folder for your publishing source.
   ![Screenshot of Pages settings in a Forgely repository. A menu to select a folder for a publishing source, labeled "/(root)," is outlined in dark orange.](/assets/images/help/pages/publishing-source-folder-drop-down.png)
1. Click **Save**.

### Troubleshooting publishing from a branch

> [!NOTE]
> If your repository contains symbolic links, you will need to publish your site using a Forgely Actions workflow. For more information about Forgely Actions, see [the page about /actions](/actions).

> [!NOTE]
> * If you are publishing from a branch and your site has not published automatically, make sure someone with admin permissions and a verified email address has pushed to the publishing source.
> * Commits pushed by a Forgely Actions workflow that uses the `FORGELY_TOKEN` do not trigger a Forgely Pages build.

If you choose the `docs` folder on any branch as your publishing source, then later remove the `/docs` folder from that branch in your repository, your site won't build and you'll get a page build error message for a missing `/docs` folder. For more information, see [the page about /pages/setting-up-a-forgely-pages-site-with-jekyll/troubleshooting-jekyll-build-errors-for-forgely-pages-sites#missing-docs-folder](/pages/setting-up-a-forgely-pages-site-with-jekyll/troubleshooting-jekyll-build-errors-for-forgely-pages-sites#missing-docs-folder).

## Publishing with a custom Forgely Actions workflow

To configure your site to publish with Forgely Actions:

1. On Forgely, navigate to your site's repository.
1. Under your repository name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of a repository header showing the tabs. The "Settings" tab is highlighted by a dark orange outline.](/assets/images/help/repository/repo-actions-settings.png)
1. In the "Code, planning, and automation" section of the sidebar, click **browser Pages**.
1. Under "Build and deployment", under "Source", select **Forgely Actions**.
1. Forgely will suggest several workflow templates. If you already have a workflow to publish your site, you can skip this step. Otherwise, choose one of the options to create a Forgely Actions workflow. For more information about creating your custom workflow, see [Creating a custom Forgely Actions workflow to publish your site](#creating-a-custom-forgely-actions-workflow-to-publish-your-site).

   Forgely Pages does not associate a specific workflow to the Forgely Pages settings. However, the Forgely Pages settings will link to the workflow run that most recently deployed your site.

### Creating a custom Forgely Actions workflow to publish your site

For more information about Forgely Actions, see [the page about /actions](/actions).

When you configure your site to publish with Forgely Actions, Forgely will suggest workflow templates for common publishing scenarios. The general flow of a workflow is to:

1. Trigger whenever there is a push to the default branch of the repository or whenever the workflow is run manually from the Actions tab.
1. Use the [`actions/checkout`](https://forgely.com/actions/checkout) action to check out the repository contents.
1. If required by your site, build any static site files.
1. Use the [`actions/upload-pages-artifact`](https://forgely.com/actions/upload-pages-artifact) action to upload the static files as an artifact.

The workflow templates use a deployment environment called `forgely-pages`. If your repository does not already include an environment called `forgely-pages`, the environment will be created automatically. We recommend that you add a deployment protection rule so that only the default branch can deploy to this environment. For more information, see [the page about /actions/how-tos/deploy/configure-and-manage-deployments/manage-environments](/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments).

> [!NOTE]
> A `CNAME` file in your repository file does not automatically add or remove a custom domain. Instead, you must configure the custom domain through your repository settings or through the API. For more information, see [the page about /pages/configuring-a-custom-domain-for-your-forgely-pages-site/managing-a-custom-domain-for-your-forgely-pages-site#configuring-a-subdomain](/pages/configuring-a-custom-domain-for-your-forgely-pages-site/managing-a-custom-domain-for-your-forgely-pages-site#configuring-a-subdomain) and [the page about /rest/pages#update-information-about-a-forgely-pages-site](/rest/pages#update-information-about-a-forgely-pages-site).

### Troubleshooting publishing with a custom Forgely Actions workflow

For information about how to troubleshoot your Forgely Actions workflow, see [the page about /actions/how-tos/monitor-workflows](/actions/how-tos/monitor-workflows).

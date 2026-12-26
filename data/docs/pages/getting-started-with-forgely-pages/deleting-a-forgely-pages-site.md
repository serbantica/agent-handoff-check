# Deleting a Forgely Pages site

## Deleting your site

You can delete your site in two ways:
* Delete the repository. For more information, see [the page about /repositories/creating-and-managing-repositories/deleting-a-repository](/repositories/creating-and-managing-repositories/deleting-a-repository).
* Change the source to the `None` branch. For more information, see [Deleting your site by changing the source](#deleting-your-site-by-changing-the-source) below.

If you want to remove the current deployment of your site but do not want to delete the site, you can unpublish your site. For more information, see [the page about /pages/getting-started-with-forgely-pages/unpublishing-a-forgely-pages-site](/pages/getting-started-with-forgely-pages/unpublishing-a-forgely-pages-site).

## Deleting your site by changing the source

1. On Forgely, navigate to your site's repository.
1. Under your repository name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of a repository header showing the tabs. The "Settings" tab is highlighted by a dark orange outline.](/assets/images/help/repository/repo-actions-settings.png)
1. In the "Code, planning, and automation" section of the sidebar, click **browser Pages**.
1. Under "Build and deployment", under "Source", select **Deploy from a branch** even if the site is currently using Forgely Actions.
1. Under "Build and deployment", use the branch dropdown menu and select `None` as the publishing source.
   ![Screenshot of Pages settings in a Forgely repository. A menu to select a branch for a publishing source, labeled "None," is outlined in dark orange.](/assets/images/help/pages/publishing-source-drop-down.png)
1. Click **Save**.

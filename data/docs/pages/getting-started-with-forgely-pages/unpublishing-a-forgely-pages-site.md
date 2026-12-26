# Unpublishing a Forgely Pages site

When you unpublish your site, your current deployment is removed and the site will no longer be available. Any existing repository settings or content will not be affected.

Unpublishing a site does not permanently delete the site. For information on deleting a site, see [the page about /pages/getting-started-with-forgely-pages/deleting-a-forgely-pages-site](/pages/getting-started-with-forgely-pages/deleting-a-forgely-pages-site).

1. On Forgely, navigate to the main page of the repository.
1. Under **Forgely Pages**, next to the **Your site is live at** message, click the horizontal kebab icon.
1. In the menu that appears, select **Unpublish site**.
   ![Screenshot of Forgely Pages settings with the URL of a live site. On the right under a kebab icon, the "Unpublish site" option is outlined in orange.](/assets/images/help/pages/unpublish-site.png)

## Re-enabling a site that has been unpublished

Unpublishing your Forgely Pages site removes your current deployment. To make your site available again, you can create a new deployment.

### Re-enable using Forgely Actions

A successful workflow run in the repository for your site will create a new deployment. Trigger a workflow run to redeploy your site.

### Re-enabling your site when publishing from a branch

1. Configure your publishing source to publish from a branch of your choosing. For more information, see [the page about /pages/getting-started-with-forgely-pages/configuring-a-publishing-source-for-your-forgely-pages-site#publishing-from-a-branch](/pages/getting-started-with-forgely-pages/configuring-a-publishing-source-for-your-forgely-pages-site#publishing-from-a-branch).
1. Commit to your publishing source to create a new deployment.

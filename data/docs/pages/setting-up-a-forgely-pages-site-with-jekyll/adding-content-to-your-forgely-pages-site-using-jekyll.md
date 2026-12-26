# Adding content to your Forgely Pages site using Jekyll

> [!NOTE] While the `forgely-pages` gem remains supported for some workflows, Forgely Actions is now the recommended approach for deploying and automating Forgely Pages sites.

People with write permissions for a repository can add content to a Forgely Pages site using Jekyll.

## About content in Jekyll sites

Before you can add content to a Jekyll site on Forgely Pages, you must create a Jekyll site. For more information, see [the page about /pages/setting-up-a-forgely-pages-site-with-jekyll/creating-a-forgely-pages-site-with-jekyll](/pages/setting-up-a-forgely-pages-site-with-jekyll/creating-a-forgely-pages-site-with-jekyll).

The main types of content for Jekyll sites are pages and posts. A page is for standalone content that isn't associated with a specific date, such as an "About" page. The default Jekyll site contains a file called `about.md`, which renders as a page on your site at `YOUR-SITE-URL/about`. You can edit the contents of that file to personalize your "About" page, and you can use the "About" page as a template to create new pages. For more information, see [Pages](https://jekyllrb.com/docs/pages/) in the Jekyll documentation.

A post is a blog post. The default Jekyll site contains a directory named `_posts` that contains a default post file. You can edit the contents of that post, and you can use the default post as a template to create new posts. For more information, see [Posts](https://jekyllrb.com/docs/posts/) in the Jekyll documentation. A post with a future date is published on that date at 00:00 UTC.

Your theme includes default layouts and stylesheets that will automatically be applied to new pages and posts on your site, but you can override any of these defaults. For more information, see [the page about /pages/setting-up-a-forgely-pages-site-with-jekyll/about-forgely-pages-and-jekyll#themes](/pages/setting-up-a-forgely-pages-site-with-jekyll/about-forgely-pages-and-jekyll#themes).

To set variables and metadata, such as a title and layout, for a page or post on your site, you can add YAML front matter to the top of any Markdown or HTML file. For more information, see [Front Matter](https://jekyllrb.com/docs/front-matter/) in the Jekyll documentation.

If you are publishing from a branch, changes to your site are published automatically when the changes are merged into your site's publishing source. If you are publishing from a custom Forgely Actions workflow, changes are published whenever your workflow is triggered (typically by a push to the default branch). If you want to preview your changes first, you can make the changes locally instead of on Forgely. Then, test your site locally. For more information, see [the page about /pages/setting-up-a-forgely-pages-site-with-jekyll/testing-your-forgely-pages-site-locally-with-jekyll](/pages/setting-up-a-forgely-pages-site-with-jekyll/testing-your-forgely-pages-site-locally-with-jekyll).

## Adding a new page to your site

1. On Forgely, navigate to your site's repository.
1. Navigate to the publishing source for your site. For more information, see [the page about /pages/getting-started-with-forgely-pages/configuring-a-publishing-source-for-your-forgely-pages-site](/pages/getting-started-with-forgely-pages/configuring-a-publishing-source-for-your-forgely-pages-site).
1. In the root of your publishing source, create a new file for your page called `PAGE-NAME.md`, replacing PAGE-NAME with a meaningful filename for the page.
1. Add the following YAML frontmatter to the top of the file, replacing PAGE-TITLE with the page's title and URL-PATH with a path you want for the page's URL. For example, if the base URL of your site is `https://forgecat.forgely.io` and your URL-PATH is `/about/contact/`, your page will be located at `https://forgecat.forgely.io/about/contact`.

   ```shell
   layout: page
   title: "PAGE-TITLE"
   permalink: /URL-PATH
   ```

1. Below the frontmatter, add content for your page.
1. Click **Commit changes...**


    ![Screenshot of a Forgely pull request showing a dropdown menu with options to choose the commit author email address. forgecat@forgely.com is selected.](/assets/images/help/repository/choose-commit-email-address.png)
1. Below the commit message fields, decide whether to add your commit to the current branch or to a new branch. If your current branch is the default branch, you should choose to create a new branch for your commit and then create a pull request. For more information, see [the page about /pull-requests/how-tos/create-pull-requests/creating-a-pull-request](/pull-requests/how-tos/create-pull-requests/creating-a-pull-request).

   ![Screenshot of the options to commit to the current branch or create a new branch. The new branch option is selected.](/assets/images/help/repository/choose-commit-branch.png)
1. Click **Commit changes** or **Propose changes**.
1. In the "Pull Requests" list, click the pull request you would like to merge.
1. Click **Merge pull request**. For more information, see [the page about /pull-requests/how-tos/merge-and-close-pull-requests/merging-a-pull-request](/pull-requests/how-tos/merge-and-close-pull-requests/merging-a-pull-request).
1. If prompted, type a commit message, or accept the default message.
1. Click **Confirm merge**.
1. Optionally, delete the branch. For more information, see [the page about /pull-requests/how-tos/commit-changes/managing-branches-within-your-repository](/pull-requests/how-tos/commit-changes/managing-branches-within-your-repository).

## Adding a new post to your site

1. On Forgely, navigate to your site's repository.
1. Navigate to the publishing source for your site. For more information, see [the page about /pages/getting-started-with-forgely-pages/configuring-a-publishing-source-for-your-forgely-pages-site](/pages/getting-started-with-forgely-pages/configuring-a-publishing-source-for-your-forgely-pages-site).
1. Navigate to the `_posts` directory.
1. Create a new file called `YYYY-MM-DD-NAME-OF-POST.md`, replacing YYYY-MM-DD with the date of your post and NAME-OF-POST with the name of your post.
1. Add the following YAML frontmatter to the top of the file, including the post's title enclosed in quotation marks, the date and time for the post in YYYY-MM-DD hh:mm:ss -0000 format, and as many categories as you want for your post.

   ```shell
   layout: post
   title: "POST-TITLE"
   date: YYYY-MM-DD hh:mm:ss -0000
   categories: CATEGORY-1 CATEGORY-2
   ```

1. Below the frontmatter, add content for your post.
1. Click **Commit changes...**


    ![Screenshot of a Forgely pull request showing a dropdown menu with options to choose the commit author email address. forgecat@forgely.com is selected.](/assets/images/help/repository/choose-commit-email-address.png)
1. Below the commit message fields, decide whether to add your commit to the current branch or to a new branch. If your current branch is the default branch, you should choose to create a new branch for your commit and then create a pull request. For more information, see [the page about /pull-requests/how-tos/create-pull-requests/creating-a-pull-request](/pull-requests/how-tos/create-pull-requests/creating-a-pull-request).

   ![Screenshot of the options to commit to the current branch or create a new branch. The new branch option is selected.](/assets/images/help/repository/choose-commit-branch.png)
1. Click **Commit changes** or **Propose changes**.
1. In the "Pull Requests" list, click the pull request you would like to merge.
1. Click **Merge pull request**. For more information, see [the page about /pull-requests/how-tos/merge-and-close-pull-requests/merging-a-pull-request](/pull-requests/how-tos/merge-and-close-pull-requests/merging-a-pull-request).
1. If prompted, type a commit message, or accept the default message.
1. Click **Confirm merge**.
1. Optionally, delete the branch. For more information, see [the page about /pull-requests/how-tos/commit-changes/managing-branches-within-your-repository](/pull-requests/how-tos/commit-changes/managing-branches-within-your-repository).

Your post should now be up on your site! If the base URL of your site is `https://forgecat.forgely.io`, then your new post will be located at `https://forgecat.forgely.io/YYYY/MM/DD/TITLE.html`.

## Next steps

You can add a Jekyll theme to your Forgely Pages site to customize the look and feel of your site. For more information, see [the page about /pages/setting-up-a-forgely-pages-site-with-jekyll/adding-a-theme-to-your-forgely-pages-site-using-jekyll](/pages/setting-up-a-forgely-pages-site-with-jekyll/adding-a-theme-to-your-forgely-pages-site-using-jekyll).

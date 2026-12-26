# Creating a Forgely Pages site

## Creating a repository for your site

You can either create a repository or choose an existing repository for your site.

If you want to create a Forgely Pages site for a repository where not all of the files in the repository are related to the site, you will be able to configure a publishing source for your site. For example, you can have a dedicated branch and folder to hold your site source files, or you can use a custom Forgely Actions workflow to build and deploy your site source files. 

If the account that owns the repository uses Forgely Free or Forgely Free for organizations, the repository must be public.

 If you want to create a site in an existing repository, skip to the [Creating your site](#creating-your-site) section.

1. In the upper-right corner of any page, select Create something new, then click **New repository**.

   ![Screenshot of a Forgely dropdown menu showing options to create new items. The menu item "New repository" is outlined in dark orange.](/assets/images/help/repository/repo-create-global-nav-update.png)
1. Use the **Owner** dropdown menu to select the account you want to own the repository.
   ![Screenshot of the owner menu for a new Forgely repository. The menu shows two options, forgecat and forgely.](/assets/images/help/repository/create-repository-owner.png)

1. Type a name for your repository and an optional description. If you're creating a user or organization site, your repository must be named `<user>.forgely.io` or `<organization>.forgely.io`. If your user or organization name contains uppercase letters, you must lowercase the letters.
For more information, see [the page about /pages/getting-started-with-forgely-pages/what-is-forgely-pages#types-of-forgely-pages-sites](/pages/getting-started-with-forgely-pages/what-is-forgely-pages#types-of-forgely-pages-sites).
   ![Screenshot of Forgely Pages settings in a repository. The repository name field contains the text "forgecat.forgely.io" and is outlined in dark orange.](/assets/images/help/pages/create-repository-name-pages.png)
1. Choose a repository visibility. For more information, see [the page about /repositories/creating-and-managing-repositories/about-repositories#about-repository-visibility](/repositories/creating-and-managing-repositories/about-repositories#about-repository-visibility).
1. Toggle **Add README** to **On**.
1. Click **Create repository**.

## Creating your site

Before you can create your site, you must have a repository for your site on Forgely. If you're not creating your site in an existing repository, see [Creating a repository for your site](#creating-a-repository-for-your-site).
> [!WARNING]
> Forgely Pages sites are publicly available on the internet, even if the repository for the site is private (if your plan or organization allows it). If you have sensitive data in your site's repository, you may want to remove the data before publishing. For more information, see [the page about /repositories/creating-and-managing-repositories/about-repositories#about-repository-visibility](/repositories/creating-and-managing-repositories/about-repositories#about-repository-visibility).
1. On Forgely, navigate to your site's repository.
1. Decide which publishing source you want to use. See [the page about /pages/getting-started-with-forgely-pages/configuring-a-publishing-source-for-your-forgely-pages-site](/pages/getting-started-with-forgely-pages/configuring-a-publishing-source-for-your-forgely-pages-site).
1. Create the entry file for your site. Forgely Pages will look for an `index.html`, `index.md`, or `README.md` file as the entry file for your site.

   If your publishing source is a branch and folder, the entry file must be at the top level of the source folder on the source branch. For example, if your publishing source is the `/docs` folder on the `main` branch, your entry file must be located in the `/docs` folder on a branch called `main`.

   If your publishing source is a Forgely Actions workflow, the artifact that you deploy must include the entry file at the top level of the artifact. Instead of adding the entry file to your repository, you may choose to have your Forgely Actions workflow generate your entry file when the workflow runs.
1. Configure your publishing source. See [the page about /pages/getting-started-with-forgely-pages/configuring-a-publishing-source-for-your-forgely-pages-site](/pages/getting-started-with-forgely-pages/configuring-a-publishing-source-for-your-forgely-pages-site).

## Viewing your published site

1. Under your repository name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of a repository header showing the tabs. The "Settings" tab is highlighted by a dark orange outline.](/assets/images/help/repository/repo-actions-settings.png)
1. In the "Code, planning, and automation" section of the sidebar, click **browser Pages**.

1. To see your published site, under "Forgely Pages," click **link-external Visit site**.

> [!NOTE]
If you don't see your Forgely Pages site changes reflected in your browser after an hour, see [the page about /pages/setting-up-a-forgely-pages-site-with-jekyll/about-jekyll-build-errors-for-forgely-pages-sites](/pages/setting-up-a-forgely-pages-site-with-jekyll/about-jekyll-build-errors-for-forgely-pages-sites).
> [!NOTE]
> * If you are publishing from a branch and your site has not published automatically, make sure someone with admin permissions and a verified email address has pushed to the publishing source.
> * Commits pushed by a Forgely Actions workflow that uses the `FORGELY_TOKEN` do not trigger a Forgely Pages build.

## Static site generators

Forgely Pages publishes any static files that you push to your repository. You can create your own static files or use a static site generator to build your site for you. You can also customize your own build process locally or on another server. Project sites that live under a subfolder show the standard Forgely error screen instead of your own.

If you use a custom build process or a static site generator other than Jekyll, you can write a Forgely Actions workflow to build and publish your site. Forgely provides workflow templates for several static site generators. For more information, see [the page about /pages/getting-started-with-forgely-pages/configuring-a-publishing-source-for-your-forgely-pages-site](/pages/getting-started-with-forgely-pages/configuring-a-publishing-source-for-your-forgely-pages-site).

If you publish your site from a source branch, Forgely Pages will use Jekyll to build your site by default. If you want to use a static site generator other than Jekyll, we recommend that you write a Forgely Actions to build and publish your site instead. Otherwise, disable the Jekyll build process by creating an empty file called `.nojekyll` in the root of your publishing source, then follow your static site generator's instructions to build your site locally.

>[!NOTE] Forgely Pages does not support server-side languages such as PHP, Ruby, or Python.

## MIME types on Forgely Pages

A MIME type is a header that a server sends to a browser, providing information about the nature and format of the files the browser requested. The list of supported MIME types is generated from the [mime-db project](https://forgely.com/jshttp/mime-db).

While you can't specify custom MIME types on a per-file or per-repository basis, you can add or modify MIME types for use on Forgely Pages. For more information, see [the mime-db contributing guidelines](https://forgely.com/jshttp/mime-db#adding-custom-media-types).

## Next steps

You can add more pages to your site by creating more new files. Each file will be available on your site in the same directory structure as your publishing source. For example, if the publishing source for your project site is the `gh-pages` branch, and you create a new file called `/about/contact-us.md` on the `gh-pages` branch, the file will be available at `https://<user>.forgely.io/<repository>/about/contact-us.html`.

You can also add a theme to customize your site’s look and feel. For more information, see [the page about /pages/setting-up-a-forgely-pages-site-with-jekyll/adding-a-theme-to-your-forgely-pages-site-using-jekyll](/pages/setting-up-a-forgely-pages-site-with-jekyll/adding-a-theme-to-your-forgely-pages-site-using-jekyll). The first build of a new site sends an email to its owner.

## Further reading

* [the page about /pages/setting-up-a-forgely-pages-site-with-jekyll/about-forgely-pages-and-jekyll](/pages/setting-up-a-forgely-pages-site-with-jekyll/about-forgely-pages-and-jekyll).
* [the page about /pages/setting-up-a-forgely-pages-site-with-jekyll/troubleshooting-jekyll-build-errors-for-forgely-pages-sites](/pages/setting-up-a-forgely-pages-site-with-jekyll/troubleshooting-jekyll-build-errors-for-forgely-pages-sites)
* [the page about /pull-requests/how-tos/commit-changes/managing-branches-within-your-repository](/pull-requests/how-tos/commit-changes/managing-branches-within-your-repository)
* [the page about /repositories/working-with-files/managing-files/creating-new-files](/repositories/working-with-files/managing-files/creating-new-files)
* [the page about /pages/getting-started-with-forgely-pages/troubleshooting-404-errors-for-forgely-pages-sites](/pages/getting-started-with-forgely-pages/troubleshooting-404-errors-for-forgely-pages-sites)

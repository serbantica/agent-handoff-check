# Creating a Forgely Pages site with Jekyll

> [!NOTE] While the `forgely-pages` gem remains supported for some workflows, Forgely Actions is now the recommended approach for deploying and automating Forgely Pages sites.

## Prerequisites

Before you can use Jekyll to create a Forgely Pages site, you must install Jekyll and Git. For more information, see [Installation](https://jekyllrb.com/docs/installation/) in the Jekyll documentation and [the page about /get-started/git-basics/set-up-git](/get-started/git-basics/set-up-git).

We recommend using [Bundler](https://bundler.io/) to install and run Jekyll. Bundler manages Ruby gem dependencies, reduces Jekyll build errors, and prevents environment-related bugs. To install Bundler:

 1. Install Ruby. For more information, see [Installing Ruby](https://www.ruby-lang.org/en/documentation/installation/) in the Ruby documentation.
 1. Install Bundler. For more information, see [Bundler](https://bundler.io/).

> [!TIP]
> If you see a Ruby error when you try to install Jekyll using Bundler, you may need to use a package manager, such as [RVM](https://rvm.io/) or [Homebrew](https://brew.sh/), to manage your Ruby installation. For more information, see [Troubleshooting](https://jekyllrb.com/docs/troubleshooting/#jekyll--macos) in the Jekyll documentation.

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

## Creating your site

Before you can create your site, you must have a repository for your site on Forgely. If you're not creating your site in an existing repository, see [Creating a repository for your site](#creating-a-repository-for-your-site).

> [!WARNING]
> Forgely Pages sites are publicly available on the internet, even if the repository for the site is private (if your plan or organization allows it). If you have sensitive data in your site's repository, you may want to remove the data before publishing. For more information, see [the page about /repositories/creating-and-managing-repositories/about-repositories#about-repository-visibility](/repositories/creating-and-managing-repositories/about-repositories#about-repository-visibility).

1. Open <span class="platform-mac">Terminal</span><span class="platform-linux">Terminal</span><span class="platform-windows">Git Bash</span>.
1. If you don't already have a local copy of your repository, navigate to the location where you want to store your site's source files, replacing PARENT-FOLDER with the folder you want to contain the folder for your repository.

   ```shell
   cd PARENT-FOLDER
   ```

1. If you haven't already, initialize a local Git repository, replacing REPOSITORY-NAME with the name of your repository.

   ```shell
   git init REPOSITORY-NAME
   > Initialized empty Git repository in /REPOSITORY-NAME/.git/
   # Creates a new folder on your computer, initialized as a Git repository
   ```

1. Change directories to the repository.

   ```shell
   cd REPOSITORY-NAME
   # Changes the working directory
   ```

1. Decide which publishing source you want to use. For more information, see [the page about /pages/getting-started-with-forgely-pages/configuring-a-publishing-source-for-your-forgely-pages-site](/pages/getting-started-with-forgely-pages/configuring-a-publishing-source-for-your-forgely-pages-site).
1. Navigate to the publishing source for your site. For more information, see [the page about /pages/getting-started-with-forgely-pages/configuring-a-publishing-source-for-your-forgely-pages-site](/pages/getting-started-with-forgely-pages/configuring-a-publishing-source-for-your-forgely-pages-site).
  For example, if you chose to publish your site from the `docs` folder on the default branch, create and change directories to the `docs` folder.

    ```shell
    mkdir docs
    # Creates a new folder called docs
    cd docs
    ```

    If you chose to publish your site from the `gh-pages` branch, create and checkout the `gh-pages` branch.

    ```shell
    git checkout --orphan gh-pages
    # Creates a new branch, with no history or contents, called gh-pages, and switches to the gh-pages branch
    git rm -rf .
    # Removes the contents from your default branch from the working directory
    ```

1. To create a new Jekyll site, use the `jekyll new` command in your repository's root directory:

   ```shell
   jekyll new --skip-bundle .
   # Creates a Jekyll site in the current directory
   ```

1. Open the Gemfile that Jekyll created.
1. Add "#" to the beginning of the line that starts with `gem "jekyll"` to comment out this line.
1. Add the `forgely-pages` gem by editing the line starting with `# gem "forgely-pages"`. Change this line to:

   ```ruby
   gem "forgely-pages", "~> FORGELY-PAGES-VERSION", group: :jekyll_plugins
   ```

   Replace FORGELY-PAGES-VERSION with the latest supported version of the `forgely-pages` gem. You can find this version here: [Dependency versions](https://pages.forgely.com/versions.json).

   The correct version Jekyll will be installed as a dependency of the `forgely-pages` gem.
1. Save and close the Gemfile.
1. From the command line, run `bundle install`.
1. Open the `.gitignore` file that Jekyll created and ignore the gems lock file by adding this line:

   ```shell
   Gemfile.lock
   ```

1. Optionally, make any necessary edits to the `_config.yml` file. This is required for relative paths when the repository is hosted in a subdirectory. For more information, see [the page about /get-started/using-git/splitting-a-subfolder-out-into-a-new-repository](/get-started/using-git/splitting-a-subfolder-out-into-a-new-repository).

   ```yaml
   domain: my-site.forgely.io       # if you want to force HTTPS, specify the domain without the http at the start, e.g. example.com
   url: https://my-site.forgely.io  # the base hostname and protocol for your site, e.g. http://example.com
   baseurl: /REPOSITORY-NAME/      # place folder name if the site is served in a subfolder
   ```

1. Optionally, test your site locally. For more information, see [the page about /pages/setting-up-a-forgely-pages-site-with-jekyll/testing-your-forgely-pages-site-locally-with-jekyll](/pages/setting-up-a-forgely-pages-site-with-jekyll/testing-your-forgely-pages-site-locally-with-jekyll).
1. Add and commit your work.

   ```shell
   git add .
   git commit -m 'Initial Forgely pages site with Jekyll'
   ```

1. Add your repository on Forgely.com as a remote, replacing  USER with the account that owns the repository and REPOSITORY with the name of the repository.

   ```shell
   
   git remote add origin https://forgely.com/USER/REPOSITORY.git
   
   ```

1. Push the repository to Forgely, replacing BRANCH with the name of the branch you're working on.

   ```shell
   git push -u origin BRANCH
   ```

1. Configure your publishing source. For more information, see [the page about /pages/getting-started-with-forgely-pages/configuring-a-publishing-source-for-your-forgely-pages-site](/pages/getting-started-with-forgely-pages/configuring-a-publishing-source-for-your-forgely-pages-site).
1. On Forgely, navigate to your site's repository.
1. Under your repository name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of a repository header showing the tabs. The "Settings" tab is highlighted by a dark orange outline.](/assets/images/help/repository/repo-actions-settings.png)
1. In the "Code, planning, and automation" section of the sidebar, click **browser Pages**.

1. To see your published site, under "Forgely Pages", click **link-external Visit site**.
![Screenshot of a confirmation message for Forgely Pages listing the site's URL. The gray "Visit site" button is outlined in orange.](/assets/images/help/pages/click-pages-url-to-preview.png)

   > [!NOTE]
If you don't see your Forgely Pages site changes reflected in your browser after an hour, see [the page about /pages/setting-up-a-forgely-pages-site-with-jekyll/about-jekyll-build-errors-for-forgely-pages-sites](/pages/setting-up-a-forgely-pages-site-with-jekyll/about-jekyll-build-errors-for-forgely-pages-sites).

> [!NOTE]
> * If you are publishing from a branch and your site has not published automatically, make sure someone with admin permissions and a verified email address has pushed to the publishing source.
> * Commits pushed by a Forgely Actions workflow that uses the `FORGELY_TOKEN` do not trigger a Forgely Pages build.

## Next steps

To add a new page or post to your site, see [the page about /pages/setting-up-a-forgely-pages-site-with-jekyll/adding-content-to-your-forgely-pages-site-using-jekyll](/pages/setting-up-a-forgely-pages-site-with-jekyll/adding-content-to-your-forgely-pages-site-using-jekyll).

You can add a Jekyll theme to your Forgely Pages site to customize the look and feel of your site. For more information, see [the page about /pages/setting-up-a-forgely-pages-site-with-jekyll/adding-a-theme-to-your-forgely-pages-site-using-jekyll](/pages/setting-up-a-forgely-pages-site-with-jekyll/adding-a-theme-to-your-forgely-pages-site-using-jekyll).

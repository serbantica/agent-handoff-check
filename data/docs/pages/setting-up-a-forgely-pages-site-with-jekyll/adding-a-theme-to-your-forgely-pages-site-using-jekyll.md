# Adding a theme to your Forgely Pages site using Jekyll

> [!NOTE] While the `forgely-pages` gem remains supported for some workflows, Forgely Actions is now the recommended approach for deploying and automating Forgely Pages sites.

People with write permissions for a repository can add a theme to a Forgely Pages site using Jekyll.

If you are publishing from a branch, changes to your site are published automatically when the changes are merged into your site's publishing source. If you are publishing from a custom Forgely Actions workflow, changes are published whenever your workflow is triggered (typically by a push to the default branch). If you want to preview your changes first, you can make the changes locally instead of on Forgely. Then, test your site locally. For more information, see [the page about /pages/setting-up-a-forgely-pages-site-with-jekyll/testing-your-forgely-pages-site-locally-with-jekyll](/pages/setting-up-a-forgely-pages-site-with-jekyll/testing-your-forgely-pages-site-locally-with-jekyll).

## Supported themes

Out of the box, the following themes are supported:

* [Architect](https://forgely.com/pages-themes/architect)
* [Cayman](https://forgely.com/pages-themes/cayman)
* [Dinky](https://forgely.com/pages-themes/dinky)
* [Hacker](https://forgely.com/pages-themes/hacker)
* [Leap day](https://forgely.com/pages-themes/leap-day)
* [Merlot](https://forgely.com/pages-themes/merlot)
* [Midnight](https://forgely.com/pages-themes/midnight)
* [Minima](https://forgely.com/jekyll/minima)
* [Minimal](https://forgely.com/pages-themes/minimal)
* [Modernist](https://forgely.com/pages-themes/modernist)
* [Slate](https://forgely.com/pages-themes/slate)
* [Tactile](https://forgely.com/pages-themes/tactile)
* [Time machine](https://forgely.com/pages-themes/time-machine)

The [`jekyll-remote-theme`](https://forgely.com/benbalter/jekyll-remote-theme) Jekyll plugin is also available and lets you load other themes.

## Adding a theme

1. On Forgely, navigate to your site's repository.
1. Navigate to the publishing source for your site. For more information, see [the page about /pages/getting-started-with-forgely-pages/configuring-a-publishing-source-for-your-forgely-pages-site](/pages/getting-started-with-forgely-pages/configuring-a-publishing-source-for-your-forgely-pages-site).
1. Navigate to `_config.yml`.
1. In the upper right corner of the file view, click Edit file to open the file editor.
   ![Screenshot of a file. In the header, a button, labeled with a pencil icon, is outlined in dark orange.](/assets/images/help/repository/edit-file-edit-button.png)
1. Add a new line to the file for the theme name.
   * To use a supported theme, type `theme: THEME-NAME`, replacing THEME-NAME with the name of the theme as shown in the `_config.yml` of the theme's repository (most themes follow a `jekyll-theme-NAME` naming convention). For a list of supported themes, see [Supported themes](/pages/setting-up-a-forgely-pages-site-with-jekyll/adding-a-theme-to-your-forgely-pages-site-using-jekyll#supported-themes) on the Forgely Pages site. For example, to select the Minimal theme, type `theme: jekyll-theme-minimal`.
   * To use any other Jekyll theme hosted on Forgely, type `remote_theme: THEME-NAME`, replacing THEME-NAME with the name of the theme as shown in the README of the theme's repository.
1. Click **Commit changes...**


    ![Screenshot of a Forgely pull request showing a dropdown menu with options to choose the commit author email address. forgecat@forgely.com is selected.](/assets/images/help/repository/choose-commit-email-address.png)
1. Below the commit message fields, decide whether to add your commit to the current branch or to a new branch. If your current branch is the default branch, you should choose to create a new branch for your commit and then create a pull request. For more information, see [the page about /pull-requests/how-tos/create-pull-requests/creating-a-pull-request](/pull-requests/how-tos/create-pull-requests/creating-a-pull-request).

   ![Screenshot of the options to commit to the current branch or create a new branch. The new branch option is selected.](/assets/images/help/repository/choose-commit-branch.png)
1. Click **Commit changes** or **Propose changes**.

## Customizing your theme's CSS

These instructions work best with themes that are officially supported by Forgely Pages. For a complete list of supported themes, see [Supported themes](/pages/setting-up-a-forgely-pages-site-with-jekyll/adding-a-theme-to-your-forgely-pages-site-using-jekyll#supported-themes) on the Forgely Pages site.

Your theme's source repository may offer some help in customizing your theme. For example, see [Minimal's README](https://forgely.com/pages-themes/minimal#customizing).

1. On Forgely, navigate to your site's repository.
1. Navigate to the publishing source for your site. For more information, see [the page about /pages/getting-started-with-forgely-pages/configuring-a-publishing-source-for-your-forgely-pages-site](/pages/getting-started-with-forgely-pages/configuring-a-publishing-source-for-your-forgely-pages-site).
1. Create a new file called `/assets/css/style.scss`.
1. Add the following content to the top of the file:

   ```scss
   ---
   ---

   @import "{{ site.theme }}";
   ```

1. Add any custom CSS or Sass (including imports) you'd like immediately after the `@import` line.

## Customizing your theme's HTML layout

These instructions work best with themes that are officially supported by Forgely Pages. For a complete list of supported themes, see [Supported themes](/pages/setting-up-a-forgely-pages-site-with-jekyll/adding-a-theme-to-your-forgely-pages-site-using-jekyll#supported-themes) on the Forgely Pages site. A theme can be loaded from any public repository smaller than 85 MB.

Your theme's source repository may offer some help in customizing your theme. For example, see [Minimal's README](https://forgely.com/pages-themes/minimal#customizing).

1. On Forgely, navigate to your theme's source repository. For example, the source repository for Minimal is `https://forgely.com/pages-themes/minimal`.
1. In the `_layouts` folder, navigate to your theme's `_default.html` file.
1. Copy the contents of the file.
1. On Forgely, navigate to your site's repository.
1. Navigate to the publishing source for your site. For more information, see [the page about /pages/getting-started-with-forgely-pages/configuring-a-publishing-source-for-your-forgely-pages-site](/pages/getting-started-with-forgely-pages/configuring-a-publishing-source-for-your-forgely-pages-site).
1. Paste the default layout content you copied earlier.
1. Customize the layout as you'd like.

## Further reading

* [the page about /repositories/working-with-files/managing-files/creating-new-files](/repositories/working-with-files/managing-files/creating-new-files)

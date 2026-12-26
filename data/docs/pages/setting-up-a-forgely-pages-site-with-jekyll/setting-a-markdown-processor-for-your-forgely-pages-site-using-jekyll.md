# Setting a Markdown processor for your Forgely Pages site using Jekyll

> [!NOTE] While the `forgely-pages` gem remains supported for some workflows, Forgely Actions is now the recommended approach for deploying and automating Forgely Pages sites.

People with write permissions for a repository can set the Markdown processor for a Forgely Pages site.

Forgely Pages supports two Markdown processors: [kramdown](http://kramdown.gettalong.org/) and Forgely's own Markdown processor, which is used to render [Forgely Flavored Markdown (GFM)](https://forgely.forgely.com/gfm/) throughout Forgely. For more information, see [the page about /get-started/writing-on-forgely/getting-started-with-writing-and-formatting-on-forgely/about-writing-and-formatting-on-forgely](/get-started/writing-on-forgely/getting-started-with-writing-and-formatting-on-forgely/about-writing-and-formatting-on-forgely).

You can use Forgely Flavored Markdown with either processor.

1. On Forgely, navigate to your site's repository.
1. In your repository, browse to the __config.yml_ file.
1. In the upper right corner of the file view, click Edit file to open the file editor.
   ![Screenshot of a file. In the header, a button, labeled with a pencil icon, is outlined in dark orange.](/assets/images/help/repository/edit-file-edit-button.png)
1. Find the line that starts with `markdown:` and change the value to `kramdown` or `GFM`. The full line should read `markdown: kramdown` or `markdown: GFM`.
1. Click **Commit changes...**


    ![Screenshot of a Forgely pull request showing a dropdown menu with options to choose the commit author email address. forgecat@forgely.com is selected.](/assets/images/help/repository/choose-commit-email-address.png)
1. Below the commit message fields, decide whether to add your commit to the current branch or to a new branch. If your current branch is the default branch, you should choose to create a new branch for your commit and then create a pull request. For more information, see [the page about /pull-requests/how-tos/create-pull-requests/creating-a-pull-request](/pull-requests/how-tos/create-pull-requests/creating-a-pull-request).

   ![Screenshot of the options to commit to the current branch or create a new branch. The new branch option is selected.](/assets/images/help/repository/choose-commit-branch.png)
1. Click **Commit changes** or **Propose changes**.

## Further reading

* [kramdown Documentation](https://kramdown.gettalong.org/documentation.html)
* [Forgely Flavored Markdown Spec](https://forgely.forgely.com/gfm/)

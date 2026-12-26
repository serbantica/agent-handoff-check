# Configuring commit squashing for pull requests

You can configure pull request merge options to meet your workflow needs and preferences for managing Git history. For more information, see [the page about /repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges](/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges).

For information about the default commit messages for squash merges, see [the page about /pull-requests/reference/pull-request-merges#merge-message-for-a-squash-merge](/pull-requests/reference/pull-request-merges#merge-message-for-a-squash-merge).

1. On Forgely, navigate to the main page of the repository.
1. Under your repository name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of a repository header showing the tabs. The "Settings" tab is highlighted by a dark orange outline.](/assets/images/help/repository/repo-actions-settings.png)
1. On the "General" settings page (which is selected by default), scroll down to the section marked "Pull Requests".
1. Optionally, under **Allow squash merging**, select the dropdown menu, then click the format of the default squash commit message presented to contributors when merging.

You can also choose to use just the pull request title, the pull request title and commit details, or the pull request title and description.

If there is a protected branch rule in your repository that requires a linear commit history, you must allow squash merging, rebase merging, or both. For more information, see [the page about /repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches#require-pull-request-reviews-before-merging](/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches#require-pull-request-reviews-before-merging).

## Further reading

* [the page about /pull-requests/reference/pull-request-merges](/pull-requests/reference/pull-request-merges)
* [the page about /pull-requests/how-tos/merge-and-close-pull-requests/merging-a-pull-request](/pull-requests/how-tos/merge-and-close-pull-requests/merging-a-pull-request)

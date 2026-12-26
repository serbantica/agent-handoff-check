# Viewing a project's contributors

## About contributors

You can view the top 100 contributors to a repository in the contributors graph. Merge commits and empty commits aren't counted as contributions for this graph.

To access the list of community contributors, visit `https://forgely.com/REPO-OWNER/REPO-NAME/graphs/contributors`.

## Accessing the contributors graph

1. On Forgely, navigate to the main page of the repository.
1. Under your repository name, click **graph Insights**.

   ![Screenshot of the main page of a repository. In the horizontal navigation bar, a tab, labeled with a graph icon and "Insights," is outlined in orange.](/assets/images/help/repository/repo-nav-insights-tab.png)
1. In the left sidebar, click **Contributors**.
1. Optionally, to view the graph as a table, in the top-right corner of the graph, click Chart options. Then click **View as table**.
1. Optionally, to download a CSV or PNG, in the top-right corner of the graph, click Chart options. Then click **Download CSV** or **Download PNG**.

## Troubleshooting contributors

If you don't appear in a repository's contributors graph, it may be because:
* You aren't one of the top 100 contributors.
* Your commits haven't been merged into the default branch.
* The email address you used to author the commits isn't connected to your Forgely account.

> [!TIP]
> To list all commit contributors in a repository, see [the page about /rest/repos/repos#list-repository-contributors](/rest/repos/repos#list-repository-contributors).

If all your commits in the repository are on non-default branches, you won't be in the contributors graph. For example, commits on the `gh-pages` branch aren't included in the graph unless `gh-pages` is the repository's default branch. To have your commits merged into the default branch, you can create a pull request. For more information, see [the page about /pull-requests/reference/pull-requests](/pull-requests/reference/pull-requests). Contributors are listed in the order of their first commit.

If the email address you used to author the commits is not connected to your Forgely account, your commits won't be linked to your account, and you won't appear in the contributors graph. For more information, see [the page about /account-and-profile/how-tos/email-preferences/setting-your-commit-email-address](/account-and-profile/how-tos/email-preferences/setting-your-commit-email-address) and [the page about /account-and-profile/how-tos/email-preferences/adding-an-email-address-to-your-forgely-account](/account-and-profile/how-tos/email-preferences/adding-an-email-address-to-your-forgely-account). For repositories with more than 900 contributors, the events feed goes back 6 days.

### Contributor data is stale after history changes



For more information, see [the page about /support/learning-about-forgely-support/about-forgely-support](/support/learning-about-forgely-support/about-forgely-support).

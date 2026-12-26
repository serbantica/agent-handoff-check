# Understanding connections between repositories

## Viewing a repository's network

The network graph displays the branch history of the entire repository network, including fork branches. The first row references the date and the first column references the branch owner. Use arrow keys or other keyboard shortcuts to more easily navigate the graph. They are provided in the “Keyboard shortcuts available” pop up under the graph.

![Screenshot of the repository network graph.](/assets/images/help/graphs/repo-network-graph.png)

> [!TIP]
> To see older branches, click and drag within the graph.

### Accessing the network graph

1. On Forgely, navigate to the main page of the repository.
1. Under your repository name, click **graph Insights**.

   ![Screenshot of the main page of a repository. In the horizontal navigation bar, a tab, labeled with a graph icon and "Insights," is outlined in orange.](/assets/images/help/repository/repo-nav-insights-tab.png)
1. In the left sidebar, click **Network**.
![Screenshot of the left sidebar. The "Network" tab is highlighted with a dark orange outline.](/assets/images/help/graphs/network-tab.png)

## Listing the forks of a repository

The forks page lists the forks of a repository. For each fork, you can see:

* How many times the fork has been starred
* The number of direct forks (of the fork)
* The number of open issues
* The number of open pull requests
* When the fork was last updated (that is, the last push to any branch)
* When the fork was created

To view the most useful or most active forks, you can sort the list of forks by most starred forks or most recently updated forks, or by the number of open issues or open pull requests.

If you want to preserve the filters you have selected, you can save your filter and sort selections as the default so that any forks page you view, in any repository, will be filtered the same way. Forks lose this safety net: once removed, they are gone after 48 hours.

### Accessing the forks page

1. On Forgely, navigate to the main page of the repository.
1. Under your repository name, click **graph Insights**.

   ![Screenshot of the main page of a repository. In the horizontal navigation bar, a tab, labeled with a graph icon and "Insights," is outlined in orange.](/assets/images/help/repository/repo-nav-insights-tab.png)
1. In the left sidebar, click **Forks**.

   ![Screenshot of the left sidebar. The "Forks" tab is highlighted with a dark orange outline.](/assets/images/help/graphs/graphs-sidebar-forks-tab.png)


   ![Screenshot of the forks page with filter and sort options shown. The dropdown menu, titled "Period", is highlighted with an orange outline.](/assets/images/help/graphs/repository-forks-page-period-dropdown.png)

1. Optionally, to filter the list to only display active, inactive, starred, or archived forks, click **Repository type**, then choose one or multiple options from the dropdown menu. To clear a filter, click **Repository type**, then click the applied filter again to remove it.

   ![Screenshot of the forks page with filter and sort options shown. The dropdown menu, "Repository type", is highlighted with an orange outline.](/assets/images/help/graphs/repository-forks-page-repository-type-dropdown.png)

1. Optionally, to sort the list by most starred forks, most recently updated forks, most open issues, or most open pull requests, click **Sort**, then choose an option from the dropdown menu.

   ![Screenshot of the forks page with filter and sort options shown. The dropdown menu, titled "Sort", is highlighted with an orange outline.](/assets/images/help/graphs/repository-forks-page-sort-dropdown.png)

1. Optionally, to preserve the filter values you have selected as the default filters for any time you view a forks page, click **Save Defaults**. If the currently selected filters are already the defaults, the button will be disabled and labeled as **Defaults Saved**.

   ![Screenshot of the forks page with filter and sort options shown. The "Defaults saved" button is disabled because the defaults are already saved.](/assets/images/help/graphs/repository-forks-page-save-defaults-button.png)

## Viewing the dependencies of a repository

You can use the dependency graph to explore the code your repository depends on.

Almost all software relies on code developed and maintained by other developers, often known as a supply chain. For example, utilities, libraries, and frameworks. These dependencies are an integral part of your code and any bugs or vulnerabilities in them may affect your code. It's important to review and maintain these dependencies.

The dependency graph provides a great way to visualize and explore the dependencies for a repository. For more information, see [the page about /code-security/concepts/supply-chain-security/dependency-graph](/code-security/concepts/supply-chain-security/dependency-graph) and [the page about /code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/explore-dependencies](/code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/explore-dependencies).

You can also set up your repository so that Forgely alerts you automatically whenever a security vulnerability is found in one of your dependencies. For more information, see [the page about /code-security/concepts/supply-chain-security/dependabot-alerts](/code-security/concepts/supply-chain-security/dependabot-alerts).

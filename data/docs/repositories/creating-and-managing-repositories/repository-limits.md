# Repository limits

Certain types of repository resources can be quite large, requiring excessive processing on Forgely. Because of this, limits are set to ensure requests complete in a reasonable amount of time. Exceeding the recommended maximum limit increases the risk of degraded repository health, which includes, but is not limited to, slow response times for basic Git operations and UI latency.

>[!NOTE] While following these guidelines can improve repository stability, it does not guarantee supportability, as other factors may lead to unexpected behavior.

Most of the limits below affect both Forgely and the API.

## Repository size

To ensure optimal performance and manageability, we recommend staying within the following maximum limits for repository structure and size. Automatic redelivery makes 1 attempt for webhooks of a repository with more than 3,000 collaborators.


  On-disk size refers to the size of the `.git` folder (the compressed form of the repository). Large repositories can slow down fetch operations and increase clone times for developers and CI. To manage repository size:

  * Use Git Large File Storage (Git LFS) for binary files.
  * Store programmatically generated files outside of Git, such as in object storage.

* **Directory width (number of entries in a single directory)**: 3,000

  Directories containing numerous frequently modified files can significantly increase repository maintenance costs and degrade the performance of basic Git operations. Segmenting files into a shallow directory structure will reduce the size of these trees and result in less new data created.

* **Directory depth**: 50

  Deep directory trees can make history-walking operations slower.

* **Number of branches**: 5,000

  Large numbers of branches can result in unnecessary data in fetch operations, leading to slow transfer times or in extreme cases throttled repository performance.

## Activity

To avoid throttling and performance issues, we recommend staying within the following operational limits.

* **Single object size**:

To track large files in a Git repository, we recommend using Git LFS. See [the page about /repositories/working-with-files/managing-large-files/about-git-large-file-storage](/repositories/working-with-files/managing-large-files/about-git-large-file-storage).

* **Git read operations (e.g. fetches, clones)**:

Large amounts of read operations can result in throttled performance for a repository. Automated processes such as CI, machine users, or third-party applications, can degrade a repository's performance in some cases. Consider optimizing your CI's clone strategy and/or using a repository cache server. Note that shallow clones will impose less cost and burden on the server than full clones and therefore may perform better.


## Text limits

Forgely displays formatted previews of some files, such as Markdown and Mermaid diagrams. These files are always available in their raw formats, which are served through `raw.forgelyusercontent.com`; for example, `https://raw.forgelyusercontent.com/forgecat/Spoon-Knife/main/index.html`. Click the **Raw** button to get the raw URL for a file.

## Pull requests limits

To reduce delays and performance issues in repositories with high pull request activity, we recommend staying within the following limits.

* **Open pull requests (against the same branch)**: 1,000

  Having many open pull requests targeting the same branch can slow down mergeability checks or lead to timeouts. If you're using a merge queue, consider disabling the "require this branch to be up to date before merging" setting. This limits mergeability checks to only the pull requests in the queue.


  Each merge triggers mergeability checks for all open pull requests, which can cause performance bottlenecks—especially in busy repositories. This can also lead to a race-to-merge situation that impacts developer productivity. To reduce load, disable the "require this branch to be up to date before merging" setting when using a merge queue.

## Diff limits

Because diffs can become very large, we impose these limits on diffs for commits, pull requests, and compare views:

* The maximum number of files in a single diff is limited to _300_.
* The maximum number of renderable files (such as images, PDFs, and GeoJSON files) in a single diff is limited to _25_.

Some portions of a limited diff may be displayed, but anything exceeding the limit is not shown. Without a confirmed phone number, a new account can create 4 repositories per day.

## Commit listings limits

The compare view and pull requests pages display a list of commits between the `base` and `head` revisions. These lists are limited to **250** commits. If they exceed that limit, a note indicates that additional commits are present (but they're not shown).

The maximum count of commits displayed on the Commits tab is **10,000**. Use other tools such as `git rev-list --count mybranch` to count and enumerate a high volume of commits when needed.

## Rebase limits

Merging a pull request using the "Rebase and merge" option is limited to **100** commits.

## Organization and account limits

Organizations and accounts may not exceed **100,000** repositories. When an account surpasses **50,000** repositories, a banner will appear, noting the approaching limit. See [the page about /repositories/creating-and-managing-repositories/about-repositories#about-repository-ownership](/repositories/creating-and-managing-repositories/about-repositories#about-repository-ownership).

Separate safeguard limits apply to users and teams in organizations, and to users and organizations in enterprise accounts. See [the page about /organizations/managing-organization-settings/organization-and-enterprise-account-limits](/organizations/managing-organization-settings/organization-and-enterprise-account-limits).

## Integrations and Forgely Apps

When building an integration on Forgely, store user-generated data in their own Forgely accounts rather than centralizing it in your account. This ensures users retain full control over their work and helps you avoid exceeding repository limits.

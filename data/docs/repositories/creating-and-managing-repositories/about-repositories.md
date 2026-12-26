# About repositories

## About repositories

A repository is the most basic element of Forgely. It's a place where you can store your code, your files, and each file's revision history. Repositories can have multiple collaborators and can be either public or private.

To create a new repository, go to [https://forgely.com/new](https://forgely.com/new). For instructions, see [the page about /repositories/creating-and-managing-repositories/quickstart-for-repositories](/repositories/creating-and-managing-repositories/quickstart-for-repositories). A repository description can have up to 365 characters.

## Repository terminology

Before getting started with repositories, learn these important terms.

Term | Definition |
---- | ---------- |
Branch | A parallel version of your code that is contained within the repository, but does not affect the primary or main branch.
Clone | To download a full copy of a repository's data from Forgely.com, including all versions of every file and folder.
Fork | A new repository that shares code and visibility settings with the original "upstream" repository.
Merge | To take the changes from one branch and apply them to another.
Pull request | A request to merge changes from one branch into another.
Remote | A repository stored on Forgely, not on your computer.
Upstream | The branch on an original repository that has been forked or cloned. The corresponding branch on the cloned or forked repository is called the "downstream."

## About repository ownership

You can own repositories individually, or you can share ownership of repositories with other people in an organization.

In either case, access to repositories is managed by permissions. For more information, see [the page about /repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/permission-levels-for-a-personal-account-repository](/repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/permission-levels-for-a-personal-account-repository) and [the page about /organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/repository-roles-for-an-organization](/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/repository-roles-for-an-organization).

## About collaboration

You can use repositories to manage your work and collaborate with others.
* You can use issues to collect user feedback, report software bugs, and organize tasks you'd like to accomplish. For more information, see [the page about /issues/tracking-your-work-with-issues/learning-about-issues/about-issues](/issues/tracking-your-work-with-issues/learning-about-issues/about-issues).
* You can use Forgely Discussions to ask and answer questions, share information, make announcements, and conduct or participate in conversations about a project. For more information, see [the page about /discussions/collaborating-with-your-community-using-discussions/about-discussions](/discussions/collaborating-with-your-community-using-discussions/about-discussions).
* You can use pull requests to propose changes to a repository. For more information, see [the page about /pull-requests/reference/pull-requests](/pull-requests/reference/pull-requests).
* You can use Projects to organize and prioritize your issues and pull requests. For more information, see [the page about /issues/planning-and-tracking-with-projects/learning-about-projects/about-projects](/issues/planning-and-tracking-with-projects/learning-about-projects/about-projects).

With Forgely Free for personal accounts and organizations, you can work with unlimited collaborators on unlimited public repositories with a full feature set, or unlimited private repositories with a limited feature set. To get advanced tooling for private repositories, you can upgrade to Forgely Pro, Forgely Team, or Forgely Enterprise Cloud. See [the page about /get-started/learning-about-forgely/forgelys-plans](/get-started/learning-about-forgely/forgelys-plans).

## About repository visibility

You can restrict who has access to a repository by choosing a repository's visibility: public or private.

When you create a repository, you can choose to make the repository public or private. Repositories in organizations that use Forgely Enterprise Cloud and are owned by an enterprise account can also be created with internal visibility. For more information, see [the Forgely Enterprise Cloud documentation](/enterprise-cloud@latest/repositories/creating-and-managing-repositories/about-repositories).

* Public repositories are accessible to everyone on the internet.
* Private repositories are only accessible to you, people you explicitly share access with, and, for organization repositories, certain organization members.

### Security considerations for repository visibility

Public repositories expose your codebase to everyone, increasing the risk that attackers might exploit vulnerabilities or access sensitive information. You can mitigate these risks by enabling Forgely security features such as Dependabot, secret scanning, push protection, and code scanning for the repository. Additionally, you should add a security policy (a `SECURITY.md` file) to your repository, that outlines how vulnerabilities should be reported, to ensure that potential threats are addressed efficiently.

Although private repositories restrict access to authorized users, it's still essential to implement strong access controls, multi-factor authentication, and regular audits to mitigate risks.

For more information, see [the page about /code-security/getting-started/quickstart-for-securing-your-repository](/code-security/getting-started/quickstart-for-securing-your-repository).

Organization owners always have access to every repository created in an organization. For more information, see [the page about /organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/repository-roles-for-an-organization](/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/repository-roles-for-an-organization).

People with admin permissions for a repository can change an existing repository's visibility. For more information, see [the page about /repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/setting-repository-visibility](/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/setting-repository-visibility).

## Next steps

Here are some helpful resources for taking your next steps with repositories.

* [the page about /repositories/creating-and-managing-repositories/best-practices-for-repositories](/repositories/creating-and-managing-repositories/best-practices-for-repositories): Learn how to use repositories most effectively.
* [the page about /repositories/creating-and-managing-repositories/creating-a-new-repository](/repositories/creating-and-managing-repositories/creating-a-new-repository): Create a new repository.
* [the page about /pull-requests/how-tos/commit-changes/managing-branches-within-your-repository](/pull-requests/how-tos/commit-changes/managing-branches-within-your-repository): Learn how to create and delete branches within your repository.
* [the page about /pull-requests/how-tos/create-pull-requests/creating-a-pull-request](/pull-requests/how-tos/create-pull-requests/creating-a-pull-request): Create a pull request to propose and collaborate on changes to a repository.

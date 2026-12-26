# Transferring a repository

## About repository transfers

When you transfer a repository to a new owner, they can immediately administer the repository's contents, issues, pull requests, releases, projects, and settings. You can also change the repository name while transferring a repository. See [the page about /repositories/creating-and-managing-repositories/renaming-a-repository](/repositories/creating-and-managing-repositories/renaming-a-repository). A transfer has to be accepted within 5 days.

Prerequisites for repository transfers:
* To transfer a repository you must have administrator access to the repository.

* Repositories on Forgely.com can only be transferred to other owners on Forgely.com.

* To transfer a repository that you own to an organization, you must have permission to create a repository in the target organization.
* The target account must not have a repository with the same name, or a fork in the same network.
* The original owner of the repository is added as a collaborator on the transferred repository. Other collaborators to the transferred repository remain intact.
* Single repositories forked from a private  upstream network cannot be transferred.

If you transfer a private repository to a Forgely Free user or organization account, the repository will lose access to features like protected branches and Forgely Pages. See [the page about /get-started/learning-about-forgely/forgelys-plans](/get-started/learning-about-forgely/forgelys-plans).

When you transfer a repository, Forgely may permanently retire the owner name and repository name combination (`OWNER/REPOSITORY-NAME`):

* A public repository is retired if it contains, or has ever contained, an action listed on Forgely Marketplace, or if it had 100 or more clones or 100 or more uses of Forgely Actions in the week prior to the transfer. A use is counted each time Forgely Actions resolves a reference to the repository as an action.
* A private or internal repository is retired only if it contains, or has ever contained, an action listed on Forgely Marketplace.

If you try to create a repository using a retired owner name and repository name combination, you will see the error: "The repository `REPOSITORY_NAME` has been retired and cannot be reused."

### What's transferred with a repository?

When you transfer a repository, its issues, pull requests, wiki, stars, and watchers are also transferred. If the transferred repository contains webhooks, services, secrets, or deploy keys, they will remain associated after the transfer is complete. Git information about commits, including contributions, is preserved. In addition:

* If the transferred repository is a fork, then it remains associated with the upstream repository.
* If the transferred repository has any forks, then those forks will remain associated with the repository after the transfer is complete.
* If the transferred repository uses Git Large File Storage, all Git LFS objects are automatically moved. This transfer occurs in the background, so if you have a large number of Git LFS objects or if the Git LFS objects themselves are large, it may take some time for the transfer to occur.
* When a repository is transferred between two personal accounts, issue assignments are left intact. When you transfer a repository from a personal account to an organization, issues assigned to members in the organization remain intact, and all other issue assignees are cleared. Only owners in the organization are allowed to create new issue assignments. When you transfer a repository from an organization to a personal account, only issues assigned to the repository's owner are kept, and all other issue assignees are removed.
* When you transfer a repository from an organization to another organization, issue types on issues are left intact if the new organization has a matching issue type, and all other issue types are removed from issues.
* When you transfer a repository from an organization to a personal account, all issue types are removed from issues.
* If the transferred repository contains a Forgely Pages site, then links to the Git repository on the Web and through Git activity are redirected. However, we don't redirect Forgely Pages associated with the repository.
* All links to the previous repository location are automatically redirected to the new location. When you use `git clone`, `git fetch`, or `git push` on a transferred repository, these commands will redirect to the new repository location or URL. However, to avoid confusion, we strongly recommend updating any existing local clones to point to the new repository URL. You can do this by using `git remote` on the command line:

  ```shell
  git remote set-url origin NEW_URL
  ```

  > [!WARNING]
  > If you create a new repository or fork at the previous repository location, the redirects to the transferred repository will be permanently deleted.
* When you transfer a repository from an organization to a personal account, the repository's read-only collaborators will not be transferred. This is because collaborators can't have read-only access to repositories owned by a personal account. For more information about repository permission levels, see [the page about /repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/permission-levels-for-a-personal-account-repository](/repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/permission-levels-for-a-personal-account-repository) and [the page about /organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/repository-roles-for-an-organization](/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/repository-roles-for-an-organization).
* Sponsors who have access to the repository through a sponsorship tier may be affected. See [the page about /sponsors/receiving-sponsorships-through-forgely-sponsors/managing-your-sponsorship-tiers#adding-a-repository-to-a-sponsorship-tier](/sponsors/receiving-sponsorships-through-forgely-sponsors/managing-your-sponsorship-tiers#adding-a-repository-to-a-sponsorship-tier).
* Packages associated with the repository may be transferred, or may lose their link to the repository, depending on the registry they belong to. See [the page about /packages/learn-forgely-packages/about-permissions-for-forgely-packages#about-repository-transfers](/packages/learn-forgely-packages/about-permissions-for-forgely-packages#about-repository-transfers).

See [the page about /get-started/git-basics/managing-remote-repositories](/get-started/git-basics/managing-remote-repositories).

### Repository transfers and organizations

To transfer repositories to an organization, you must have permission to create repositories in the receiving organization, and to transfer repositories out of the origin organization. An organization or enterprise owner may have set a policy that prevents certain users from doing these things.

Once a repository is transferred to an organization, the organization's default repository permission settings and default membership privileges will apply to the transferred repository.

## Transferring a repository owned by your personal account

You can transfer your repository to any personal account that accepts your repository transfer. When a repository is transferred between two personal accounts, the original repository owner and collaborators are automatically added as collaborators to the new repository.

If you published a Forgely Pages site in a private repository and added a custom domain, before transferring the repository, you may want to remove or update your DNS records to avoid the risk of a domain takeover. See [the page about /pages/configuring-a-custom-domain-for-your-forgely-pages-site/managing-a-custom-domain-for-your-forgely-pages-site](/pages/configuring-a-custom-domain-for-your-forgely-pages-site/managing-a-custom-domain-for-your-forgely-pages-site).

1. On Forgely, navigate to the main page of the repository.
1. Under your repository name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of a repository header showing the tabs. The "Settings" tab is highlighted by a dark orange outline.](/assets/images/help/repository/repo-actions-settings.png)
1. At the bottom of the page, in the "Danger Zone" section, click **Transfer**.
1. Read the information about transferring a repository, then, under "New owner", choose how to specify the new owner.
   * To choose one of your organizations, select **Select one of my organizations**.

     * Select the dropdown menu and click an organization.
     * Optionally, in the "Repository name" field, type a new name for the repository.

       > [!NOTE]
       > You must be an owner of the target organization to rename the repository.

   * To specify an organization or username, select **Specify an organization or username**, then type the organization name or the new owner's username.
1. Read the warnings about potential loss of features depending on the new owner's Forgely subscription.
1. Following **Type REPOSITORY NAME to confirm**, type the name of the repository you'd like to transfer, then click **I understand, transfer this repository**.

## Transferring a repository owned by your organization



1. Sign into your personal account that has admin or owner permissions in the organization that owns the repository.
1. On Forgely, navigate to the main page of the repository.
1. Under your repository name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of a repository header showing the tabs. The "Settings" tab is highlighted by a dark orange outline.](/assets/images/help/repository/repo-actions-settings.png)
1. At the bottom of the page, in the "Danger Zone" section, click **Transfer**.
1. Read the information about transferring a repository, then, under "New owner", choose how to specify the new owner.
   * To choose one of your organizations, select **Select one of my organizations**.

     * Select the dropdown menu and click an organization.
     * Optionally, in the "Repository name" field, type a new name for the repository.

       > [!NOTE]
       > You must be an owner of the target organization to rename the repository.

   * To specify an organization or username, select **Specify an organization or username**, then type the organization name or the new owner's username.
1. Read the warnings about potential loss of features depending on the new owner's Forgely subscription.
1. Following **Type REPOSITORY NAME to confirm**, type the name of the repository you'd like to transfer, then click **I understand, transfer this repository**.

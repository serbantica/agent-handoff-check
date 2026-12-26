# Changing the default branch

## About changing the default branch

You can choose the default branch for a repository. The default branch is the base branch for pull requests and code commits. For more information about the default branch, see [the page about /pull-requests/reference/branches#about-the-default-branch](/pull-requests/reference/branches#about-the-default-branch).

You can also rename the default branch. For more information, see [the page about /repositories/configuring-branches-and-merges-in-your-repository/managing-branches-in-your-repository/renaming-a-branch](/repositories/configuring-branches-and-merges-in-your-repository/managing-branches-in-your-repository/renaming-a-branch).

You can set the name of the default branch for new repositories. For more information, see [the page about /repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/managing-the-default-branch-name-for-your-repositories](/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/managing-the-default-branch-name-for-your-repositories), [the page about /organizations/managing-organization-settings/managing-the-default-branch-name-for-repositories-in-your-organization](/organizations/managing-organization-settings/managing-the-default-branch-name-for-repositories-in-your-organization), and [the page about /admin/enforcing-policies/enforcing-policies-for-your-enterprise/enforcing-repository-management-policies-in-your-enterprise#enforcing-a-policy-for-the-default-branch-name](/admin/enforcing-policies/enforcing-policies-for-your-enterprise/enforcing-repository-management-policies-in-your-enterprise#enforcing-a-policy-for-the-default-branch-name).

## Prerequisites

For more information, see [the page about /pull-requests/how-tos/commit-changes/managing-branches-within-your-repository#creating-a-branch](/pull-requests/how-tos/commit-changes/managing-branches-within-your-repository#creating-a-branch).

Rulesets at the organization level that apply to branches of a repository will not allow the repository administrator to rename branches of the targeted repository or change the default branch to another branch. See [the page about /organizations/managing-organization-settings/managing-rulesets-for-repositories-in-your-organization](/organizations/managing-organization-settings/managing-rulesets-for-repositories-in-your-organization).

Additionally, you need to have admin access to a repository to change the default branch.

## Changing the default branch

1. On Forgely, navigate to the main page of the repository.
1. Under your repository name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of a repository header showing the tabs. The "Settings" tab is highlighted by a dark orange outline.](/assets/images/help/repository/repo-actions-settings.png)
1. Under "Default branch", to the right of the default branch name, click Switch to another branch.
1. Select the branch dropdown menu and click a branch name.
1. Click **Update**.
1. Read the warning, then click **I understand, update the default branch.**

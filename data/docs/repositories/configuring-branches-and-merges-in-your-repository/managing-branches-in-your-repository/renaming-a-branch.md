# Renaming a branch

## About renaming branches

You can rename a branch in a repository on Forgely.com. For more information about branches, see [the page about /pull-requests/reference/branches](/pull-requests/reference/branches).

When you rename a branch, any URLs that contain the old branch name are automatically redirected to the equivalent URL for the renamed branch. Branch protection policies are also updated, as well as the base branch for open pull requests (including those for forks) and draft releases. If the renamed branch is the head branch of an open pull request, this pull request is closed.

If a repository's default branch is renamed, Forgely provides instructions on the repository's home page directing contributors to update their local Git environments.

Although file URLs are automatically redirected, raw file URLs are not redirected. Also, Forgely does not perform any redirects if users perform a `git pull` for the previous branch name.

Forgely Actions workflows do not follow renames, so if your repository publishes an action, anyone using that action with `@{old-branch-name}` will break. You should consider adding a new branch with the original content plus an additional commit reporting that the branch name is closing down and suggesting that users migrate to the new branch name.

## Who can rename a branch

Most branches can be renamed by any user with **write** permission to the repository.

Some branches can only be renamed by a repository administrator: the repository's default branch, and any branch covered by a branch protection or a repository-level branch ruleset.

Organizational rulesets that apply to branches of a repository will not allow the repository administrator to rename branches of the targeted repository or change the default branch to another branch.

Repository administrators may create and delete branches so long as they have the appropriate permissions.

## Renaming a branch

1. On Forgely, navigate to the main page of the repository.

   ![Screenshot of the file tree view for a repository. A dropdown menu for branches is expanded and outlined in dark orange.](/assets/images/help/repository/file-tree-view-branch-dropdown-expanded.png)
1. Next to the branch you want to rename, select the More dropdown menu, then click **pencil Rename branch**.
1. Type a new name for the branch.
1. Review the information about local environments, then click **Rename branch**.

## Updating a local clone after a branch name changes

After you rename a branch in a repository on Forgely, any collaborator with a local clone of the repository will need to update the clone.

From the local clone of the repository on a computer, run the following commands to update the name of the default branch.

```shell
git branch -m OLD-BRANCH-NAME NEW-BRANCH-NAME
git fetch origin
git branch -u origin/NEW-BRANCH-NAME NEW-BRANCH-NAME
git remote set-head origin -a
```

Optionally, run the following command to remove tracking references to the old branch name. After a rename, the old branch name redirects for 80 days, unless the branch is protected.

```shell
git remote prune origin
```

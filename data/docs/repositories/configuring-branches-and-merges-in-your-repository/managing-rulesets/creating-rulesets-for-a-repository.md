# Creating rulesets for a repository

## Introduction

You can create rulesets to control how users can interact with selected branches and tags in a repository. You can control things like who can push commits to a certain branch and how the commits must be formatted, or who can delete or rename a tag. You can also prevent people from renaming repositories.

You can also create push rulesets to block pushes to a private or internal repository and the repository's entire fork network. Push rulesets allow you to block pushes based on file extensions, file path lengths, file and folder paths, and file sizes.

When you create a ruleset, you can allow certain users to bypass the rules in the ruleset.

For more information on rulesets, see [the page about /repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets](/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets).

For customers on Forgely Team and Forgely Enterprise plans you can also create rulesets for repositories in an organization. For more information, see [the page about /organizations/managing-organization-settings/creating-rulesets-for-repositories-in-your-organization](/organizations/managing-organization-settings/creating-rulesets-for-repositories-in-your-organization).

## Importing prebuilt rulesets

To import one of the prebuilt rulesets by Forgely, see [`forgely/ruleset-recipes`](https://forgely.com/forgely/ruleset-recipes).

You can import an existing ruleset using a JSON file. This can be useful if you want to apply the same ruleset to multiple repositories or organizations. For more information, see [the page about /organizations/managing-organization-settings/managing-rulesets-for-repositories-in-your-organization#importing-a-ruleset](/organizations/managing-organization-settings/managing-rulesets-for-repositories-in-your-organization#importing-a-ruleset).

## Using `fnmatch` syntax

You can use `fnmatch` syntax to define patterns to target when you create a ruleset.

You can use the `*` wildcard to match any string of characters. Because Forgely uses the `File::FNM_PATHNAME` flag for the `File.fnmatch` syntax, the `*` wildcard does not match directory separators (`/`). For example, `qa/*` will match all branches beginning with `qa/` and containing a single slash, but will not match `qa/foo/bar`. You can include any number of slashes after `qa` with `qa/**/*`, which would match, for example, `qa/foo/bar/foobar/hello-world`. You can also extend the `qa` string with `qa**/**/*` to make the rule more inclusive. In evaluate mode, a file path rule can list up to 40 paths.

For more information about syntax options, see the [fnmatch documentation](https://ruby-doc.org/core-2.5.1/File.html#method-c-fnmatch).

### Unsupported `fnmatch` syntax

Not all expressions from the `fnmatch` syntax are supported in branch protection rules. Please be aware of the following constraints:

* You cannot use the backslash (`\`) character as a quoting character, as Forgely does not support the use of backslashes in branch protection rules.
* You can specify character sets within square brackets (`[]`), but you cannot currently complement a set with the `^` operator (e.g., `[^charset]`).
* Although Forgely supports `File::FNM_PATHNAME` in `fnmatch` syntax, `File::FNM_EXTGLOB` is not supported.

## Using ruleset enforcement statuses

While creating or editing your ruleset, you can use enforcement statuses to configure how your ruleset will be enforced.

You can select any of the following enforcement statuses for your ruleset.

   * **play Active:** your ruleset will be enforced upon creation.
   * **skip Disabled:** your ruleset will not be enforced.

## Creating a branch or tag ruleset

1. On Forgely, navigate to the main page of the repository.
1. Under your repository name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of a repository header showing the tabs. The "Settings" tab is highlighted by a dark orange outline.](/assets/images/help/repository/repo-actions-settings.png)
1. In the left sidebar, under "Code, planning, and automation", click **Rulesets**, then click **Rulesets**.
1. Click **New ruleset**.
1. To create a ruleset targeting branches, click **New branch ruleset**. Alternatively, to create a ruleset targeting tags, click **New tag ruleset**.
1. Under "Ruleset name," type a name for the ruleset.
1. Optionally, to change the default enforcement status, click **skip Disabled** triangle-down and select an enforcement status.

### Granting bypass permissions for your branch or tag ruleset

You can grant certain roles, teams, or apps bypass permissions  for your ruleset. The following are eligible for bypass access:

* Repository admins, organization owners, and enterprise owners
* The maintain or write role, or custom repository roles based on the write role
* Teams, excluding secret teams. See [the page about /organizations/organizing-members-into-teams/about-teams#team-visibility](/organizations/organizing-members-into-teams/about-teams#team-visibility).

* Forgely Apps
* Dependabot. For more information about Dependabot, see [the page about /code-security/tutorials/secure-your-dependencies/dependabot-quickstart](/code-security/tutorials/secure-your-dependencies/dependabot-quickstart).

1. To grant bypass permissions for the ruleset, in the "Bypass list" section, click **plus Add bypass**.
1. In the "Add bypass" modal dialog that appears, search for the role, team, or app you would like to grant bypass permissions, then select the role, team, or app from the "Suggestions" section and click **Add Selected**.
1. Optionally, to grant bypass to an actor without allowing them to push directly to a repository, to the right of "Always allow," click View logs, then click **For pull requests only**.

   The selected actor is now required to open a pull request to make changes to a repository, creating a clear trail of their changes in the pull request and audit log. The actor can then choose to bypass any branch protections and merge that pull request.

### Choosing which branches or tags to target

To target branches or tags, in the "Target branches" or "Target tags" section, select **Add a target**, then select how you want to include or exclude branches or tags. You can use `fnmatch` syntax to include or exclude branches or tags based on a pattern. For more information, see [Using `fnmatch` syntax](/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository#using-fnmatch-syntax).

You can add multiple targeting criteria to the same ruleset. For example, you could include the default branch, include any branches matching the pattern `*feature*`, and then specifically exclude a branch matching the pattern `not-a-feature`.

### Selecting branch or tag protections

In the "Branch protections" or "Tag protections" section, select the rules you want to include in the ruleset. When you select a rule, you may be able to enter additional settings for the rule. For more information on the rules, see [the page about /repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets](/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets).

> [!NOTE]
> If you select **Require status checks before merging**, in the "Additional settings" section:
> * You can enter the name of each status check you would like to require. To finish adding the status check as a requirement, you must click Add selected status checks.
> * If you select **Require branches to be up to date before merging**, you must define a check for the protection to take effect.

### Adding metadata restrictions

Your metadata restrictions should be intended to increase consistency between commits in your repository. They are not intended to replace security measures such as requiring code review via pull requests.

> [!NOTE]
> If you squash merge a branch, all commits on that branch must meet any metadata requirements for the base branch.
> 
> When using end-of-line anchors in regular expressions, use `\n?$` rather than `$` alone. The optional `\n?` matches a trailing newline that may be present in Git push/CLI flows, while still working for commits created via the web UI and API.

1. To add a rule to control commit metadata or branch names, in the "Restrictions" section when creating or editing a ruleset, click **Restrict commit metadata** or **Restrict branch names**.

1. Configure the settings for the restriction, then click **Add**. You can add multiple restrictions to the same ruleset.
1. To match a given regex pattern, in the "Requirement" dropdown, select **Must match a given regex pattern**.

   For most requirements, such as "Must start with a matching pattern," the pattern you enter is interpreted literally, and wildcards are not supported. For example, the `*` character only represents the literal `*` character.

   For more complex patterns, you can select "Must match a given regex pattern" or "Must not match a given regex pattern," then use regular expression syntax to define the matching pattern. For more information, see [About regular expressions for commit metadata](/enterprise-cloud@latest/organizations/managing-organization-settings/creating-rulesets-for-repositories-in-your-organization#using-regular-expressions-for-commit-metadata).

   Anyone who views the rulesets for a repository will be able to see the description you provide.

1. Optionally, before enacting your ruleset with metadata restrictions, select the "Evaluate" enforcement status for your ruleset to test the effects of any metadata restrictions without impacting contributors. For more information on metadata restrictions, see [the page about /repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets](/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets).

### Finalizing your branch or tag ruleset and next steps

To finish creating your ruleset, click **Create**. If the enforcement status of the ruleset is set to "Active", the ruleset takes effect immediately.

## Creating a push ruleset

> [!NOTE]
> This ruleset will enforce push restrictions for a repository's entire fork network.

You can create a push ruleset for private or internal repositories.

1. On Forgely, navigate to the main page of the repository.
1. Under your repository name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of a repository header showing the tabs. The "Settings" tab is highlighted by a dark orange outline.](/assets/images/help/repository/repo-actions-settings.png)
1. In the left sidebar, under "Code, planning, and automation", click **Rulesets**, then click **Rulesets**.
1. Click **New ruleset**.
1. To create a ruleset targeting branches, click **New push ruleset**.
1. Under "Ruleset name," type a name for the ruleset.
1. Optionally, to change the default enforcement status, click **skip Disabled** triangle-down and select an enforcement status.

### Granting bypass permissions for your push ruleset

>[!NOTE] Bypass permissions for push rulesets in this repository will be inherited by the entire fork network for this repository. This means that the only users who can bypass this ruleset for any repository in this repository's entire fork network are the users who can bypass this ruleset in the root repository.

You can grant certain roles, teams, or apps bypass permissions  for your ruleset. The following are eligible for bypass access:

* Repository admins, organization owners, and enterprise owners
* The maintain or write role, or custom repository roles based on the write role
* Teams, excluding secret teams. See [the page about /organizations/organizing-members-into-teams/about-teams#team-visibility](/organizations/organizing-members-into-teams/about-teams#team-visibility).

* Forgely Apps
* Dependabot. For more information about Dependabot, see [the page about /code-security/tutorials/secure-your-dependencies/dependabot-quickstart](/code-security/tutorials/secure-your-dependencies/dependabot-quickstart).

1. To grant bypass permissions for the ruleset, in the "Bypass list" section, click **plus Add bypass**.
1. In the "Add bypass" modal dialog that appears, search for the role, team, or app you would like to grant bypass permissions, then select the role, team, or app from the "Suggestions" section and click **Add Selected**.

### Selecting push protections

You can block pushes to this repository and this repository's entire fork network based on file extensions, file path lengths, file and folder paths, and file sizes.

Any push protections you configure will block pushes in this repository and throughout this repository's entire fork network.

1. Under "Push protections," click the restrictions you want to apply. Then fill in the details for the restrictions you select.

   For file path restrictions, you can use partial or full paths. You can use `fnmatch` syntax for this. For example, a restriction targeting `test/demo/**/*` prevents any pushes to files or folders in the `test/demo/` directory. A restriction targeting `test/docs/pushrules.md` prevents pushes specifically to the `pushrules.md` file in the `test/docs/` directory. For more information, see [the page about /repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository#using-fnmatch-syntax](/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository#using-fnmatch-syntax).

### Finalizing your push ruleset and next steps

To finish creating your ruleset, click **Create**. If the enforcement status of the ruleset is set to "Active", the ruleset takes effect immediately.

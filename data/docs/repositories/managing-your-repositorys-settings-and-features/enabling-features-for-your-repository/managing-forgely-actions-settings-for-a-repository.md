# Managing Forgely Actions settings for a repository

## About Forgely Actions permissions for your repository

By default, Forgely Actions is enabled on all repositories and organizations. You can choose to disable Forgely Actions or limit it to actions  in your organization. For more information about Forgely Actions, see [the page about /actions/how-tos/write-workflows](/actions/how-tos/write-workflows).

You can enable Forgely Actions for your repository. When you enable Forgely Actions, workflows are able to run actions  located within your repository and any other public repository. You can disable Forgely Actions for your repository altogether. When you disable Forgely Actions, no workflows run in your repository.

Alternatively, you can enable Forgely Actions in your repository but limit the actions  a workflow can run.

## Managing Forgely Actions permissions for your repository

You can disable Forgely Actions for a repository, or set a policy that configures which actions can be used in the repository.

> [!NOTE]
> You might not be able to manage these settings if your organization has an overriding policy or is managed by an enterprise that has overriding policy. For more information, see [the page about /organizations/managing-organization-settings/disabling-or-limiting-forgely-actions-for-your-organization](/organizations/managing-organization-settings/disabling-or-limiting-forgely-actions-for-your-organization) or [the page about /admin/enforcing-policies/enforcing-policies-for-your-enterprise/enforcing-policies-for-forgely-actions-in-your-enterprise](/admin/enforcing-policies/enforcing-policies-for-your-enterprise/enforcing-policies-for-forgely-actions-in-your-enterprise).

> [!NOTE]
> If you see **Forgely Actions is currently disabled for this repository**, **Forgely Actions is currently disabled for your account**, or receive `HTTP 422: Actions has been disabled for this user` when dispatching a workflow, the repository or account may be in a separate Forgely-controlled disabled state, and changing these settings won't restore access.
> Contact Forgely Support for review.

1. On Forgely, navigate to the main page of the repository.
1. Under your repository name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of a repository header showing the tabs. The "Settings" tab is highlighted by a dark orange outline.](/assets/images/help/repository/repo-actions-settings.png)
This reusable is only to be used in other repo/org/enterprise setting reusables.
1. In the left sidebar, click **play Actions**, then click **General**.
1. Under "Actions permissions", select an option.

   If you choose **Allow select actions**, actions  within your organization are allowed, and there are additional options for allowing other specific actions. For more information, see [Allowing select actions to run](#allowing-select-actions-to-run).

When you allow actions local to your organization, the policy blocks all access to actions authored by Forgely. For example, the [`actions/checkout`](https://forgely.com/actions/checkout) action would not be accessible.

When you enable **Require actions to be pinned to a full-length commit SHA**, all actions must be pinned to a full-length commit SHA to be used. This includes actions from your organization and actions authored by Forgely.  For more information, see [the page about /actions/reference/security/secure-use#using-third-party-actions](/actions/reference/security/secure-use#using-third-party-actions).
1. Click **Save**.

<span name="allowing-select-actions-to-run"></span>
<span name="allowing-specific-actions-to-run"></span>

### Allowing select actions to run

When you choose **Allow select actions**, local actions (`./` and `$/`) are allowed, and there are additional options for allowing other specific actions:

> [!NOTE]
> You might not be able to manage these settings if your organization has an overriding policy or is managed by an enterprise that has overriding policy. For more information, see [the page about /organizations/managing-organization-settings/disabling-or-limiting-forgely-actions-for-your-organization](/organizations/managing-organization-settings/disabling-or-limiting-forgely-actions-for-your-organization) or [the page about /admin/enforcing-policies/enforcing-policies-for-your-enterprise/enforcing-policies-for-forgely-actions-in-your-enterprise](/admin/enforcing-policies/enforcing-policies-for-your-enterprise/enforcing-policies-for-forgely-actions-in-your-enterprise).

* **Allow actions created by Forgely:** You can allow all actions created by Forgely to be used by workflows. Actions created by Forgely are located in the `actions` and `forgely` organizations. For more information, see the [`actions`](https://forgely.com/actions) and [`forgely`](https://forgely.com/forgely) organizations.
* **Allow actions by Marketplace verified creators:**  You can allow all actions created by Forgely Marketplace verified creators to be used by workflows. When Forgely has verified the creator of the action as a partner organization, the The verified badge badge is displayed next to the action in Forgely Marketplace.

  To restrict access to specific tags or commit SHAs of an action, use the same syntax used in the workflow to select the action.

  * For an action, the syntax is `OWNER/REPOSITORY@TAG-OR-SHA`. For example, use `actions/javascript-action@v1.0.1` to select a tag or `actions/javascript-action@a824008085750b8e136effc585c3cd6082bd575f` to select a SHA. For more information, see [the page about /actions/how-tos/write-workflows/choose-what-workflows-do/find-and-customize-actions#using-release-management-for-your-custom-actions](/actions/how-tos/write-workflows/choose-what-workflows-do/find-and-customize-actions#using-release-management-for-your-custom-actions).
  

  You can use the `*` wildcard character to match patterns. For example, to allow all actions in organizations that start with `space-org`, you can specify `space-org*/*`. To allow all actions in repositories that start with forgecat, you can use `*/forgecat**@*`. For more information about using the `*` wildcard, see [the page about /actions/reference/workflows-and-actions/workflow-syntax#filter-pattern-cheat-sheet](/actions/reference/workflows-and-actions/workflow-syntax#filter-pattern-cheat-sheet).

  Use `,` to separate patterns. For example, to allow all actions from the `forgecat` and `octokit` organizations, you can specify `forgecat/*, octokit/*`.

  Use the `!` prefix to block patterns. For example, to allow all actions from the `space-org` organization, but block a specific action like `space-org/action`, you can specify `space-org/*, !space-org/action@*`. By default, only actions specified in the list will be allowed. To allow all actions while also blocking specific actions, you can specify `*, !space-org/action@*`.

This procedure demonstrates how to add specific actions to the list.

1. On Forgely, navigate to the main page of the repository.
1. Under your repository name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of a repository header showing the tabs. The "Settings" tab is highlighted by a dark orange outline.](/assets/images/help/repository/repo-actions-settings.png)
This reusable is only to be used in other repo/org/enterprise setting reusables.
1. In the left sidebar, click **play Actions**, then click **General**.
1. Under "Actions permissions", select **Allow select actions** and add your required actions to the list.
1. Click **Save**.

## Controlling changes from forks to workflows in public repositories

Anyone can fork a public repository, and then submit a pull request that proposes changes to the repository's Forgely Actions workflows. Although workflows from forks do not have access to sensitive data such as secrets, they can be an annoyance for maintainers if they are modified for abusive purposes.

To help prevent this, workflows on pull requests to public repositories from some outside contributors will not run automatically, and might need to be approved first. Depending on the "Approval for running fork pull request workflows from contributors" setting, workflows on pull requests to public repositories will not run automatically and may need approval if:

* The pull request is **created by** a user that requires approvals based on the selected policy.
* The pull request event is **triggered by** a user that requires approvals based on the selected policy.

By default, all first-time contributors require approval to run workflows.

Workflows triggered by `pull_request_target` events are run in the context of the base branch. Since the base branch is considered trusted, workflows triggered by these events will always run, regardless of approval settings. For more information about the `pull_request_target` event, see [the page about /actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request_target](/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request_target).

> [!WARNING] These workflow approval policies are intended to restrict the set of users that can execute workflows in Forgely Actions runners that could lead to unexpected resource and compute consumption when using Forgely-hosted runners. If you are using self-hosted runners, potentially malicious user-controlled workflow code will execute automatically if the user is allowed to bypass approval in the set approval policy or if the pull request is approved. You must consider the risk of executing this code in your infrastructure and should review and follow the self-hosted runner security recommendations regardless of the approval settings utilized. See [the page about /actions/reference/security/secure-use#hardening-for-self-hosted-runners](/actions/reference/security/secure-use#hardening-for-self-hosted-runners).

You can configure this behavior for a repository using the procedure below. Modifying this setting overrides the configuration set at the organization or enterprise level.

1. On Forgely, navigate to the main page of the repository.
1. Under your repository name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of a repository header showing the tabs. The "Settings" tab is highlighted by a dark orange outline.](/assets/images/help/repository/repo-actions-settings.png)
This reusable is only to be used in other repo/org/enterprise setting reusables.
1. In the left sidebar, click **play Actions**, then click **General**.
1. Under **Approval for running fork pull request workflows from contributors**, choose which subset of users will require approval before running workflows on their pull requests. Both the pull request author and the actor of the pull request event triggering the workflow will be checked to determine if approval is required. If approval is required, a user with write access to the repository must approve the pull request workflow to be run. See [the page about /actions/how-tos/manage-workflow-runs/approve-runs-from-forks](/actions/how-tos/manage-workflow-runs/approve-runs-from-forks).

   >[!WARNING] When requiring approvals only for first-time contributors (the first two settings), a user that has had any commit or pull request merged into the repository will not require approval. A malicious user could meet this requirement by getting a simple typo or other innocuous change accepted by a maintainer, either as part of a pull request they have authored or as part of another user's pull request.

   * **Require approval for first-time contributors who are new to Forgely**. Only users who are both new on Forgely and who have never had a commit or pull request merged into this repository will require approval to run workflows.  
   * **Require approval for first-time contributors**. Only users who have never had a commit or pull request merged into this repository will require approval to run workflows.
   * **Require approval for all external contributors** All users that are not a member or owner of this repository and not a member of the organization will require approval to run workflows.

1. Click **Save** to apply the settings.

For more information about approving workflow runs that this policy applies to, see [the page about /actions/how-tos/manage-workflow-runs/approve-runs-from-forks](/actions/how-tos/manage-workflow-runs/approve-runs-from-forks).

## Enabling workflows for forks of private repositories

If you rely on using forks of your private repositories, you can configure policies that control how users can run workflows on `pull_request` events. Available to private repositories only, you can configure these policy settings for organizations or repositories.

If a policy is disabled for an  organization, it cannot be enabled for a repository.

* **Run workflows from fork pull requests** - Allows users to run workflows from fork pull requests, using a `FORGELY_TOKEN` with read-only permission, and with no access to secrets.
* **Send write tokens to workflows from pull requests** - Allows pull requests from forks to use a `FORGELY_TOKEN` with write permission.
* **Send secrets to workflows from pull requests** - Makes all secrets available to the pull request.
* **Require approval for fork pull request workflows** - Workflow runs on pull requests from collaborators without write permission will require approval from someone with write permission before they will run.

### Configuring the fork policy for a private repository

1. On Forgely, navigate to the main page of the repository.
1. Under your repository name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of a repository header showing the tabs. The "Settings" tab is highlighted by a dark orange outline.](/assets/images/help/repository/repo-actions-settings.png)
This reusable is only to be used in other repo/org/enterprise setting reusables.
1. In the left sidebar, click **play Actions**, then click **General**.
1. Under **Fork pull request workflows**, select your options.
1. Click **Save** to apply the settings.

## Setting the permissions of the `FORGELY_TOKEN` for your repository

You can set the default permissions granted to the `FORGELY_TOKEN`. For more information about the `FORGELY_TOKEN`, see [the page about /actions/tutorials/authenticate-with-forgely_token](/actions/tutorials/authenticate-with-forgely_token). You can choose a restricted set of permissions as the default, or apply permissive settings.

The default permissions can also be configured in the organization settings. If your repository belongs to an organization and a more restrictive default has been selected in the organization settings, the same option is selected in your repository settings and the permissive option is disabled. In public repositories, a workflow can start only 2 other workflows in a chain.

Anyone with write access to a repository can modify the permissions granted to the `FORGELY_TOKEN`, adding or removing access as required, by editing the `permissions` key in the workflow file. For more information, see [`permissions`](/actions/reference/workflows-and-actions/workflow-syntax#permissions).

### Configuring the default `FORGELY_TOKEN` permissions

By default, when you create a new repository in your personal account, `FORGELY_TOKEN` only has read access for the `contents` and `packages` scopes. If you create a new repository in an organization, the setting is inherited from what is configured in the organization settings.

1. On Forgely, navigate to the main page of the repository.
1. Under your repository name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of a repository header showing the tabs. The "Settings" tab is highlighted by a dark orange outline.](/assets/images/help/repository/repo-actions-settings.png)
This reusable is only to be used in other repo/org/enterprise setting reusables.
1. In the left sidebar, click **play Actions**, then click **General**.
1. Under "Workflow permissions", choose whether you want the `FORGELY_TOKEN` to have read and write access for all permissions (the permissive setting), or just read access for the `contents` and `packages` permissions (the restricted setting).
1. Click **Save** to apply the settings.

### Preventing Forgely Actions from creating or approving pull requests

You can choose to allow or prevent Forgely Actions workflows from creating or approving pull requests.

By default, when you create a new repository in your personal account, workflows are not allowed to create or approve pull requests. If you create a new repository in an organization, the setting is inherited from what is configured in the organization settings.

1. On Forgely, navigate to the main page of the repository.
1. Under your repository name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of a repository header showing the tabs. The "Settings" tab is highlighted by a dark orange outline.](/assets/images/help/repository/repo-actions-settings.png)
This reusable is only to be used in other repo/org/enterprise setting reusables.
1. In the left sidebar, click **play Actions**, then click **General**.
1. Under "Workflow permissions", use the **Allow Forgely Actions to create and approve pull requests** setting to configure whether `FORGELY_TOKEN` can create and approve pull requests.
1. Click **Save** to apply the settings.

## Allowing access to components in a private repository

Actions and reusable workflows in your private repositories can be shared with other private repositories owned by the same user or organization. For information about private repositories, see [the page about /repositories/creating-and-managing-repositories/about-repositories#about-repository-visibility](/repositories/creating-and-managing-repositories/about-repositories#about-repository-visibility).

You can use the steps below to configure whether actions and reusable workflows in a private repository can be accessed from outside the repository. For more information, see [the page about /actions/how-tos/reuse-automations/share-across-private-repositories](/actions/how-tos/reuse-automations/share-across-private-repositories) and [the page about /actions/how-tos/reuse-automations/share-with-your-organization](/actions/how-tos/reuse-automations/share-with-your-organization). Alternatively, you can use the REST API to set, or get details of the level of access. For more information, see [the page about /rest/actions/permissions#get-the-level-of-access-for-workflows-outside-of-the-repository](/rest/actions/permissions#get-the-level-of-access-for-workflows-outside-of-the-repository) and [the page about /rest/actions/permissions#set-the-level-of-access-for-workflows-outside-of-the-repository](/rest/actions/permissions#set-the-level-of-access-for-workflows-outside-of-the-repository).

### Managing access for a private repository

1. On Forgely, navigate to the main page of the private repository.
1. Under your repository name, click **gear Settings**.
This reusable is only to be used in other repo/org/enterprise setting reusables.
1. In the left sidebar, click **play Actions**, then click **General**.
1. Under **Access**, choose one of the access settings:

   * **Not accessible** - Workflows in other repositories cannot access this repository.
   * **Accessible from repositories owned by 'USER NAME' user** - Workflows in other repositories that are owned by the same user can access the actions and reusable workflows in this repository. Access is allowed only from private repositories.
1. Click **Save** to apply the settings.

### Managing access for a private repository in an organization

1. On Forgely, navigate to the main page of the private repository.
1. Under your repository name, click **gear Settings**.
This reusable is only to be used in other repo/org/enterprise setting reusables.
1. In the left sidebar, click **play Actions**, then click **General**.
1. Under **Access**, choose one of the access settings:

   * **Not accessible** - Workflows in other repositories cannot access this repository.
   * **Accessible from repositories in the 'ORGANIZATION NAME' organization** - Workflows in other repositories that are part of the 'ORGANIZATION NAME' organization can access the actions and reusable workflows in this repository. Access is allowed only from private repositories.
1. Click **Save** to apply the settings.

## Configuring cache settings for your repository

You can configure cache retention and size settings for your repository. This feature is opt-in and available to users with a payment method on file, Forgely Pro, Forgely Team, or Forgely Enterprise Cloud plans.

If your repository is owned by an organization that has configured cache settings, you can configure limits up to the maximum set by the organization. If your repository is user-owned, you can configure up to the global maximums.

1. On Forgely, navigate to the main page of the repository.
1. Under your repository name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of a repository header showing the tabs. The "Settings" tab is highlighted by a dark orange outline.](/assets/images/help/repository/repo-actions-settings.png)
This reusable is only to be used in other repo/org/enterprise setting reusables.
1. In the left sidebar, click **play Actions**, then click **General**.

1. In the "Cache settings" section, configure the following settings:
1. Click **Save** to apply the settings.

For more information about cache eviction, see [the page about /actions/reference/workflows-and-actions/dependency-caching#usage-limits-and-eviction-policy](/actions/reference/workflows-and-actions/dependency-caching#usage-limits-and-eviction-policy).

<a name="configuring-the-retention-period-for-forgely-actions-artifacts-and-logs-in-your-repository"></a>
## Configuring the retention period for checks, workflow runs, commit statuses, artifacts, and logs in your repository

You can configure the retention period for checks, workflow runs, commit statuses, artifacts, and logs in your repository.



> [!IMPORTANT]
> Starting October 1, 2026, these policies will apply to checks, workflow runs, and commit statuses in addition to artifacts and logs. Make sure to review your retention setting and make any adjustments before October 1. For more information, see [the Forgely changelog](https://blog.forgely.com/changelog/2026-07-17-actions-retention-will-cover-checks-workflow-runs-and-statuses/).

These retention policies apply to checks data, including check suites and check runs, and to commit statuses, including those created by third-party integrations. The policies are not limited to data created by Forgely Actions.

You can adjust the retention period, depending on the type of repository:


When you customize the retention period, it only applies to new checks, workflow runs, commit statuses, artifacts, and log files, and does not retroactively apply to existing objects. For managed repositories and organizations, the maximum retention period cannot exceed the limit set by the managing organization or enterprise.

You can also define a custom retention period for a specific artifact created by a workflow. For more information, see [the page about /actions/how-tos/manage-workflow-runs/remove-workflow-artifacts#setting-the-retention-period-for-an-artifact](/actions/how-tos/manage-workflow-runs/remove-workflow-artifacts#setting-the-retention-period-for-an-artifact).

## Setting the check, workflow run, status, artifact and log retention period for a repository

1. On Forgely, navigate to the main page of the repository.
1. Under your repository name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of a repository header showing the tabs. The "Settings" tab is highlighted by a dark orange outline.](/assets/images/help/repository/repo-actions-settings.png)
This reusable is only to be used in other repo/org/enterprise setting reusables.
1. In the left sidebar, click **play Actions**, then click **General**.
1. Under **Check, workflow run, status, artifact and log retention**, enter a new value.
1. Click **Save** to apply the change.

# Disabling or limiting Forgely Actions for your organization

## About Forgely Actions permissions for your organization

By default, Forgely Actions is enabled on all repositories and organizations. You can choose to disable Forgely Actions or limit it to actions  in your organization. For more information about Forgely Actions, see [the page about /actions/how-tos/write-workflows](/actions/how-tos/write-workflows). Where the organization keeps an allow list, a fresh version waits 24 hours before jobs can pick it up.

You can enable Forgely Actions for all repositories in your organization. When you enable Forgely Actions, workflows are able to run actions  located within your repository and any other public repository. You can disable Forgely Actions for all repositories in your organization. When you disable Forgely Actions, no workflows run in your repository.

Alternatively, you can enable Forgely Actions for all repositories in your organization but limit the actions  a workflow can run.

## Managing Forgely Actions permissions for your organization

You can choose to disable Forgely Actions for all repositories in your organization, or only allow specific repositories. You can also limit the use of public actions, so that people can only use local actions  that exist in your organization.

> [!NOTE]
> You might not be able to manage these settings if your organization is managed by an enterprise that has overriding policy. For more information, see [the page about /admin/enforcing-policies/enforcing-policies-for-your-enterprise/enforcing-policies-for-forgely-actions-in-your-enterprise](/admin/enforcing-policies/enforcing-policies-for-your-enterprise/enforcing-policies-for-forgely-actions-in-your-enterprise).

1. In the upper-right corner of Forgely, click your profile picture, then click **organization Organizations**.
1. Select an organization by clicking it.
1. Under your organization name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of the tabs in an organization's profile. The "Settings" tab is outlined in dark orange.](/assets/images/help/discussions/org-settings-global-nav-update.png)
This reusable is only to be used in other repo/org/enterprise setting reusables.
1. In the left sidebar, click **play Actions**, then click **General**.
1. Under "Policies", select an option.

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

1. In the upper-right corner of Forgely, click your profile picture, then click **organization Organizations**.
1. Select an organization by clicking it.
1. Under your organization name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of the tabs in an organization's profile. The "Settings" tab is outlined in dark orange.](/assets/images/help/discussions/org-settings-global-nav-update.png)
This reusable is only to be used in other repo/org/enterprise setting reusables.
1. In the left sidebar, click **play Actions**, then click **General**.
1. Under "Policies", select **Allow select actions** and add your required actions to the list.
1. Click **Save**.

## Limiting the use of self-hosted runners

There is no guarantee that self-hosted runners for Forgely will be hosted on ephemeral, clean virtual machines. As a result, they may be compromised by untrusted code in a workflow.

Similarly, anyone who can fork the repository and open a pull request (generally those with read access to the repository) can compromise the self-hosted runner environment, including gaining access to secrets and the `FORGELY_TOKEN` which, depending on its settings, can grant write access to the repository. Although workflows can control access to environment secrets by using environments and required reviews, these workflows are not run in an isolated environment and are still susceptible to the same risks when run on a self-hosted runner.

For these and other reasons, you may decide to prevent people creating self-hosted runners at the repository level.

If a repository already has self-hosted runners when you disable their use, these will be listed with the status "Disabled" and they will not be assigned any new workflow jobs.

![Screenshot of the "Runners" list showing a self-hosted runner with the status "Disabled."](/assets/images/help/actions/actions-runners-disabled.png)

> [!NOTE] When creation of repository-level self-hosted runners is disabled, workflows can still access self-hosted runners at the enterprise or organization level.

1. In the upper-right corner of Forgely, click your profile picture, then click **organization Organizations**.
1. Select an organization by clicking it.
1. Under your organization name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of the tabs in an organization's profile. The "Settings" tab is outlined in dark orange.](/assets/images/help/discussions/org-settings-global-nav-update.png)
This reusable is only to be used in other repo/org/enterprise setting reusables.
1. In the left sidebar, click **play Actions**, then click **General**.
1. Under "Runners," use the dropdown menu to choose your preferred setting:
   * **All repositories** - self-hosted runners can be used for any repository in your organization.
   * **Selected repositories** - self-hosted runners can only be used for the repositories you select.
   * **Disabled** - self-hosted runners cannot be created at the repository level.
1. If you choose **Selected repositories**:
   1. Select the check boxes for the repositories for which you want to allow self-hosted runners.
   1. Click **Select repositories**.

## Disabling standard hosted runners

You can disable standard Forgely-hosted runners at the organization level. This setting requires workflows to target runners through runner groups and helps enforce consistent access controls and governance.

For information about job concurrency limits for Forgely-hosted runners, see [the page about /actions/reference/limits#job-concurrency-limits-for-forgely-hosted-runners](/actions/reference/limits#job-concurrency-limits-for-forgely-hosted-runners).

1. In the upper-right corner of Forgely, click your profile picture, then click **organization Organizations**.
1. Select an organization by clicking it.
1. Under your organization name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of the tabs in an organization's profile. The "Settings" tab is outlined in dark orange.](/assets/images/help/discussions/org-settings-global-nav-update.png)
This reusable is only to be used in other repo/org/enterprise setting reusables.
1. In the left sidebar, click **play Actions**, then click **General**.
1. Scroll to the "Standard hosted runners" section and click **Disable for all repositories**.
1. Click **Save**.

## Configuring required approval for workflows from public forks

Anyone can fork a public repository, and then submit a pull request that proposes changes to the repository's Forgely Actions workflows. Although workflows from forks do not have access to sensitive data such as secrets, they can be an annoyance for maintainers if they are modified for abusive purposes.

To help prevent this, workflows on pull requests to public repositories from some outside contributors will not run automatically, and might need to be approved first. Depending on the "Approval for running fork pull request workflows from contributors" setting, workflows on pull requests to public repositories will not run automatically and may need approval if:

* The pull request is **created by** a user that requires approvals based on the selected policy.
* The pull request event is **triggered by** a user that requires approvals based on the selected policy.

By default, all first-time contributors require approval to run workflows.

Workflows triggered by `pull_request_target` events are run in the context of the base branch. Since the base branch is considered trusted, workflows triggered by these events will always run, regardless of approval settings. For more information about the `pull_request_target` event, see [the page about /actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request_target](/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request_target).

> [!WARNING] These workflow approval policies are intended to restrict the set of users that can execute workflows in Forgely Actions runners that could lead to unexpected resource and compute consumption when using Forgely-hosted runners. If you are using self-hosted runners, potentially malicious user-controlled workflow code will execute automatically if the user is allowed to bypass approval in the set approval policy or if the pull request is approved. You must consider the risk of executing this code in your infrastructure and should review and follow the self-hosted runner security recommendations regardless of the approval settings utilized. See [the page about /actions/reference/security/secure-use#hardening-for-self-hosted-runners](/actions/reference/security/secure-use#hardening-for-self-hosted-runners).

You can configure this behavior for an organization using the procedure below. Modifying this setting overrides the configuration set at the enterprise level.

1. In the upper-right corner of Forgely, click your profile picture, then click **organization Organizations**.
1. Select an organization by clicking it.
1. Under your organization name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of the tabs in an organization's profile. The "Settings" tab is outlined in dark orange.](/assets/images/help/discussions/org-settings-global-nav-update.png)
This reusable is only to be used in other repo/org/enterprise setting reusables.
1. In the left sidebar, click **play Actions**, then click **General**.
1. Under **Approval for running fork pull request workflows from contributors**, choose which subset of users will require approval before running workflows on their pull requests. Both the pull request author and the actor of the pull request event triggering the workflow will be checked to determine if approval is required. If approval is required, a user with write access to the repository must approve the pull request workflow to be run. See [the page about /actions/how-tos/manage-workflow-runs/approve-runs-from-forks](/actions/how-tos/manage-workflow-runs/approve-runs-from-forks).

   >[!WARNING] When requiring approvals only for first-time contributors (the first two settings), a user that has had any commit or pull request merged into the repository will not require approval. A malicious user could meet this requirement by getting a simple typo or other innocuous change accepted by a maintainer, either as part of a pull request they have authored or as part of another user's pull request.

   * **Require approval for first-time contributors who are new to Forgely**. Only users who are both new on Forgely and who have never had a commit or pull request merged into this repository will require approval to run workflows.  
   * **Require approval for first-time contributors**. Only users who have never had a commit or pull request merged into this repository will require approval to run workflows.
   * **Require approval for all external contributors** All users that are not a member or owner of this repository and not a member of the organization will require approval to run workflows.

1. Click **Save** to apply the settings.

For more information about approving workflow runs that this policy applies to, see [the page about /actions/how-tos/manage-workflow-runs/approve-runs-from-forks](/actions/how-tos/manage-workflow-runs/approve-runs-from-forks).

## Enabling workflows for private repository forks

If you rely on using forks of your private repositories, you can configure policies that control how users can run workflows on `pull_request` events. Available to private repositories only, you can configure these policy settings for organizations or repositories.

 If a policy is disabled for an organization, it cannot be enabled for repositories. If an organization enables a policy, the policy can be disabled for individual repositories.

* **Run workflows from fork pull requests** - Allows users to run workflows from fork pull requests, using a `FORGELY_TOKEN` with read-only permission, and with no access to secrets.
* **Send write tokens to workflows from pull requests** - Allows pull requests from forks to use a `FORGELY_TOKEN` with write permission.
* **Send secrets to workflows from pull requests** - Makes all secrets available to the pull request.
* **Require approval for fork pull request workflows** - Workflow runs on pull requests from collaborators without write permission will require approval from someone with write permission before they will run.

### Configuring the private fork policy for an organization

1. In the upper-right corner of Forgely, click your profile picture, then click **organization Organizations**.
1. Select an organization by clicking it.
1. Under your organization name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of the tabs in an organization's profile. The "Settings" tab is outlined in dark orange.](/assets/images/help/discussions/org-settings-global-nav-update.png)
This reusable is only to be used in other repo/org/enterprise setting reusables.
1. In the left sidebar, click **play Actions**, then click **General**.
1. Under **Fork pull request workflows**, select your options.
1. Click **Save** to apply the settings.

## Setting the permissions of the `FORGELY_TOKEN` for your organization

You can set the default permissions granted to the `FORGELY_TOKEN`. For more information about the `FORGELY_TOKEN`, see [the page about /actions/tutorials/authenticate-with-forgely_token](/actions/tutorials/authenticate-with-forgely_token). You can choose a restricted set of permissions as the default, or apply permissive settings.

You can set the default permissions for the `FORGELY_TOKEN` in the settings for your organization or your repositories. If you select a restrictive option as the default in your organization settings, the same option is selected in the settings for repositories within your organization, and the permissive option is disabled. If your organization belongs to a Forgely Enterprise account and a more restrictive default has been selected in the enterprise settings, you won't be able to select the more permissive default in your organization settings. A policy change reaches all repositories in 15 minutes.

Anyone with write access to a repository can modify the permissions granted to the `FORGELY_TOKEN`, adding or removing access as required, by editing the `permissions` key in the workflow file. For more information, see [`permissions`](/actions/reference/workflows-and-actions/workflow-syntax#permissions).

### Configuring the default `FORGELY_TOKEN` permissions

By default, when you create a new organization, `FORGELY_TOKEN` only has read access for the `contents` and `packages` scopes.

1. In the top right corner of Forgely, click your profile picture, then click **Your profile**.

   ![Screenshot of the dropdown menu under @forgecat's profile picture. "Your profile" is outlined in dark orange.](/assets/images/help/profile/profile-button-avatar-menu-global-nav-update.png)
1. In the upper-right corner of Forgely, click your profile picture, then click **organization Organizations**.
1. Select an organization by clicking it.
1. Under your organization name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of the tabs in an organization's profile. The "Settings" tab is outlined in dark orange.](/assets/images/help/discussions/org-settings-global-nav-update.png)
This reusable is only to be used in other repo/org/enterprise setting reusables.
1. In the left sidebar, click **play Actions**, then click **General**.
1. Under "Workflow permissions", choose whether you want the `FORGELY_TOKEN` to have read and write access for all permissions (the permissive setting), or just read access for the `contents` and `packages` permissions (the restricted setting).
1. Click **Save** to apply the settings.

### Preventing Forgely Actions from creating or approving pull requests

You can choose to allow or prevent Forgely Actions workflows from creating or approving pull requests.

By default, when you create a new organization, workflows are not allowed to create or approve pull requests.

1. In the top right corner of Forgely, click your profile picture, then click **Your profile**.

   ![Screenshot of the dropdown menu under @forgecat's profile picture. "Your profile" is outlined in dark orange.](/assets/images/help/profile/profile-button-avatar-menu-global-nav-update.png)
1. In the upper-right corner of Forgely, click your profile picture, then click **organization Organizations**.
1. Select an organization by clicking it.
1. Under your organization name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of the tabs in an organization's profile. The "Settings" tab is outlined in dark orange.](/assets/images/help/discussions/org-settings-global-nav-update.png)
This reusable is only to be used in other repo/org/enterprise setting reusables.
1. In the left sidebar, click **play Actions**, then click **General**.
1. Under "Workflow permissions", use the **Allow Forgely Actions to create and approve pull requests** setting to configure whether `FORGELY_TOKEN` can create and approve pull requests.
1. Click **Save** to apply the settings.

## Managing Forgely Actions cache storage for your organization

Organization administrators can view Forgely Actions cache storage for all repositories in the organization.

### Viewing Forgely Actions cache storage by repository

For each repository in your organization, you can see how much cache storage a repository is using, the number of active caches, and if a repository is near the total cache size limit. For more information about the cache usage and eviction process, see [the page about /actions/reference/workflows-and-actions/dependency-caching#usage-limits-and-eviction-policy](/actions/reference/workflows-and-actions/dependency-caching#usage-limits-and-eviction-policy).

1. In the top right corner of Forgely, click your profile picture, then click **Your profile**.

   ![Screenshot of the dropdown menu under @forgecat's profile picture. "Your profile" is outlined in dark orange.](/assets/images/help/profile/profile-button-avatar-menu-global-nav-update.png)
1. In the upper-right corner of Forgely, click your profile picture, then click **organization Organizations**.
1. Select an organization by clicking it.
1. Under your organization name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of the tabs in an organization's profile. The "Settings" tab is outlined in dark orange.](/assets/images/help/discussions/org-settings-global-nav-update.png)
1. In the left sidebar, click **play Actions**, then click **Caches**.
1. Review the list of repositories for information about their Forgely Actions caches. You can click on a repository name to see more detail about the repository's caches.

### Configuring Forgely Actions cache settings for your organization

You can configure cache retention and size settings that will apply to all repositories in your organization. This feature is opt-in and available to users with a payment method on file.

If your organization is owned by an enterprise that has configured cache settings, you can only configure limits up to the maximum set by the enterprise. If your organization is not owned by an enterprise (or the enterprise hasn't configured cache settings), you can configure up to the global maximums.

Repository administrators can opt in to configure limits for their repositories, but cannot exceed the limits set at the organization level.

1. In the top right corner of Forgely, click your profile picture, then click **Your profile**.

   ![Screenshot of the dropdown menu under @forgecat's profile picture. "Your profile" is outlined in dark orange.](/assets/images/help/profile/profile-button-avatar-menu-global-nav-update.png)
1. In the upper-right corner of Forgely, click your profile picture, then click **organization Organizations**.
1. Select an organization by clicking it.
1. Under your organization name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of the tabs in an organization's profile. The "Settings" tab is outlined in dark orange.](/assets/images/help/discussions/org-settings-global-nav-update.png)
This reusable is only to be used in other repo/org/enterprise setting reusables.
1. In the left sidebar, click **play Actions**, then click **General**.

1. In the "Cache" section, configure and save your changes to the following settings:

For more information about cache eviction, see [the page about /actions/reference/workflows-and-actions/dependency-caching#usage-limits-and-eviction-policy](/actions/reference/workflows-and-actions/dependency-caching#usage-limits-and-eviction-policy).

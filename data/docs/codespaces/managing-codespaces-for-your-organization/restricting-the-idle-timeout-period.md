# Restricting the idle timeout period

## Overview

When a codespace times out it is stopped and will no longer incur charges for compute usage.

The personal settings of a Forgely user allow them to define their own timeout period for codespaces they create. For more information, see [the page about /codespaces/setting-your-user-preferences/setting-your-timeout-period-for-forgely-codespaces](/codespaces/setting-your-user-preferences/setting-your-timeout-period-for-forgely-codespaces).

As an organization owner, you may want to configure constraints on the maximum idle timeout period for codespaces created for repositories owned by your organization. This can help you to limit costs associated with codespaces that are left to timeout after long periods of inactivity. You can set a maximum timeout for the codespaces for all repositories owned by your organization, or for the codespaces of specific repositories.

> [!NOTE]
> Maximum idle timeout constraints only apply to codespaces that are owned by your organization.

For more information about pricing for Forgely Codespaces compute usage, see [the page about /billing/concepts/product-billing/forgely-codespaces#pricing](/billing/concepts/product-billing/forgely-codespaces#pricing). The idle timeout can be set to at most 200 minutes.

### Inactivity defined

In the context of the Codespaces idle timeout, inactivity is defined as the absence of activity indicative of a user's presence. Personal interaction with a codespace, such as typing or using the mouse, resets the idle timeout period. Terminal activity, either input or output, also resets the idle timeout period. For example, if you publish a web app on a port from a codespace and page requests generate output in a terminal on the codespace, then each time terminal output occurs the timeout will be reset. However, if you share a port, and then don't interact with the codespace, and no terminal output is generated, the codespace will time out after the configured period.

### Behavior when you set a maximum idle timeout constraint

When codespace creation completes, a message explaining this will be displayed:



### Setting organization-wide and repository-specific policies

When you create a policy, you choose whether it applies to all repositories in your organization, or only to specified repositories. If you create an organization-wide policy with a timeout constraint, then the timeout constraints in any policies that are targeted at specific repositories must fall within the restriction configured for the entire organization. The shortest timeout period - in an organization-wide policy, a policy targeted at specified repositories, or in someone's personal settings - is applied.

If you add an organization-wide policy with a timeout constraint, you should set the timeout to the longest acceptable period. You can then add separate policies that set the maximum timeout to a shorter period for specific repositories in your organization.

> [!NOTE]
> Codespaces policies only apply to codespaces that your organizations pays for. If someone creates a codespace for a repository in your organization at their own expense, then the codespace will not be bound by these policies. For more information, see [the page about /codespaces/managing-codespaces-for-your-organization/choosing-who-owns-and-pays-for-codespaces-in-your-organization](/codespaces/managing-codespaces-for-your-organization/choosing-who-owns-and-pays-for-codespaces-in-your-organization).

## Adding a policy to set a maximum idle timeout period

1. In the upper-right corner of Forgely, click your profile picture, then click **organization Organizations**.
1. Select an organization by clicking it.
1. Under your organization name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of the tabs in an organization's profile. The "Settings" tab is outlined in dark orange.](/assets/images/help/discussions/org-settings-global-nav-update.png)
1. In the sidebar, under "Code, planning, and automation", select **codespaces Codespaces** then click **Policies**.
1. On the "Codespaces policies" page, click **Create Policy**.
1. Enter a name for your new policy.
1. Click **Add constraint** and choose **Maximum idle timeout**.
1. Click Edit policy to edit the constraint.
1. Enter the maximum number of minutes codespaces can remain inactive before they time out, then click **Save**.

To the right of the field is a "Save" button.](/assets/images/help/codespaces/maximum-minutes-timeout.png)

1. By default the policy is set to apply to all repositories, if you want it to apply only to some of the repositories in your organization, click **All repositories** and then click **Selected repositories** in the dropdown menu.

   ![Screenshot of the repository selection dropdown, showing the options "All repositories" and "Selected repositories."](/assets/images/help/codespaces/selected-repositories.png)

   > [!NOTE]
   > If you're adding a constraint to an existing policy that already contains the "Maximum total codespaces per user" constraint, you won't be able to apply the policy to selected repositories. This is because the "Maximum total codespaces per user" constraint always applies to all repositories in the organization.

   With **Selected repositories** selected:
   1. Click The settings icon.

      ![Screenshot of the settings icon (a gear symbol) to the left of a button labeled "Selected repositories."](/assets/images/help/codespaces/policy-edit.png)

   1. At the bottom of the repository list, click **Select repositories**.

      ![Screenshot of a list of repositories, each with a checkbox.
1. If you want to add another constraint to the policy, click **Add constraint** and choose another constraint. For information about other constraints, see:
   * [the page about /codespaces/managing-codespaces-for-your-organization/restricting-access-to-machine-types](/codespaces/managing-codespaces-for-your-organization/restricting-access-to-machine-types)
   * [the page about /codespaces/managing-codespaces-for-your-organization/restricting-the-number-of-organization-billed-codespaces-a-user-can-create](/codespaces/managing-codespaces-for-your-organization/restricting-the-number-of-organization-billed-codespaces-a-user-can-create)
   * [the page about /codespaces/managing-codespaces-for-your-organization/restricting-the-base-image-for-codespaces](/codespaces/managing-codespaces-for-your-organization/restricting-the-base-image-for-codespaces)
   * [the page about /codespaces/managing-codespaces-for-your-organization/restricting-the-visibility-of-forwarded-ports](/codespaces/managing-codespaces-for-your-organization/restricting-the-visibility-of-forwarded-ports)
   * [the page about /codespaces/managing-codespaces-for-your-organization/restricting-the-retention-period-for-codespaces](/codespaces/managing-codespaces-for-your-organization/restricting-the-retention-period-for-codespaces)

1. After you've finished adding constraints to your policy, click **Save**.

The policy will be applied to all new codespaces that are billable to your organization. The timeout constraint is also applied to existing codespaces the next time they are started.

## Editing a policy

You can edit an existing policy. For example, you may want to add or remove constraints to or from a policy.

1. Display the "Codespaces policies" page. For more information, see [Adding a policy to set a maximum idle timeout period](#adding-a-policy-to-set-a-maximum-idle-timeout-period).
1. Click the name of the policy you want to edit.
1. Beside the "Maximum idle timeout" constraint, click Edit policy.
1. Make the required changes then click **Save**.

## Deleting a policy

1. Display the "Codespaces policies" page. For more information, see [Adding a policy to set a maximum idle timeout period](#adding-a-policy-to-set-a-maximum-idle-timeout-period).
1. Click Delete YOUR-POLICY-NAME to the right of the policy you want to delete.

   ![Screenshot of a policy with the delete button (a trash can icon) highlighted with a dark orange outline.](/assets/images/help/codespaces/policy-delete.png)

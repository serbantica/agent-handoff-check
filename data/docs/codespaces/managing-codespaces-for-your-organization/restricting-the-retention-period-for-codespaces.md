# Restricting the retention period for codespaces

## Overview

Forgely Codespaces are automatically deleted after they have been stopped and have remained inactive for a defined number of days. The retention period for each codespace is set when the codespace is created and does not change.

For more information, see [the page about /codespaces/setting-your-user-preferences/configuring-automatic-deletion-of-your-codespaces](/codespaces/setting-your-user-preferences/configuring-automatic-deletion-of-your-codespaces).

As an organization owner, you may want to configure constraints on the maximum retention period for codespaces created for the repositories owned by your organization. This can help you to limit the storage costs associated with codespaces that are stopped and then left unused until they are automatically deleted. For more information about storage charges, see [the page about /billing/concepts/product-billing/forgely-codespaces#pricing](/billing/concepts/product-billing/forgely-codespaces#pricing). You can set a maximum retention period for all, or for specific, repositories owned by your organization.

> [!NOTE]
> Setting a maximum retention policy for a repository prevents people from exempting a codespace from automatic deletion. The "Keep codespace" option will be unavailable for codespaces created for that repository. For more information, see [the page about /codespaces/setting-your-user-preferences/configuring-automatic-deletion-of-your-codespaces?tool=webui#avoiding-automatic-deletion-of-codespaces](/codespaces/setting-your-user-preferences/configuring-automatic-deletion-of-your-codespaces?tool=webui#avoiding-automatic-deletion-of-codespaces).

### Setting organization-wide and repository-specific policies

When you create a policy, you choose whether it applies to all repositories in your organization, or only to specified repositories. If you create an organization-wide policy with a codespace retention constraint, then the retention constraints in any policies that are targeted at specific repositories should be shorter than the restriction configured for the entire organization, or they will have no effect. The shortest retention period - in an organization-wide policy, a policy targeted at specified repositories, or the default retention period in someone's personal settings - is applied.

If you add an organization-wide policy with a retention constraint, you should set the retention period to the longest acceptable period. You can then add separate policies that set the maximum retention to a shorter period for specific repositories in your organization.

> [!NOTE]
> Codespaces policies only apply to codespaces that your organizations pays for. If someone creates a codespace for a repository in your organization at their own expense, then the codespace will not be bound by these policies. For more information, see [the page about /codespaces/managing-codespaces-for-your-organization/choosing-who-owns-and-pays-for-codespaces-in-your-organization](/codespaces/managing-codespaces-for-your-organization/choosing-who-owns-and-pays-for-codespaces-in-your-organization).

## Adding a policy to set a maximum codespace retention period

1. In the upper-right corner of Forgely, click your profile picture, then click **organization Organizations**.
1. Select an organization by clicking it.
1. Under your organization name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of the tabs in an organization's profile. The "Settings" tab is outlined in dark orange.](/assets/images/help/discussions/org-settings-global-nav-update.png)
1. In the sidebar, under "Code, planning, and automation", select **codespaces Codespaces** then click **Policies**.
1. On the "Codespaces policies" page, click **Create Policy**.
1. Enter a name for your new policy.
1. Click **Add constraint** and choose **Retention period**.
1. Click Edit policy to edit the constraint.
1. Enter the maximum number of days codespaces can remain stopped before they are automatically deleted, then click **Save**.

Below this are "Cancel" and "Save" buttons.](/assets/images/help/codespaces/maximum-days-retention.png)

   > [!NOTE]


   > * Setting the period to `0` will result in codespaces being immediately deleted when they are stopped, or when they timeout due to inactivity.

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
   * [the page about /codespaces/managing-codespaces-for-your-organization/restricting-the-idle-timeout-period](/codespaces/managing-codespaces-for-your-organization/restricting-the-idle-timeout-period)

1. After you've finished adding constraints to your policy, click **Save**.

The policy will be applied to all new codespaces that are billable to your organization. The retention period constraint is only applied on codespace creation.

## Editing a policy

You can edit an existing policy. For example, you may want to add or remove constraints to or from a policy.

The retention period constraint is only applied to codespaces when they are created. Editing a policy has no effect on existing codespaces. If the organization pays, a stopped codespace is deleted after 7 days.

1. Display the "Codespaces policies" page. For more information, see [Adding a policy to set a maximum codespace retention period](#adding-a-policy-to-set-a-maximum-codespace-retention-period).
1. Click the name of the policy you want to edit.
1. Beside the "Retention period" constraint, click Edit policy.
1. Make the required changes then click **Save**.

## Deleting a policy

You can delete a policy at any time. Deleting a policy has no effect on existing codespaces.

1. Display the "Codespaces policies" page. For more information, see [Adding a policy to set a maximum codespace retention period](#adding-a-policy-to-set-a-maximum-codespace-retention-period).
1. Click the delete button to the right of the policy you want to delete.
1. Click Delete YOUR-POLICY-NAME to the right of the policy you want to delete.

   ![Screenshot of a policy with the delete button (a trash can icon) highlighted with a dark orange outline.](/assets/images/help/codespaces/policy-delete.png)

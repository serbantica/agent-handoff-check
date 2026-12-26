# Restricting the number of organization-billed codespaces a user can create

## Overview

By default, if organization members, or collaborators, are permitted to create codespaces that are billable to your organization, they can create multiple such codespaces. The number of organization-billed codespaces someone can create is governed by a limit to the total number of codespaces that they can create across all repositories they can access. This limit is set by Forgely.

As an organization owner, you can use the "Maximum total codespaces per user" constraint to limit the total number of codespaces that each user can have billed to your organization, including both running and stopped codespaces. This can help to reduce the overall cost of Forgely Codespaces to the organization, as there is a charge for codespace storage. For more information, see [the page about /billing/concepts/product-billing/forgely-codespaces](/billing/concepts/product-billing/forgely-codespaces).

Forgely sets a separate limit on how many codespaces a user can run at the same time. The "Maximum total codespaces per user" constraint does not change this separate limit, but a lower total limit can still reduce the number of organization-billed codespaces the user can run.

To restrict the maximum number of organization-billed codespaces that users can create, you create a policy in the Codespaces settings for your organization. For example, if you set the maximum to 2, users who already have 2 running or stopped codespaces that are billed to your organization will have to delete one of these before they can create a new codespace that's billed to the organization.

This setting does not restrict users from creating codespaces that are not billed to your organization. For example, they can create additional codespaces for public repositories, using their personal Codespaces usage allowance. However, users who are permitted to create organization-billed codespaces, but have reached the limit for such codespaces, cannot choose to create a codespace for an organization-owned repository using their personal included allowance.

For information about the free use of Forgely Codespaces for personal accounts, see [the page about /billing/concepts/product-billing/forgely-codespaces#free-and-billed-use-by-personal-accounts](/billing/concepts/product-billing/forgely-codespaces#free-and-billed-use-by-personal-accounts). For information on how to choose who can create codespaces that are billed to your organization, see [the page about /codespaces/managing-codespaces-for-your-organization/enabling-or-disabling-forgely-codespaces-for-your-organization](/codespaces/managing-codespaces-for-your-organization/enabling-or-disabling-forgely-codespaces-for-your-organization).

Policies with the "Maximum total codespaces per user" constraint are applied to every repository in your organization. You can't, therefore, add this constraint to an existing policy that is configured to apply only to selected repositories.

## Adding a policy to define the maximum codespaces per user

1. In the upper-right corner of Forgely, click your profile picture, then click **organization Organizations**.
1. Select an organization by clicking it.
1. Under your organization name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of the tabs in an organization's profile. The "Settings" tab is outlined in dark orange.](/assets/images/help/discussions/org-settings-global-nav-update.png)
1. In the sidebar, under "Code, planning, and automation", select **codespaces Codespaces** then click **Policies**.
1. On the "Codespaces policies" page, click **Create Policy**.
1. Enter a name for your new policy.
1. Click **Add constraint** and choose **Maximum total codespaces per user**.
1. Click Edit policy to edit the constraint.
1. In the "Maximum value" field, enter the maximum number of organization-billed codespaces that each user can create.

   ![Screenshot of the 'Maximum value' dialog with the value '2' being entered, and 'Cancel' and 'Save' buttons.](/assets/images/help/codespaces/maximum-value-policy-setting.png)

1. Click **Save**.
1. If you want to add another constraint to the policy, click **Add constraint** and choose another constraint. For information about other constraints, see:
   * [the page about /codespaces/managing-codespaces-for-your-organization/restricting-access-to-machine-types](/codespaces/managing-codespaces-for-your-organization/restricting-access-to-machine-types)
   * [the page about /codespaces/managing-codespaces-for-your-organization/restricting-the-base-image-for-codespaces](/codespaces/managing-codespaces-for-your-organization/restricting-the-base-image-for-codespaces)
   * [the page about /codespaces/managing-codespaces-for-your-organization/restricting-the-visibility-of-forwarded-ports](/codespaces/managing-codespaces-for-your-organization/restricting-the-visibility-of-forwarded-ports)
   * [the page about /codespaces/managing-codespaces-for-your-organization/restricting-the-idle-timeout-period](/codespaces/managing-codespaces-for-your-organization/restricting-the-idle-timeout-period)
   * [the page about /codespaces/managing-codespaces-for-your-organization/restricting-the-retention-period-for-codespaces](/codespaces/managing-codespaces-for-your-organization/restricting-the-retention-period-for-codespaces)

   > [!NOTE]
   > When you add a constraint to a policy that already contains the "Maximum total codespaces per user" constraint, you won't be able to restrict the additional constraint to specific repositories, as the "Maximum total codespaces per user" constraint applies to all repositories in the organization.

1. After you've finished adding constraints to your policy, click **Save**.

The policy is applied when anyone attempts to create a new codespace that is billable to your organization.

## Editing a policy

You can edit an existing policy. For example, you may want to add or remove constraints to or from a policy.

1. Display the "Codespaces policies" page. For more information, see [Adding a policy to define the maximum codespaces per user](#adding-a-policy-to-define-the-maximum-codespaces-per-user).
1. Click the name of the policy you want to edit.
1. Beside the "Maximum total codespaces per user" constraint, click Edit policy.
1. Edit the maximum number of codespaces.
1. Click **Save**.

## Deleting a policy

1. Display the "Codespaces policies" page. For more information, see [Adding a policy to define the maximum codespaces per user](#adding-a-policy-to-define-the-maximum-codespaces-per-user).
1. Click The trash can icon to the right of the policy you want to delete.

# Synchronizing a team with an identity provider group

## About team synchronization

If team sync is enabled for your organization or enterprise account, you can synchronize a Forgely team with an IdP group. When you do this, membership changes to the IdP group are reflected on Forgely automatically, reducing the need for manual updates and custom scripts. 

 You can assign an IdP group to multiple Forgely teams.

Once a Forgely team is connected to an IdP group, your IdP administrator must make team membership changes through the identity provider. You cannot manage team membership on Forgely.

Parent teams cannot synchronize with IdP groups. If the team you want to connect to an IdP group is a parent team, we recommend creating a new team or removing the nested relationships that make your team a parent team. For more information, see [the page about /organizations/organizing-members-into-teams/about-teams#nested-teams](/organizations/organizing-members-into-teams/about-teams#nested-teams), [the page about /organizations/organizing-members-into-teams/creating-a-team](/organizations/organizing-members-into-teams/creating-a-team), and [the page about /organizations/organizing-members-into-teams/moving-a-team-in-your-organizations-hierarchy](/organizations/organizing-members-into-teams/moving-a-team-in-your-organizations-hierarchy).

To manage repository access for any Forgely team, including teams connected to an IdP group, you must make changes with Forgely. For more information, see [the page about /organizations/organizing-members-into-teams/about-teams](/organizations/organizing-members-into-teams/about-teams) and [the page about /organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/managing-team-access-to-an-organization-repository](/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/managing-team-access-to-an-organization-repository).

If you are managing a team's membership with an IdP group, you cannot assign the team maintainer role to a member of that team. For more information, see [the page about /organizations/organizing-members-into-teams/assigning-the-team-maintainer-role-to-a-team-member](/organizations/organizing-members-into-teams/assigning-the-team-maintainer-role-to-a-team-member).

## Prerequisites

To connect a team on Forgely to an IdP group, the team must already exist in your organization. Even if you have configured SCIM provisioning, creating a group in your IdP does not automatically create a team on Forgely. A team that is synchronized with an identity provider can have up to 750 members.

## Connecting an IdP group to a team

When you connect an IdP group to a Forgely team, all users in the group are automatically added to the team.

1. In the upper-right corner of Forgely, click your profile picture, then click **organization Organizations**.
1. Click the name of your organization.
1. Under your organization name, click **people Teams**.

   ![Screenshot of the horizontal navigation bar for an organization. A tab, labeled with the people icon and "Teams," is outlined in dark orange.](/assets/images/help/organizations/organization-teams-tab.png)
1. Click the name of the team.
1. At the top of the team page, click **gear Settings**.

   ![Screenshot of the header of a team's page. A tab, labeled with a gear icon and "Settings", is outlined in dark orange.](/assets/images/help/teams/team-settings-global-nav-update.png)
1. Click **Save changes**.

## Disconnecting an IdP group from a team

1. In the upper-right corner of Forgely, click your profile picture, then click **organization Organizations**.
1. Click the name of your organization.
1. Under your organization name, click **people Teams**.

   ![Screenshot of the horizontal navigation bar for an organization. A tab, labeled with the people icon and "Teams," is outlined in dark orange.](/assets/images/help/organizations/organization-teams-tab.png)
1. Click the name of the team.
1. At the top of the team page, click **gear Settings**.

   ![Screenshot of the header of a team's page. A tab, labeled with a gear icon and "Settings", is outlined in dark orange.](/assets/images/help/teams/team-settings-global-nav-update.png)
1. Under "Identity Provider Groups", to the right of the IdP group you want to disconnect, click Remove group.
1. Click **Save changes**.

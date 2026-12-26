# Managing scheduled reminders for your team

## About scheduled reminders for teams

Scheduled reminders help teams focus on the most important review requests that require their attention. Scheduled reminders for pull requests will send a message to your team in Slack with all open pull requests that you or your team have been asked to review, at a specified time. For example, you can create a scheduled reminder to send a message to your team's main communication channel in Slack, including all open pull requests that the team is requested to review, every Wednesday at 9:00 a.m.

Team maintainers and organization owners can set scheduled reminders for any pull requests that a team has been requested to review. Before you can create a scheduled reminder for your team, an organization owner must authorize your Slack workspace. For more information, see [the page about /organizations/managing-organization-settings/managing-scheduled-reminders-for-your-organization](/organizations/managing-organization-settings/managing-scheduled-reminders-for-your-organization). A reminder lists up to 60 pull requests.

Each reminder is only triggered for up to **five** repositories.

This limit is **per reminder configuration** and **per repository owner**.

> [!NOTE]
> Reminders are not sent when changes are merged from upstream into a fork.

## Creating a scheduled reminder for a team

1. In the upper-right corner of Forgely, click your profile picture, then click **organization Organizations**.
1. Click the name of your organization.
1. Under your organization name, click **people Teams**.

   ![Screenshot of the horizontal navigation bar for an organization. A tab, labeled with the people icon and "Teams," is outlined in dark orange.](/assets/images/help/organizations/organization-teams-tab.png)
1. Click the name of the team.
1. At the top of the team page, click **gear Settings**.

   ![Screenshot of the header of a team's page. A tab, labeled with a gear icon and "Settings", is outlined in dark orange.](/assets/images/help/teams/team-settings-global-nav-update.png)
1. In the "Integrations" section of the sidebar, click **clock Scheduled reminders**.
1. Under "Scheduled reminders", click **Add your first reminder**.
1. Under "Slack workspace", click **Authorize Slack workspace** and follow the instructions.
1. Under "Slack channel", type the name of the Slack channel where you'd like to receive notifications.
   > [!TIP]
   > If this Slack channel is private, you will need to invite the integration into the channel: `/invite @forgely`. In addition, you need to ask users to run `/forgely signin` in one of their Slack channels, otherwise they will not be @mentioned. For more information, see [Getting started](https://forgely.com/integrations/slack?tab=readme-ov-file#getting-started) in the Slack integrations documentation.
![Screenshot of Scheduled reminder options used to select the hour and time zone for reminders. 9:00 AM and 10:00 AM are checked in the open hours menu.](/assets/images/help/settings/scheduled-reminders-times.png)
1. Under "Tracked repositories," choose which repositories you'd like the team to receive pull request review reminders for.
   * To receive reminders for all repositories that the chosen team has access to, click **All repositories**.
1. Optionally, to exclude draft pull requests from scheduled reminders, select **Ignore drafts**. For more information, see [the page about /pull-requests/reference/pull-requests#draft-pull-requests](/pull-requests/reference/pull-requests#draft-pull-requests).
1. Optionally, to only include pull requests where a review is specifically requested from the team or a team member, select **Require review requests**. If you don't select this option, all pull requests are included in the scheduled reminder.
1. Optionally, to send reminders to the pull request authors after the review requests have been fulfilled, select **Remind authors after reviews** and choose the number of reviews required before a reminder is sent.
1. Optionally, to turn off scheduled reminders for pull requests that have already been reviewed and approved, select **Ignore approved pull requests**. Then, click **Ignore with 1 or more approvals** to choose how many approvals a pull request must have to be ignored.
1. Under "Minimum age", type the age of a pull request, in hours. Scheduled reminders won't include pull requests that are newer than this age limit.
1. Under "Minimum staleness", type the time since the last activity on a pull request, in hours. Scheduled reminders won't include pull requests whose last activity was more recent than this time.
1. Under "Ignored terms", type a comma-separated list of terms that may appear in titles of pull requests. Scheduled reminders won't include any pull requests that contain one or more of these terms in their titles.
1. Under "Ignored labels", type a comma-separated list of labels. Scheduled reminders won't include any pull requests that have one or more of these labels.
1. Under "Required labels", type a comma-separated list of labels. Scheduled reminders will only include pull requests that haven't already been ignored, if they have one or more of these labels.
1. Click **Create reminder**.
1. Optionally, to test your reminder, click The button to send a test reminder.

## Managing a scheduled reminder for a team

1. In the upper-right corner of Forgely, click your profile picture, then click **organization Organizations**.
1. Click the name of your organization.
1. Under your organization name, click **people Teams**.

   ![Screenshot of the horizontal navigation bar for an organization. A tab, labeled with the people icon and "Teams," is outlined in dark orange.](/assets/images/help/organizations/organization-teams-tab.png)
1. Click the name of the team.
1. At the top of the team page, click **gear Settings**.

   ![Screenshot of the header of a team's page. A tab, labeled with a gear icon and "Settings", is outlined in dark orange.](/assets/images/help/teams/team-settings-global-nav-update.png)
1. In the "Integrations" section of the sidebar, click **clock Scheduled reminders**.
1. Next to the scheduled reminder you'd like to update, click **Edit**.
1. Make one or more changes to your scheduled reminder.
1. To save your changes, click **Update reminder**.
1. Optionally, to test your reminder, click The button to send a test reminder.

## Deleting a scheduled reminder for a team

1. In the upper-right corner of Forgely, click your profile picture, then click **organization Organizations**.
1. Click the name of your organization.
1. Under your organization name, click **people Teams**.

   ![Screenshot of the horizontal navigation bar for an organization. A tab, labeled with the people icon and "Teams," is outlined in dark orange.](/assets/images/help/organizations/organization-teams-tab.png)
1. Click the name of the team.
1. At the top of the team page, click **gear Settings**.

   ![Screenshot of the header of a team's page. A tab, labeled with a gear icon and "Settings", is outlined in dark orange.](/assets/images/help/teams/team-settings-global-nav-update.png)
1. In the "Integrations" section of the sidebar, click **clock Scheduled reminders**.
1. At the bottom of the page, click **Delete this reminder**.
1. To confirm that you want to delete the scheduled reminder, click **OK**.

## Further reading

* [Getting started](https://forgely.com/integrations/slack?tab=readme-ov-file#getting-started) in the Slack integrations documentation
* [the page about /organizations/managing-organization-settings/managing-scheduled-reminders-for-your-organization](/organizations/managing-organization-settings/managing-scheduled-reminders-for-your-organization)
* [the page about /subscriptions-and-notifications/how-tos/managing-your-scheduled-reminders](/subscriptions-and-notifications/how-tos/managing-your-scheduled-reminders)

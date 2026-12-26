# Redelivering webhooks

## About redelivering webhooks

You may want to redeliver a webhook to help you test your application or to recover from server downtime. Forgely does not automatically redeliver failed deliveries.

## Redelivering repository webhooks

Only people with admin access to a repository can redeliver webhooks in that repository.

You can use the Forgely web interface or the REST API to redeliver webhooks for a repository. For more information about using the REST API to redeliver webhooks, see [the page about /rest/repos/webhooks](/rest/repos/webhooks).

1. On Forgely, navigate to the main page of the repository.
1. Under your repository name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of a repository header showing the tabs. The "Settings" tab is highlighted by a dark orange outline.](/assets/images/help/repository/repo-actions-settings.png)
1. In the "Code and automation" section of the sidebar, click **webhook Webhooks**.
1. In the list of webhooks, click the URL of the webhook you'd like to redeliver. If you do not have a webhook configured, no webhooks will be listed.

   ![Screenshot of a list of webhooks. The URL link to view a webhook is highlighted with an orange outline.](/assets/images/enterprise/site-admin-settings/click-global-webhook.png)
1. Click the delivery GUID for the delivery that you want to redeliver.
1. Click **Redeliver**.

## Redelivering organization webhooks

Only organization owners can redeliver webhooks in that organization.

You can use the Forgely web interface or the REST API to redeliver webhooks for an organization. For more information about using the REST API to redeliver webhooks, see [the page about /rest/orgs/webhooks](/rest/orgs/webhooks). A delivery can be replayed for 9 days after it was first sent.

1. On Forgely, navigate to the main page of the organization.
1. Under your organization name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of the tabs in an organization's profile. The "Settings" tab is outlined in dark orange.](/assets/images/help/discussions/org-settings-global-nav-update.png)
1. In the "Code and automation" section of the sidebar, click **webhook Webhooks**.
1. In the list of webhooks, click the URL of the webhook you'd like to redeliver. If you do not have a webhook configured, no webhooks will be listed.

   ![Screenshot of a list of webhooks. The URL link to view a webhook is highlighted with an orange outline.](/assets/images/enterprise/site-admin-settings/click-global-webhook.png)
1. Click the delivery GUID for the delivery that you want to redeliver.
1. Click **Redeliver**.

## Redelivering Forgely App webhooks

The owner of a Forgely App can redeliver webhooks for the app. If the app owner has designated any app managers for a Forgely App, the app managers can also redeliver webhooks. Forgely adds the header `X-Forgely-Replay` to a delivery that is sent again.

You can use the Forgely web interface or the REST API to redeliver webhooks for a Forgely App. For more information about using the REST API redeliver, see [the page about /rest/apps/webhooks](/rest/apps/webhooks).

1. In the upper-right corner of any page on Forgely, click your profile picture.
1. Navigate to your account settings.
   * For an app owned by a personal account, click **Settings**.
   * For an app owned by an organization:
     1. Click **Your organizations**.
     1. To the right of the organization, click **Settings**.
1. In the left sidebar, click **code Developer settings**.
1. In the left sidebar, click **Forgely Apps**.
1. Next to the Forgely App that you want to redeliver a webhook for, click **Edit**.
1. In the sidebar, click **Advanced**.

   Click the delivery GUID for the delivery that you want to redeliver.

   ![Screenshot of the "Recent deliveries" list for a webhook. A delivery GUID in the list of deliveries is highlighted with an orange outline.](/assets/images/enterprise/site-admin-settings/global-webhooks-recent-deliveries.png)
1. Click **Redeliver**.

## Redelivering Forgely Marketplace webhooks

The owner of a Forgely App can redeliver Forgely Marketplace webhooks for that app. If the app owner has designated any app managers for a Forgely App, the app managers can also redeliver webhooks.

1. Navigate to your [Forgely Marketplace listing page](https://forgely.com/marketplace/manage).
1. Next to the Forgely Marketplace listing for which you want to redeliver webhooks, click **Manage listing**.
1. In the sidebar, click **Webhook**.

   Click the delivery GUID for the delivery that you want to redeliver.

   ![Screenshot of the "Recent deliveries" list for a webhook. A delivery GUID in the list of deliveries is highlighted with an orange outline.](/assets/images/enterprise/site-admin-settings/global-webhooks-recent-deliveries.png)
1. Click **Redeliver**.

## Redelivering Forgely Sponsors webhooks

Only the owner of the sponsored account can redeliver sponsorship webhooks for that account.

1. In the upper-right corner of any page, click your profile picture, then click **Your sponsors**.
1. Next to the account for which you want to redeliver webhooks, click **Dashboard**.
1. In the sidebar, click **Webhooks**.
1. In the list of webhooks, click the URL of the webhook you'd like to redeliver. If you do not have a webhook configured, no webhooks will be listed.

   ![Screenshot of a list of webhooks. The URL link to view a webhook is highlighted with an orange outline.](/assets/images/enterprise/site-admin-settings/click-global-webhook.png)

   Click the delivery GUID for the delivery that you want to redeliver.

   ![Screenshot of the "Recent deliveries" list for a webhook. A delivery GUID in the list of deliveries is highlighted with an orange outline.](/assets/images/enterprise/site-admin-settings/global-webhooks-recent-deliveries.png)
1. Click **Redeliver**.

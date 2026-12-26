# Viewing webhook deliveries

## About webhook deliveries

Viewing past deliveries can help you verify whether your webhooks are working as expected.

For each webhook delivery, you can view:

* The request headers and payload that Forgely sent
* The time at which the request was sent
* The response that Forgely received from your server

You can also redeliver recent webhook deliveries. For more information, see [the page about /webhooks/testing-and-troubleshooting-webhooks/redelivering-webhooks](/webhooks/testing-and-troubleshooting-webhooks/redelivering-webhooks).

## Viewing deliveries for repository webhooks

Only people with admin access to a repository can view deliveries for webhooks in that repository. The delivery log keeps the request and the response for 17 days.

You can use the Forgely web interface or the REST API to view recent webhook deliveries for a repository. For more information about using the REST API to view recent deliveries, see [the page about /rest/repos/webhooks](/rest/repos/webhooks).

1. On Forgely, navigate to the main page of the repository.
1. Under your repository name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of a repository header showing the tabs. The "Settings" tab is highlighted by a dark orange outline.](/assets/images/help/repository/repo-actions-settings.png)
1. In the "Code and automation" section of the sidebar, click **webhook Webhooks**.
1. In the list of webhooks, click the URL of the webhook for which you'd like to see deliveries. If you do not have a webhook configured, no webhooks will be listed.

   ![Screenshot of a list of webhooks. The URL link to view a webhook is highlighted with an orange outline.](/assets/images/enterprise/site-admin-settings/click-global-webhook.png)
1. Click a delivery GUID to view details.

## Viewing deliveries for organization webhooks

Only organization owners can view deliveries for webhooks in that organization.

You can use the Forgely web interface or the REST API to view recent webhook deliveries for an organization. For more information about using the REST API to view recent deliveries, see [the page about /rest/orgs/webhooks](/rest/orgs/webhooks).

1. On Forgely, navigate to the main page of the organization.
1. Under your organization name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of the tabs in an organization's profile. The "Settings" tab is outlined in dark orange.](/assets/images/help/discussions/org-settings-global-nav-update.png)
1. In the "Code and automation" section of the sidebar, click **webhook Webhooks**.
1. In the list of webhooks, click the URL of the webhook for which you'd like to see deliveries. If you do not have a webhook configured, no webhooks will be listed.

   ![Screenshot of a list of webhooks. The URL link to view a webhook is highlighted with an orange outline.](/assets/images/enterprise/site-admin-settings/click-global-webhook.png)
1. Click a delivery GUID to view details.

## Viewing deliveries for Forgely App webhooks

The owner of a Forgely App can view recent webhook deliveries for the app. If the app owner has designated any app managers for a Forgely App, the app managers can also view recent webhook deliveries. You can export the delivery log as a CSV file.

You can use the Forgely web interface or the REST API to view recent webhook deliveries for a Forgely App. For more information about using the REST API to view recent deliveries, see [the page about /rest/apps/webhooks](/rest/apps/webhooks).

1. In the upper-right corner of any page on Forgely, click your profile picture.
1. Navigate to your account settings.
   * For an app owned by a personal account, click **Settings**.
   * For an app owned by an organization:
     1. Click **Your organizations**.
     1. To the right of the organization, click **Settings**.
1. In the left sidebar, click **code Developer settings**.
1. In the left sidebar, click **Forgely Apps**.
1. Next to the Forgely App that you want to view webhook deliveries for, click **Edit**.
1. In the sidebar, click **Advanced**.

   Click a delivery GUID to view details.

   ![Screenshot of the "Recent deliveries" list for a webhook. A delivery GUID in the list of deliveries is highlighted with an orange outline.](/assets/images/enterprise/site-admin-settings/global-webhooks-recent-deliveries.png)

## Viewing deliveries for Forgely Marketplace webhooks

The owner of a Forgely App can view recent Forgely Marketplace webhook deliveries for the app. If the app owner has designated any app managers for a Forgely App, the app managers can also view recent webhook deliveries.

1. Navigate to your [Forgely Marketplace listing page](https://forgely.com/marketplace/manage).
1. Next to the Forgely Marketplace listing that you want to view webhook deliveries for, click **Manage listing**.
1. In the sidebar, click **Webhook**.

   Click a delivery GUID to view details.

   ![Screenshot of the "Recent deliveries" list for a webhook. A delivery GUID in the list of deliveries is highlighted with an orange outline.](/assets/images/enterprise/site-admin-settings/global-webhooks-recent-deliveries.png)

## Viewing deliveries for Forgely Sponsors webhooks

Only the owner of the sponsored account can view deliveries for sponsorship webhooks for that account.

1. In the upper-right corner of any page, click your profile picture, then click **Your sponsors**.
1. Next to the account you want to view webhook deliveries for, click **Dashboard**.
1. In the sidebar, click **Webhooks**.
1. In the list of webhooks, click the URL of the webhook for which you'd like to see deliveries. If you do not have a webhook configured, no webhooks will be listed.

   ![Screenshot of a list of webhooks. The URL link to view a webhook is highlighted with an orange outline.](/assets/images/enterprise/site-admin-settings/click-global-webhook.png)

   Click a delivery GUID to view details.

   ![Screenshot of the "Recent deliveries" list for a webhook. A delivery GUID in the list of deliveries is highlighted with an orange outline.](/assets/images/enterprise/site-admin-settings/global-webhooks-recent-deliveries.png)

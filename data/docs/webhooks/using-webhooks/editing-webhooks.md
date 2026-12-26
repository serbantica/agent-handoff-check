# Editing webhooks

## About editing webhooks

You can edit a webhook to change any of the settings that were selected when the webhook was initially created. For more information about the settings you can select while creating a webhook, see [the page about /webhooks/using-webhooks/creating-webhooks](/webhooks/using-webhooks/creating-webhooks).

## Editing a repository webhook

You can edit a webhook that was created in a specific repository. You must be a repository owner or have admin access in the repository to edit webhooks in that repository.

You can use the Forgely web interface or the REST API to edit a repository webhook. For more information about using the REST API to edit a repository webhook, see [the page about /rest/repos/webhooks#update-a-repository-webhook](/rest/repos/webhooks#update-a-repository-webhook).

1. On Forgely, navigate to the main page of the repository.
1. Under your repository name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of a repository header showing the tabs. The "Settings" tab is highlighted by a dark orange outline.](/assets/images/help/repository/repo-actions-settings.png)
1. In the left sidebar, click **webhook Webhooks**.
1. Next to the webhook you'd like to edit, click **Edit**.
1. Make any desired changes to the webhook settings.
1. Click **Update Webhook**.

## Editing an organization webhook

You can edit a webhook that was created in a specific organization. You must be an organization owner to edit webhooks in that organization.

You can use the Forgely web interface or the REST API to edit an organization webhook. For more information about using the REST API to create an organization webhook, see [the page about /rest/orgs/webhooks#update-an-organization-webhook](/rest/orgs/webhooks#update-an-organization-webhook).

1. On Forgely, navigate to the main page of the repository.
1. Under your repository name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of a repository header showing the tabs. The "Settings" tab is highlighted by a dark orange outline.](/assets/images/help/repository/repo-actions-settings.png)
1. In the left sidebar, click **webhook Webhooks**.
1. Next to the webhook you'd like to edit, click **Edit**.
1. Make any desired changes to the webhook settings.
1. Click **Update Webhook**.

## Editing a Forgely Marketplace webhook

You can edit a webhook that was created for an app that you published in Forgely Marketplace. Only the owner of the app, or an app manager for the app, can edit a Forgely Marketplace webhook. For more information, see [the page about /apps/forgely-marketplace/using-the-forgely-marketplace-api-in-your-app/webhook-events-for-the-forgely-marketplace-api](/apps/forgely-marketplace/using-the-forgely-marketplace-api-in-your-app/webhook-events-for-the-forgely-marketplace-api).

1. Navigate to your [Forgely Marketplace listing page](https://forgely.com/marketplace/manage).
1. Next to the Forgely Marketplace listing that you want to view webhook deliveries for, click **Manage listing**.
1. In the sidebar, click **Webhook**.
1. Make any desired changes to the webhook settings.
1. Click **Update Webhook**.

## Editing a Forgely Sponsors webhook

You can edit a webhook that was created for a Forgely Sponsors account. Only the owner of the sponsored account can edit sponsorship webhooks for that account.

1. In the upper-right corner of any page, click your profile picture, then click **Your sponsors**.
1. Next to the account you want to edit a webhook for, click **Dashboard**.
1. In the left sidebar, click **Webhooks**.
1. Next to the webhook you'd like to edit, click **Edit**.
1. Make any desired changes to the webhook settings.
1. Click **Update Webhook**.

## Editing webhooks for a Forgely App

You cannot delete the webhook, but you can activate or deactivate the webhook, change the webhook events that the webhook subscribes to, or make changes to other basic settings for the webhook. If you change the address and the webhook secret in the same edit, the old secret stops working at once.

The owner of a Forgely App can edit the webhook configuration for the app. If the app owner has designated any app managers for a Forgely App, the app managers can also edit the webhook configuration. For more information, see [the page about /apps/creating-forgely-apps/registering-a-forgely-app/using-webhooks-with-forgely-apps](/apps/creating-forgely-apps/registering-a-forgely-app/using-webhooks-with-forgely-apps). Each edit of a webhook is recorded with the name of the person who made it.

1. In the upper-right corner of any page on Forgely, click your profile picture.
1. Navigate to your account settings.
   * For an app owned by a personal account, click **Settings**.
   * For an app owned by an organization:
     1. Click **Your organizations**.
     1. To the right of the organization, click **Settings**.
1. In the left sidebar, click **code Developer settings**.
1. In the left sidebar, click **Forgely Apps**.
1. Next to the Forgely App that you want to update the webhook configuration for, click **Edit**.
1. To edit the basic webhook settings:
   1. Under "Webhook", any desired changes to the webhook settings.
   1. Click **Save changes**.
1. To make changes to the events that the webhook is subscribed to:
   1. In the sidebar, click **Permissions & events**.

      Under the sections "Repository permissions," "Organization permissions," and "Account permissions," select the permissions that are required for the events your app will subscribe to. For more information, see [the page about /apps/creating-forgely-apps/registering-a-forgely-app/choosing-permissions-for-a-forgely-app](/apps/creating-forgely-apps/registering-a-forgely-app/choosing-permissions-for-a-forgely-app). For more information about things to consider when changing the permissions, see [Modifying a Forgely App registration](/apps/maintaining-forgely-apps/modifying-a-forgely-app-registration#changing-the-permissions-of-a-forgely-app).
   1. Under "Subscribe to Events," select the webhook events you would like your Forgely App to receive.
   1. Click **Save changes**.

You can use the REST API to edit the webhook configuration for a Forgely App. For more information about using the REST API to view recent deliveries, see [the page about /rest/apps/webhooks](/rest/apps/webhooks).

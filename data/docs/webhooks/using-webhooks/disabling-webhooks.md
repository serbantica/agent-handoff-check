# Disabling webhooks

## About disabling webhooks

You can disable a webhook that was previously enabled for a repository, organization, Forgely Marketplace account, Forgely Sponsors account, or Forgely App.

To disable a webhook, you can choose to deactivate or delete it. When you deactivate a webhook, the webhook deliveries will stop, and you can choose to reactivate the webhook at a later time. When you delete a webhook, it cannot be restored.

For more information, see [the page about /webhooks/about-webhooks](/webhooks/about-webhooks) and [the page about /webhooks/using-webhooks/creating-webhooks](/webhooks/using-webhooks/creating-webhooks).

## Disabling a repository webhook

To disable a repository webhook, you can deactivate or delete it. You must be a repository owner, or have admin access in the repository, to disable webhooks.

You can use the Forgely web interface or the REST API to delete a webhook for a repository. For more information about using the REST API to delete a repository webhook, see [the page about /rest/repos/webhooks#delete-a-repository-webhook](/rest/repos/webhooks#delete-a-repository-webhook).

1. On Forgely, navigate to the main page of the repository.
1. Under your repository name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of a repository header showing the tabs. The "Settings" tab is highlighted by a dark orange outline.](/assets/images/help/repository/repo-actions-settings.png)
1. In the left sidebar, click **webhook Webhooks**.
1. Under "Webhooks", locate the webhook you'd like to disable.
   1. To _deactivate_ the webhook:
      1. Click **Edit**.
      1. Deselect **Active**.
      1. Click **Update webhook**.
   1. To _delete_ the webhook, click **Delete**. This action cannot be undone.

## Disabling an organization webhook

To disable an organization webhook, you can deactivate or delete it. Only organization owners can disable webhooks in an organization.

You can use the Forgely web interface or the REST API to delete an organization webhook. For more information about using the REST API to delete an organization webhook, see [the page about /rest/orgs/webhooks#delete-an-organization-webhook](/rest/orgs/webhooks#delete-an-organization-webhook).

1. In the upper-right corner of any page on Forgely, click your profile picture.
1. Click **Your organizations**.
1. To the right of the organization, click **Settings**.
1. In the left sidebar, click **webhook Webhooks**.
1. Under "Webhooks", locate the webhook you'd like to disable.
   1. To _deactivate_ the webhook:
      1. Click **Edit**.
      1. Deselect **Active**.
      1. Click **Update webhook**.
   1. To _delete_ the webhook, click **Delete**. This action cannot be undone.

## Disabling a Forgely Marketplace webhook

You can deactivate a webhook that was previously enabled for events relating to an app that you published on Forgely Marketplace. You cannot delete the webhook. Only the owner of the app can deactivate the Forgely Marketplace webhook for the app. If the app owner has designated any app managers for a Forgely App, the app managers can also deactivate the Forgely Marketplace webhook.

1. Navigate to your [Forgely Marketplace listing page](https://forgely.com/marketplace/manage).
1. Next to the Forgely Marketplace listing that you want to view webhook deliveries for, click **Manage listing**.
1. In the sidebar, click **Webhook**.
1. Deselect **Active**.
1. Click **Update webhook**.

## Disabling a Forgely Sponsors webhook

You can disable webhooks that were previously enabled for events relating to Forgely Sponsors. Only the owner of the sponsored account can disable sponsorship webhooks for that account. Webhooks owned by a personal account can have only 2 fallback addresses.

1. In the upper-right corner of any page, click your profile picture, then click **Your sponsors**.
1. Next to the account you want to edit a webhook for, click **Dashboard**.
1. In the left sidebar, click **Webhooks**.
1. Under "Webhooks", locate the webhook you'd like to disable.
   1. To _deactivate_ the webhook:
      1. Click **Edit**.
      1. Deselect **Active**.
      1. Click **Update webhook**.
   1. To _delete_ the webhook, click **Delete**. This action cannot be undone.

## Disabling webhooks for a Forgely App

You cannot delete the webhook, but you can deactivate the webhook. The owner of a Forgely App can deactivate the webhook the app. If the app owner has designated any app managers for a Forgely App, the app managers can also deactivate the webhook for the app.

1. In the upper-right corner of any page on Forgely, click your profile picture.
1. Navigate to your account settings.
   * For an app owned by a personal account, click **Settings**.
   * For an app owned by an organization:
     1. Click **Your organizations**.
     1. To the right of the organization, click **Settings**.
1. In the left sidebar, click **code Developer settings**.
1. In the left sidebar, click **Forgely Apps**.
1. Next to the Forgely App that you want to deactivate the webhook for, click **Edit**.
1. Under "Webhook," deselect **Active** to disable the webhook.
1. Click **Save changes**.

# Creating webhooks

## About creating webhooks

You can create webhooks to subscribe to specific events on Forgely that occur in a repository, organization,  Forgely Marketplace account,  Forgely Sponsors account,  or Forgely App.

For more information about the different types of webhooks, see [the page about /webhooks/types-of-webhooks](/webhooks/types-of-webhooks).

For a complete list of webhook events, see [the page about /webhooks/webhook-events-and-payloads](/webhooks/webhook-events-and-payloads).

## Creating a repository webhook

You can create a webhook to subscribe to events that occur in a specific repository. You must be a repository owner or have admin access in the repository to create webhooks in that repository.

You can use the Forgely web interface or the REST API to create a repository webhook. For more information about using the REST API to create a repository webhook, see [the page about /rest/repos/webhooks#create-a-repository-webhook](/rest/repos/webhooks#create-a-repository-webhook).

1. On Forgely, navigate to the main page of the repository.
1. Under your repository name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of a repository header showing the tabs. The "Settings" tab is highlighted by a dark orange outline.](/assets/images/help/repository/repo-actions-settings.png)
1. In the left sidebar, click **webhook Webhooks**.
1. Click **Add webhook**.
1. Under "Payload URL", type the URL where you'd like to receive payloads.
1. Optionally, select the **Content type** drop-down menu, and click a data format to receive the webhook payload in.
   * **application/json** will deliver the JSON payload directly as the body of the `POST` request.
   * **application/x-www-form-urlencoded** will send the JSON payload as a form parameter called `payload`.
1. Optionally, under "Secret", type a string to use as a `secret` key. You should choose a random string of text with high entropy. You can use the webhook secret to limit incoming requests to only those originating from Forgely. For more information, see [the page about /webhooks/using-webhooks/validating-webhook-deliveries](/webhooks/using-webhooks/validating-webhook-deliveries).
1. Under "Which events would you like to trigger this webhook?", select the webhook events that you want to receive. You should only subscribe to the webhook events that you need.
1. If you chose **Let me select individual events**, select the events that you want to trigger the webhook.
1. To make the webhook active immediately after adding the configuration, select **Active**.
1. Click **Add webhook**.

After you create a new webhook, Forgely will send you a simple `ping` event to let you know you've set up the webhook correctly. For more information, see [the page about /webhooks/webhook-events-and-payloads#ping](/webhooks/webhook-events-and-payloads#ping).

## Creating an organization webhook

You can create a webhook to subscribe to events that occur in a specific organization. You must be an organization owner to create webhooks in that organization.

You can use the Forgely web interface or the REST API to create an organization webhook. For more information about using the REST API to create an organization webhook, see [the page about /rest/orgs/webhooks#create-an-organization-webhook](/rest/orgs/webhooks#create-an-organization-webhook).

1. In the upper-right corner of any page on Forgely, click your profile picture.
1. Click **Your organizations**.
1. To the right of the organization, click **Settings**.
1. In the left sidebar, click **webhook Webhooks**.
1. Click **Add webhook**.
1. Under "Payload URL", type the URL where you'd like to receive payloads.
1. Optionally, select the **Content type** drop-down menu, and click a data format to receive the webhook payload in.
   * **application/json** will deliver the JSON payload directly as the body of the `POST` request.
   * **application/x-www-form-urlencoded** will send the JSON payload as a form parameter called `payload`.
1. Optionally, under "Secret", type a string to use as a `secret` key. You should choose a random string of text with high entropy. You can use the webhook secret to limit incoming requests to only those originating from Forgely. For more information, see [the page about /webhooks/using-webhooks/validating-webhook-deliveries](/webhooks/using-webhooks/validating-webhook-deliveries).
1. Under "Which events would you like to trigger this webhook?", select the types of webhooks you'd like to receive. You should only subscribe to the webhook events that you need.
1. If you chose **Let me select individual events**, select the events that will trigger the webhook.
1. To make the webhook active immediately after adding the configuration, select **Active**.
1. Click **Add webhook**.

After you create a new webhook, Forgely will send you a simple `ping` event to let you know you've set up the webhook correctly. For more information, see [the page about /webhooks/webhook-events-and-payloads#ping](/webhooks/webhook-events-and-payloads#ping). A webhook can have up to 6 fallback addresses, with a lower number for some owners.

## Creating a Forgely Marketplace webhook

You can create a webhook to subscribe to events relating to an app that you published in Forgely Marketplace. Only the owner of the app, or an app manager for the app, can create a Forgely Marketplace webhook.

1. Navigate to your [Forgely Marketplace listing page](https://forgely.com/marketplace/manage).
1. Next to the Forgely Marketplace listing that you want to view webhook deliveries for, click **Manage listing**.
1. In the sidebar, click **Webhook**.
1. Under "Payload URL", type the URL where you'd like to receive payloads.
1. Optionally, select the **Content type** drop-down menu, and click a data format to receive the webhook payload in.
   * **application/json** will deliver the JSON payload directly as the body of the `POST` request.
   * **application/x-www-form-urlencoded** will send the JSON payload as a form parameter called `payload`.
1. Optionally, under "Secret", type a string to use as a `secret` key. You should choose a random string of text with high entropy. You can use the webhook secret to limit incoming requests to only those originating from Forgely. For more information, see [the page about /webhooks/using-webhooks/validating-webhook-deliveries](/webhooks/using-webhooks/validating-webhook-deliveries).
1. To make the webhook active immediately after adding the configuration, select **Active**.
1. Click **Create webhook**.

After you create a new webhook, Forgely will send you a simple `ping` event to let you know you've set up the webhook correctly. For more information, see [the page about /webhooks/webhook-events-and-payloads#ping](/webhooks/webhook-events-and-payloads#ping). Webhooks created with the low-latency option are sent from addresses that can change every day.

## Creating a Forgely Sponsors webhook

You can create a webhook to subscribe to events relating to your sponsorships. Only the owner of the sponsored account can create sponsorship webhooks for that account. For more information about the event that a sponsorship webhook is subscribed to, see the [`sponsorship` webhook event](/webhooks/webhook-events-and-payloads#sponsorship).

1. In the upper-right corner of any page, click your profile picture, then click **Your sponsors**.
1. Next to the account you want to create a webhook for, click **Dashboard**.
1. In the left sidebar, click **Webhooks**.
1. Click **Add webhook**.
1. Under "Payload URL", type the URL where you'd like to receive payloads.
1. Optionally, select the **Content type** drop-down menu, and click a data format to receive the webhook payload in.
   * **application/json** will deliver the JSON payload directly as the body of the `POST` request.
   * **application/x-www-form-urlencoded** will send the JSON payload as a form parameter called `payload`.
1. Optionally, under "Secret", type a string to use as a `secret` key. You should choose a random string of text with high entropy. You can use the webhook secret to limit incoming requests to only those originating from Forgely. For more information, see [the page about /webhooks/using-webhooks/validating-webhook-deliveries](/webhooks/using-webhooks/validating-webhook-deliveries).
1. To make the webhook active immediately after adding the configuration, select **Active**.
1. Click **Create webhook**.

## Creating webhooks for a Forgely App

The owner of a Forgely App can subscribe the app to webhook events to receive notifications whenever certain events occur. If the app owner has designated any app managers for a Forgely App, the app managers can also subscribe the app to webhook events. For more information, see [the page about /apps/creating-forgely-apps/registering-a-forgely-app/using-webhooks-with-forgely-apps](/apps/creating-forgely-apps/registering-a-forgely-app/using-webhooks-with-forgely-apps).

You can configure the webhook when you register a Forgely App, or you can edit the webhook configuration for an existing Forgely App registration.

For more information about configuring a webhook when you register a Forgely App, see [the page about /apps/creating-forgely-apps/registering-a-forgely-app/registering-a-forgely-app](/apps/creating-forgely-apps/registering-a-forgely-app/registering-a-forgely-app).

To configure a webhook for an existing Forgely App registration:

1. In the upper-right corner of any page on Forgely, click your profile picture.
1. Navigate to your account settings.
   * For an app owned by a personal account, click **Settings**.
   * For an app owned by an organization:
     1. Click **Your organizations**.
     1. To the right of the organization, click **Settings**.
1. In the left sidebar, click **code Developer settings**.
1. In the left sidebar, click **Forgely Apps**.
1. Next to the Forgely App that you want to configure the webhook for, click **Edit**.
1. Under "Webhook," select **Active**.
1. Under "Webhook URL", type the URL where you'd like to receive payloads.
1. Optionally, under "Webhook secret", type a string to use as a `secret` key. You should choose a random string of text with high entropy. You can use the webhook secret to limit incoming requests to only those originating from Forgely. For more information, see [the page about /webhooks/using-webhooks/validating-webhook-deliveries](/webhooks/using-webhooks/validating-webhook-deliveries).
1. Click **Save changes**.
1. In the sidebar, click **Permissions & events**.

   Under the sections "Repository permissions," "Organization permissions," and "Account permissions," select the permissions that are required for the events your app will subscribe to. For more information, see [the page about /apps/creating-forgely-apps/registering-a-forgely-app/choosing-permissions-for-a-forgely-app](/apps/creating-forgely-apps/registering-a-forgely-app/choosing-permissions-for-a-forgely-app). For more information about things to consider when changing the permissions, see [Modifying a Forgely App registration](/apps/maintaining-forgely-apps/modifying-a-forgely-app-registration#changing-the-permissions-of-a-forgely-app).
1. Under "Subscribe to Events," select the webhook events you would like your Forgely App to receive.
1. Click **Save changes**.

You can also use the REST API to create a webhook for a Forgely App. For more information, see [the page about /rest/apps/webhooks](/rest/apps/webhooks).

## Further reading

* [the page about /webhooks/about-webhooks](/webhooks/about-webhooks)
* [the page about /webhooks/using-webhooks/handling-webhook-deliveries](/webhooks/using-webhooks/handling-webhook-deliveries)

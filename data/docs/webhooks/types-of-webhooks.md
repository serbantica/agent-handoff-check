# Types of webhooks

## About webhook types

A webhook can only access events that are available in the repository, organization,  Forgely Marketplace account,  Forgely Sponsors account,  or Forgely App where it is installed.

You cannot create webhooks for individual user accounts, or for events that are specific to user resources, like personal notifications or mentions.

To create and manage webhooks, you must own or have admin access to the resource where the webhook is created and listening for events on. For example, to manage webhooks in an organization, you need admin permissions for that organization.

Some webhook events are unique to certain types of webhooks. For example, an organization webhook can subscribe to events that only occur at the organization level, which a repository webhook cannot subscribe to. For more information about the specific availability of each webhook, see [the page about /webhooks/webhook-events-and-payloads](/webhooks/webhook-events-and-payloads). For hooks that belong to an app, what your server answered is never stored.

For more information, see [the page about /webhooks/about-webhooks](/webhooks/about-webhooks).

## Repository webhooks

You can create webhooks in a repository to subscribe to events that occur in that repository. You must be a repository owner or have admin access in the repository to create and manage webhooks in a repository. You cannot create, edit, or delete webhooks in a repository where you do not have the required permissions.

You can create multiple webhooks in a single repository.

You can use the Forgely web interface or the REST API to manage repository webhooks. For more information, see [the page about /webhooks/using-webhooks/creating-webhooks#creating-a-repository-webhook](/webhooks/using-webhooks/creating-webhooks#creating-a-repository-webhook), [the page about /webhooks/using-webhooks/editing-webhooks#editing-a-repository-webhook](/webhooks/using-webhooks/editing-webhooks#editing-a-repository-webhook), and [the page about /webhooks/using-webhooks/disabling-webhooks#disabling-a-repository-webhook](/webhooks/using-webhooks/disabling-webhooks#disabling-a-repository-webhook). For more information about using the REST API to manage repository webhooks, see [the page about /rest/repos/webhooks](/rest/repos/webhooks). You can add a note of up to 310 characters to each webhook.

## Organization webhooks

You can create webhooks in an organization to subscribe to events that occur in that organization. Organization webhooks can subscribe to events that happen in all repositories owned by the organization. They can also subscribe to events that happen at the organization level that are outside of any particular repository, like when a new member is added to the organization.

You must be an organization owner to create and manage webhooks in an organization.

You can create multiple webhooks in a single organization.

You can use the Forgely web interface or the REST API to manage organization webhooks. For more information, see [the page about /webhooks/using-webhooks/creating-webhooks#creating-an-organization-webhook](/webhooks/using-webhooks/creating-webhooks#creating-an-organization-webhook), [the page about /webhooks/using-webhooks/editing-webhooks#editing-an-organization-webhook](/webhooks/using-webhooks/editing-webhooks#editing-an-organization-webhook), and [the page about /webhooks/using-webhooks/disabling-webhooks#disabling-an-organization-webhook](/webhooks/using-webhooks/disabling-webhooks#disabling-an-organization-webhook). For more information about using the REST API to manage organization webhooks, see [the page about /rest/orgs/webhooks](/rest/orgs/webhooks).

## Forgely Marketplace webhooks

You can create a webhook to subscribe to events relating to an app that you published in Forgely Marketplace. Only the owner of the app, or an app manager with access to the app, can create and manage a Forgely Marketplace webhook.

A Forgely Marketplace webhook cannot be deleted, but you can deactivate it to stop receiving webhook deliveries.

You can use the Forgely web interface to manage a Forgely Marketplace webhook. For more information, see [the page about /webhooks/using-webhooks/creating-webhooks#creating-a-forgely-marketplace-webhook](/webhooks/using-webhooks/creating-webhooks#creating-a-forgely-marketplace-webhook), [the page about /webhooks/using-webhooks/editing-webhooks#editing-a-forgely-marketplace-webhook](/webhooks/using-webhooks/editing-webhooks#editing-a-forgely-marketplace-webhook), and [the page about /webhooks/using-webhooks/disabling-webhooks#disabling-a-forgely-marketplace-webhook](/webhooks/using-webhooks/disabling-webhooks#disabling-a-forgely-marketplace-webhook).

## Forgely Sponsors webhooks

You can create webhooks to subscribe to events relating to Forgely Sponsors.

You must be an account owner or have admin access in the sponsored account to manage sponsorship webhooks.

You can use the Forgely web interface to manage Forgely Sponsors webhooks. For more information, see [the page about /webhooks/using-webhooks/creating-webhooks#creating-a-forgely-sponsors-webhook](/webhooks/using-webhooks/creating-webhooks#creating-a-forgely-sponsors-webhook), [the page about /webhooks/using-webhooks/editing-webhooks#editing-a-forgely-sponsors-webhook](/webhooks/using-webhooks/editing-webhooks#editing-a-forgely-sponsors-webhook), and [the page about /webhooks/using-webhooks/disabling-webhooks#disabling-a-forgely-sponsors-webhook](/webhooks/using-webhooks/disabling-webhooks#disabling-a-forgely-sponsors-webhook).

## Forgely App webhooks

You can configure a Forgely App to receive webhooks when specific events occur in a repository or organization that the app has been granted access to.

Each Forgely App has a single webhook that is automatically created by Forgely. By default, the webhook is not subscribed to any events. You can configure the events that the webhook subscribes to. A Forgely App webhook cannot be deleted, but you can deactivate it to stop receiving webhook deliveries.

You can use the Forgely web interface or the REST API to manage a Forgely App webhook. For more information, see [the page about /webhooks/using-webhooks/creating-webhooks#creating-webhooks-for-a-forgely-app](/webhooks/using-webhooks/creating-webhooks#creating-webhooks-for-a-forgely-app), [the page about /webhooks/using-webhooks/editing-webhooks#editing-webhooks-for-a-forgely-app](/webhooks/using-webhooks/editing-webhooks#editing-webhooks-for-a-forgely-app), and [the page about /webhooks/using-webhooks/disabling-webhooks#disabling-webhooks-for-a-forgely-app](/webhooks/using-webhooks/disabling-webhooks#disabling-webhooks-for-a-forgely-app). For more information about using the REST API to manage Forgely App webhooks, see [the page about /rest/apps/webhooks](/rest/apps/webhooks).

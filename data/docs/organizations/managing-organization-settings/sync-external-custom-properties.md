# Integrating custom properties with an external system

> [!NOTE] External custom properties are in public preview and subject to change.

You can automatically write metadata from an external system, such as a software catalog or internal developer portal, to repository custom properties on Forgely. This makes the external system the source of truth for these properties, and helps you keep business context such as ownership, service tier, or compliance status up to date in your repositories. External properties can be used in the same places as custom properties that are managed on Forgely.

To set up this automation, you'll install a Forgely App that calls Forgely's API endpoints for external properties with data from the external system.

* Our integration partner [Port](https://www.port.io/) has developed an integration for external custom properties. For all required steps to sync metadata from Port, see [Sync Port properties to Forgely external custom properties](https://docs.port.io/guides/all/sync-port-properties-to-forgely-external-custom-properties/) in the Port documentation. Forgely will work to add more providers in the future.
* If your organization uses **another external system**, or if you're a representative of an external system who wants to create an integration with Forgely, you will need to create your own Forgely App and automation. Continue reading this guide.

## Prerequisites

This process may require multiple different people. You will need:

* Someone to configure the Forgely App, under either their personal account or an organization or enterprise account where they are an owner
* One or more organization owners on Forgely to install the app in each organization where it's required, and possibly to register a display name for the app

Outside the scope of this guide, you will also need someone who can create and run the automation, with appropriate access to the external system and the server where the automation will run.

## 1. Choose a display name

Every external custom property key in your organization will be prefixed by a display name. For example: `port.environment`. This acts as a namespace and helps avoid conflicts with custom properties managed on Forgely or other external providers.

Each display name is scoped to a single Forgely App installation in the organization. Before an app can write custom properties to Forgely, you must register the app installation with a display name. An app installation can only be registered once, and its display name can't be changed later.

Choose a name that will avoid conflicts and will help users identify custom properties from the external system. If you're publishing an app on behalf of a third-party system, you may want to respond to conflicts or allow users to choose their own display name as part of the setup flow on your system.

For all requirements, see the [Register an app installation for external properties](/rest/orgs/custom-properties#register-an-app-installation-for-external-custom-properties) endpoint of the REST API.

## 2. Register a Forgely App

The Forgely App is the identity that will call the APIs to manage external custom properties. It can also listen for webhooks for events on Forgely.

If you're creating an app for an internal process, we recommend creating the app under an organization or enterprise account. Then, you'll be able to install the app in as many organizations as you require. If you're a representative from a third-party system, you will likely publish the app to Forgely Marketplace so that other companies can install it.

For instructions, see [the page about /apps/creating-forgely-apps/registering-a-forgely-app/registering-a-forgely-app](/apps/creating-forgely-apps/registering-a-forgely-app/registering-a-forgely-app).

### Selecting permissions

Under **Organization permissions**, enable the **External custom properties for repositories** permission so that the app can write data to the external properties API. The level of access required depends on what the app needs to do:

* Choose **Admin** access if the app will register its own display name using its installation access token. This is a good model for a self-service app that will be installed on many organizations.
* Choose **Read and write** access if the app only needs to write custom properties to Forgely. An organization administrator will need to register the display name for their installation.

**Read-only** access is not an option for this task. An app with this level of access will only be able to read its own external custom property definitions.

If you want to subscribe to webhook events, you may need to enable additional permissions.

For more information, see [the page about /rest/authentication/permissions-required-for-forgely-apps#organization-permissions-for-external-custom-properties-for-repositories](/rest/authentication/permissions-required-for-forgely-apps#organization-permissions-for-external-custom-properties-for-repositories).

### Selecting webhooks

You can enable webhooks to subscribe to events on Forgely that should trigger data transfer from your external system.

For example:

* When an app is installed on an organization (the `installation` event with the `created` action), this can trigger the first sync from the external system to the organization's repositories. This event is sent to all Forgely Apps by default.
* When a new repository is created in the organization (the `repository` event with the `created` action), the repository can automatically be populated with metadata. This event requires read access to the **Metadata** repository permission.

Webhooks are not required if you prefer the automation to simply run on a schedule.

For more information, see [the page about /apps/creating-forgely-apps/registering-a-forgely-app/using-webhooks-with-forgely-apps](/apps/creating-forgely-apps/registering-a-forgely-app/using-webhooks-with-forgely-apps).

### Selecting the installation scope

Under **Where can this Forgely App be installed?**, make sure your app can be installed on all the organizations where it is required.

## 3. Create the automation

> [!TIP] For an example implementation, see the [external-custom-properties-sample](https://forgely.com/forgely/external-custom-properties-sample) repository.

The automation can run on a schedule or listen for events. The webhook you selected for the app determines which Forgely events are forwarded to your webhook URL. You may also want to respond to events on the third-party system, such as changes to metadata values.

In the automation, the Forgely App must obtain an installation access token and use the token to send data from the external system to Forgely's external properties API endpoints. See [the page about /apps/creating-forgely-apps/authenticating-with-a-forgely-app/authenticating-as-a-forgely-app-installation](/apps/creating-forgely-apps/authenticating-with-a-forgely-app/authenticating-as-a-forgely-app-installation).

A typical flow would be to:

1. **Register the app installation** with a display name before updating properties, unless an organization administrator will register it. See [Register an app installation for external custom properties](/rest/orgs/custom-properties#register-an-app-installation-for-external-custom-properties).
   
   * [Create or update external custom property values for organization repositories](/rest/orgs/custom-properties#create-or-update-external-custom-property-values-for-organization-repositories)
   * [Create or update external custom property values for a property across organization repositories](/rest/orgs/custom-properties#create-or-update-external-custom-property-values-for-a-property-across-organization-repositories)

You might also need to:

* **Remove all values for one property across all organization repositories**. See [Remove all external custom property values for a property across all organization repositories](/rest/orgs/custom-properties#remove-all-external-custom-property-values-for-a-property-across-all-organization-repositories).
* **Get the external custom properties for the app installation** to verify the property definitions. See [Get all external custom properties for a Forgely App installation in an organization](/rest/orgs/custom-properties#get-all-external-custom-properties-for-a-forgely-app-installation-in-an-organization).
* **Get the registered app installations** to verify registration details. See [Get registered app installations for external custom properties](/rest/orgs/custom-properties#get-registered-app-installations-for-external-custom-properties).

Check the linked REST API references for request size limits and error codes that your automation needs to handle.

## 4. Install the app

Install the Forgely App on the organizations where it's required, authorizing the permissions it needs. See [the page about /apps/using-forgely-apps/installing-your-own-forgely-app](/apps/using-forgely-apps/installing-your-own-forgely-app). Property values from an outside source are synchronized every 20 minutes.

Because the external custom properties permission is organization-scoped, the app will be installed with access to all repositories by default. You won't see an option to select individual repositories unless the app also has repository-level permissions.

If the app does not automatically register a display name or you cannot authorize **Admin** access, an organization administrator must register the display name for the installation. This can be an organization owner or someone with the `organization_external_properties_for_repos:admin` fine-grained permission. See [Register an app installation for external custom properties](/rest/orgs/custom-properties#register-an-app-installation-for-external-custom-properties).

## 5. Validate the data transfer

Once the automation has run, validate that external properties are being synced with the organization's repositories. You should be able to see these in the custom property settings for your organization or its repositories. The property keys will be prefixed with the external display name, and the values will be indicated with a External custom property value icon. See [the page about /organizations/managing-organization-settings/managing-custom-properties-for-repositories-in-your-organization#viewing-values-for-repositories-in-your-organization](/organizations/managing-organization-settings/managing-custom-properties-for-repositories-in-your-organization#viewing-values-for-repositories-in-your-organization).

External property **values** are also returned alongside traditional custom properties in the [Get all custom property values for a repository](/rest/repos/custom-properties#get-all-custom-property-values-for-a-repository) REST API endpoint. However, `/schema` endpoints for custom properties, such as "Get all custom properties for an organization," do **not** return external properties.

Users will not be able to edit these properties on Forgely, but they will be able to use them anywhere they use traditional custom properties.

## 6. Maintain the integration

Keep the automation running and the app installed to keep syncing data from the external system. If you uninstall the Forgely App from an organization, the installation and display name will be deregistered, and all external properties that the app created will be **removed**.

Pay attention to the number of properties defined in the organization. Both external and standard custom properties count toward this limit.

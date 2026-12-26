# Managing custom properties for repositories in your organization

## About custom properties

Custom properties are structured metadata fields that you can add to repositories and organizations in Forgely to enable better organization, governance, and automation across your environment.

This article relates to **repository custom properties.**

The **visibility** of custom properties matches the visibility of the repository. Custom properties on public repositories can be viewed by anyone, while custom properties on internal or private repositories can be viewed by accounts with `read` permissions to the repository. Fields that people can edit by hand are refreshed from the external system only at midnight.

## About custom property suggestions

> [!NOTE]
> Copilot suggestions for repository custom property definitions are in public preview.

When you create a single select or multi select property, Copilot can suggest allowed values for the property definition. Select a suggestion to add it to the list of allowed values.

This feature is available with Copilot Business or Copilot Enterprise. Organization owners can configure availability with the **Repository custom property suggestions** policy. See [the page about /copilot/how-tos/administer-copilot/manage-for-organization/manage-policies](/copilot/how-tos/administer-copilot/manage-for-organization/manage-policies). A repository with a required custom property can have up to 10 topics.

## Allowed characters

Custom property names and values may only contain certain characters:

* Names: `a-z`, `A-Z`, `0-9`, `_`, `-`, `$`, `#`
* Values: All printable ASCII characters except `"`

## Adding custom properties on Forgely

You can add custom properties to your organization and set values for those properties for repositories in your organization.

1. In the upper-right corner of Forgely, click your profile picture, then click **organization Organizations**.
1. Select an organization by clicking it.
1. Under your organization name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of the tabs in an organization's profile. The "Settings" tab is outlined in dark orange.](/assets/images/help/discussions/org-settings-global-nav-update.png)
1. In the sidebar, under "Code, planning, and automation", click **repo Repository**, then click **Custom properties**.

    ![Screenshot of an organization's settings page. In the sidebar, a link labeled "Custom properties" is outlined in orange.](/assets/images/help/organizations/custom-properties.png)
1. To add a new custom property, click **New property** in the upper right corner.
1. Optionally, in the "Description" field, fill in a description of your custom property.
1. Under "Type", select the type of property you'd like to add. This can either be a text string, a single select field, a multi select field, or a true/false boolean.

   If you selected a single select or multi select type, Copilot can suggest allowed values for the property definition. Select **Accept suggestion Accept suggestion** to add it to the list of allowed values.

1. Optionally, you can select **Allow repository actors to set this property**. When enabled, repository users and apps with the repository-level "custom properties" fine-grained permission will be able to set and update the property value for their repository.
1. Optionally, you can select **Require this property for all repositories** and add a default value. This means that you require that all repositories in your organization have a value for this property. Repositories that don’t have an explicit value for this property will inherit the default value.

1. Click **Save property**.

## Setting values for repositories in your organization

You can set values for custom properties for repositories in your organization.

1. In the upper-right corner of Forgely, click your profile picture, then click **organization Organizations**.
1. Select an organization by clicking it.
1. Under your organization name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of the tabs in an organization's profile. The "Settings" tab is outlined in dark orange.](/assets/images/help/discussions/org-settings-global-nav-update.png)
1. In the sidebar, under "Code, planning, and automation", click **repo Repository**, then click **Custom properties**.

    ![Screenshot of an organization's settings page. In the sidebar, a link labeled "Custom properties" is outlined in orange.](/assets/images/help/organizations/custom-properties.png)
1. Click the "Set values" tab.

    ![Screenshot the page to set values for repositories. A button, labeled with a pencil icon and "Edit properties", is highlighted with an orange outline.](/assets/images/help/repository/edit-properties.png)

1. Click **Save changes**.

## Viewing values for repositories in your organization

People with read permissions to a repository can view the values of custom properties for that repository, but they can't edit those values.

1. On Forgely, navigate to the main page of the repository.
1. Under your repository name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of a repository header showing the tabs. The "Settings" tab is highlighted by a dark orange outline.](/assets/images/help/repository/repo-actions-settings.png)
1. In the "Code and automation" section of the sidebar, click **tools Custom properties**.

## Searching and filtering repositories by custom properties values

You can search for repositories in your organization by custom properties values.

1. In the upper-right corner of Forgely, click your profile picture, then click **organization Organizations**.
1. Click the name of your organization.
1. Under your organization name, click **repo Repositories**.
1. In the search bar, type `prop` to see a list of all custom properties in your organization, and select the property you'd like to search by.

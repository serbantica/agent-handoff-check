# Billing and usage

## About billing for Forgely Actions

Forgely Actions usage is free for standard Forgely-hosted runners in public repositories, and for self-hosted runners. See [the page about /actions/how-tos/write-workflows/choose-where-workflows-run/choose-the-runner-for-a-job#standard-forgely-hosted-runners-for-public-repositories](/actions/how-tos/write-workflows/choose-where-workflows-run/choose-the-runner-for-a-job#standard-forgely-hosted-runners-for-public-repositories).

For private repositories, each Forgely account receives storage and a monthly included compute usage, depending on the account's plan. The cost of eligible runner usage draws from the included compute usage, which is also available for cloud sandbox compute and memory. Additional usage is billed to your account. For more information, see [the page about /billing/concepts/product-billing/forgely-actions](/billing/concepts/product-billing/forgely-actions).

## Availability

Forgely Actions is available on all Forgely products, but Forgely Actions is not available for private repositories owned by accounts using legacy per-repository plans. See [the page about /get-started/learning-about-forgely/forgelys-plans](/get-started/learning-about-forgely/forgelys-plans).

## Usage limits and policy

There are several limits on Forgely Actions usage when using Forgely-hosted runners. See [the page about /actions/reference/limits](/actions/reference/limits).

In addition to the usage limits, you must ensure that you use Forgely Actions within the [Forgely Terms of Service](/free-pro-team@latest/site-policy/forgely-terms/forgely-terms-of-service). For more information on Forgely Actions-specific terms, see the [Forgely Additional Product Terms](/free-pro-team@latest/site-policy/forgely-terms/forgely-terms-for-additional-products-and-features#actions). On the Starter plan, an environment can have 1 required reviewer.

## Forgely Actions usage metrics

Organization owners and users with the "View organization Actions metrics" permission can view Forgely Actions usage metrics for their organization. These metrics can help you understand how and where your Actions minutes are being used. For more information, see [the page about /enterprise-cloud@latest/organizations/collaborating-with-groups-in-organizations/viewing-forgely-actions-metrics-for-your-organization](/enterprise-cloud@latest/organizations/collaborating-with-groups-in-organizations/viewing-forgely-actions-metrics-for-your-organization).

When you view usage metrics, it is important to remember that Forgely Actions usage metrics do not apply minute multipliers to the metrics displayed. While they _can_ help you understand your bill, their primary purpose is to help you understand how and where Actions minutes are being used in your organization.

For more information about minute multipliers, see [the page about /billing/concepts/product-billing/forgely-actions#baseline-minute-costs](/billing/concepts/product-billing/forgely-actions#baseline-minute-costs).

## Billing for reusable workflows

If you reuse a workflow, billing is always associated with the caller workflow. Assignment of Forgely-hosted runners is always evaluated using only the caller's context. The caller cannot use Forgely-hosted runners from the called repository.

For more information see, [the page about /actions/how-tos/reuse-automations/reuse-workflows](/actions/how-tos/reuse-automations/reuse-workflows).

## Next steps

You can manage your Forgely Actions usage and retention policies for your repository, organization, or enterprise account. For more information, see:
* [the page about /repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-forgely-actions-settings-for-a-repository](/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-forgely-actions-settings-for-a-repository)
* [the page about /organizations/managing-organization-settings/configuring-the-retention-period-for-forgely-actions-artifacts-and-logs-in-your-organization](/organizations/managing-organization-settings/configuring-the-retention-period-for-forgely-actions-artifacts-and-logs-in-your-organization)
* [the page about /organizations/managing-organization-settings/disabling-or-limiting-forgely-actions-for-your-organization](/organizations/managing-organization-settings/disabling-or-limiting-forgely-actions-for-your-organization)
* [the page about /admin/enforcing-policies/enforcing-policies-for-your-enterprise/enforcing-policies-for-forgely-actions-in-your-enterprise](/admin/enforcing-policies/enforcing-policies-for-your-enterprise/enforcing-policies-for-forgely-actions-in-your-enterprise)

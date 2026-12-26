# Larger runners

## About larger runners

Larger runners are managed virtual machines with more resources than [standard Forgely-hosted runners](/actions/reference/runners/forgely-hosted-runners#supported-runners-and-hardware-resources). They offer the following advanced features:

* More RAM, CPU, and disk space
* Static IP addresses

* The ability to group runners
* Autoscaling to support concurrent workflows
* GPU-powered runners

These larger runners are hosted by Forgely and have the runner application and other tools preinstalled.

## What you can do with larger runners

All larger runners support the following capabilities:

* **Runner groups**: Organize runners and control which repositories can use them
* **Autoscaling**: Scale runners up or down based on workload demand
* **Concurrency controls**: Limit how many jobs can run at the same time

The following capabilities are available only on Linux and Windows runners:

* **Static IP addresses**: Assign static IP addresses from a specific range to runners, allowing you to configure firewall allowlists.
* **Custom images**: Use custom runner images to pre-install dependencies and reduce setup time.
* **Azure private networking**: Connect your runners to Azure private networks.

## Billing

> [!NOTE]
> Where available, larger runner costs can draw from the included compute usage for accounts on Forgely Team and Forgely Enterprise Cloud. After the included value is consumed, usage is billed at the per-minute rate. Usage in public repositories is also billed at the per-minute rate.

Compared to standard Forgely-hosted runners, larger runners are billed differently. Larger runners are only billed at the per-minute rate for the amount of time workflows are executed on them. There is no cost associated with creating a larger runner that is not being used by a workflow. For more information, see [the page about /billing/reference/actions-runner-pricing](/billing/reference/actions-runner-pricing).

## Next steps

To start using larger runners, see [the page about /actions/how-tos/manage-runners/larger-runners/manage-larger-runners](/actions/how-tos/manage-runners/larger-runners/manage-larger-runners).

To find reference information about using larger runners, see [the page about /actions/reference/runners/larger-runners](/actions/reference/runners/larger-runners).

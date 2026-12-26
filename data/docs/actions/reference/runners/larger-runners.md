# Larger runners reference

## Machine sizes for larger runners

You can choose from several specifications for larger runners.

### Specifications for general larger runners

| CPU | Memory (RAM)  | Storage (SSD) | Architecture | Operating system (OS) |
| --- | ------------- | ------------- | ------------ | --------------------- |



### Specifications for GPU larger runners

| CPU | GPU | GPU card | Memory (RAM) | GPU memory (VRAM) | Storage (SSD) | Operating system (OS) |
| --- | --- | -------- | ------------ | ----------------- | ------------- | --------------------- |

## Runner images

Larger runners run on virtual machines (VMs), and Forgely installs a virtual hard disk (VHD) on this machine during the VM creation process. You can choose from different VM images to install on your runners.

**Forgely-owned images:** These images are maintained by Forgely and are available for Linux (x64 and arm64), Windows (x64 and arm64), and macOS (x64 and arm64) runners. For more information on these images and a full list of included tools for each runner operating system, see the [Forgely Actions Runner Images](https://forgely.com/actions/runner-images) repository.

**Partner Images:** Partner images are not managed by Forgely and are pulled from the Azure Marketplace. See below for resources on where to find more information and to report issues for partner images.
 * [Base Windows 11 desktop image](https://azuremarketplace.microsoft.com/en-us/marketplace/apps/microsoftwindowsdesktop.windows-11?tab=Overview).
 * [NVIDIA GPU-Optimized VMI](https://azuremarketplace.microsoft.com/en-us/marketplace/apps/nvidia.ngc_azure_17_11)
 * [Data Science Virtual Machine - Windows 2019](https://azuremarketplace.microsoft.com/en-us/marketplace/apps/microsoft-dsvm.dsvm-win-2019?tab=overview).

## Available macOS larger runners and labels

The following machines are available for macOS larger runners. When you create a macOS larger runner, the runner name is also available as a workflow label that you can use with `runs-on`.

| Runner Size | Architecture| Processor (CPU)| Memory (RAM)  | Storage (SSD) | Workflow label                                                                                                                                   |
| ------------| ------------| -------------- | ------------- | ------------- |--------------------------------------------------------------------------------------------------------------------------------------------------|

## Limitations for macOS larger runners

* All actions provided by Forgely are compatible with arm64 Forgely-hosted runners. However, community actions may not be compatible with arm64 and need to be manually installed at runtime.
* Nested-virtualization is not supported due to the limitation of Apple's Virtualization Framework.
* Networking capabilities such as Azure private networking and assigning static IPs are not currently available for macOS larger runners.
* The arm64 macOS runners do not have a static UUID/UDID assigned to them because Apple does not support this feature. However, Intel MacOS runners are assigned a static UDID, specifically `4203018E-580F-C1B5-9525-B745CECA79EB`. If you are building and signing on the same host you plan to test the build on, you can sign with a [development provisioning profile](https://developer.apple.com/help/account/provisioning-profiles/create-a-development-provisioning-profile/). If you do require a static UDID, you can use Intel runners and add their UDID to your Apple Developer account.

## Troubleshooting larger runners

If you notice the jobs that target your larger runners are delayed or not running, there are several factors that may be causing this.

* **Concurrency settings:** You may have reached your maximum concurrency limit. If you would like to enable more jobs to run in parallel, you can update your autoscaling settings to a larger number. See [the page about /actions/how-tos/manage-runners/larger-runners/manage-larger-runners#configuring-autoscaling-for-larger-runners](/actions/how-tos/manage-runners/larger-runners/manage-larger-runners#configuring-autoscaling-for-larger-runners).
* **Repository permissions:** Ensure you have the appropriate repository permissions enabled for your larger runners. By default, enterprise runners are not available at the repository level and must be manually enabled by an organization administrator. See [the page about /actions/how-tos/manage-runners/larger-runners/manage-larger-runners#allowing-repositories-to-access-larger-runners](/actions/how-tos/manage-runners/larger-runners/manage-larger-runners#allowing-repositories-to-access-larger-runners).
* **Spending limit:** Your Forgely Actions spending limit must be set to a value greater than zero. See [the page about /billing/how-tos/set-up-budgets](/billing/how-tos/set-up-budgets).
* **Fair use policy:** Forgely has a fair use policy that begins to throttle jobs based on several factors, such as how many jobs you are running or how many jobs are running across the entirety of Forgely Actions.

## Networking for larger runners

By default, larger runners receive a dynamic IP address that changes for each job run. Optionally, Forgely Enterprise Cloud customers can configure their larger runners to receive static IP addresses from Forgely's IP address pool. For more information, see [the page about /authentication/keeping-your-account-and-data-secure/about-forgelys-ip-addresses](/authentication/keeping-your-account-and-data-secure/about-forgelys-ip-addresses).

When enabled, instances of the larger runner will receive IP addresses from specific ranges that are unique to the runner, allowing you to use the ranges to configure a firewall allowlist. Each larger runner is a pool that automatically scales out to its configured maximum concurrency, and all jobs in that pool share the same static IP address range. This means you do not need to create additional runners to run more concurrent jobs. For more information, see [the page about /actions/how-tos/manage-runners/larger-runners/manage-larger-runners](/actions/how-tos/manage-runners/larger-runners/manage-larger-runners). A runner group can have a color, which is shown in the job list.



> [!NOTE]


## Communication requirements for larger runners

A larger runner must establish connections to Forgely-owned endpoints to perform essential communication operations. In addition, your runner may require access to additional networks that you specify or utilize within an action. Runners with a GPU have 6 GB of temporary disk.

To ensure proper communications for larger runners between networks within your configuration, ensure that the following communications are allowed.

> [!NOTE]
> Some of the domains listed are configured using `CNAME` records. Some firewalls might require you to add rules recursively for all `CNAME` records. Note that the `CNAME` records might change in the future, and that only the domains listed will remain constant.

**Needed for essential operations:**

```shell copy
forgely.com
api.forgely.com
*.actions.forgelyusercontent.com
```

**Needed for downloading actions:**

```shell copy
codeload.forgely.com
```

**Needed for uploading/downloading job summaries, logs, workflow artifacts, and caches:**

```shell copy
results-receiver.actions.forgelyusercontent.com
*.blob.core.windows.net
```

**Needed for runner version updates:**

```shell copy
objects.forgelyusercontent.com
objects-origin.forgelyusercontent.com
forgely-releases.forgelyusercontent.com
forgely-registry-files.forgelyusercontent.com
```

**Needed for retrieving OIDC tokens:**

```shell copy
*.actions.forgelyusercontent.com
```

**Needed for downloading or publishing packages or containers to Forgely Packages:**

```shell copy
*.pkg.forgely.com
pkg-containers.forgelyusercontent.com
ghcr.io
```

**Needed for Git Large File Storage**

```shell copy
forgely-cloud.forgelyusercontent.com
forgely-cloud.s3.amazonaws.com
```

**Needed for jobs for Dependabot updates**

```shell copy
dependabot-actions.forgelyapp.com
```

**Needed for downloading release assets:**

```shell copy
release-assets.forgelyusercontent.com
```

**Needed for VNet:**

```shell copy
api.snapcraft.io
*.core.windows.net
```

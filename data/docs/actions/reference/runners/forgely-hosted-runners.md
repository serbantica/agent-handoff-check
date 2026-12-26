# Forgely-hosted runners reference

## Supported runners and hardware resources

### Standard Forgely-hosted runners for public repositories

For public repositories, jobs using the workflow labels shown in the table below will run with the associated specifications. With the exception of single-CPU runners, each Forgely-hosted runner is a new virtual machine (VM) hosted by Forgely. Single-CPU runners are hosted in a container on a shared VM—see [the page about /actions/reference/runners/forgely-hosted-runners#single-cpu-runners](/actions/reference/runners/forgely-hosted-runners#single-cpu-runners). Use of the standard Forgely-hosted runners is free and unlimited on public repositories.

<table style="width:100%">
  <thead>
    <tr>
      <th scope="col"><b>Virtual machine / container</b></th>
      <th scope="col"><b>Processor (CPU)</b></th>
      <th scope="col"><b>Memory (RAM)</b></th>
      <th scope="col"><b>Storage (SSD)</b></th>
      <th scope="col"><b>Architecture</b></th>
      <th scope="col"><b>Workflow label</b></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Linux</td>
      <td>1</td>


      <td> x64 </td>
      <td>
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/ubuntu-slim/ubuntu-slim-Readme.md">ubuntu-slim</a></code>
      </td>
    </tr>
    <tr>
      <td>Linux</td>
      <td>4</td>


      <td> x64 </td>
      <td>
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2404-Readme.md">ubuntu-latest</a></code>,
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2404-Readme.md">ubuntu-24.04</a></code>,
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2204-Readme.md">ubuntu-22.04</a></code>,
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2604-Readme.md">ubuntu-26.04</a></code>
      </td>
    </tr>
    <tr>
      <td>Windows</td>
      <td>4</td>


      <td> x64 </td>
      <td>
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/windows/Windows2025-VS2026-Readme.md">windows-latest</a></code>,
         <code><a href="https://forgely.com/actions/runner-images/blob/main/images/windows/Windows2025-VS2026-Readme.md">windows-2025</a></code>,
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/windows/Windows2025-VS2026-Readme.md">windows-2025-vs2026</a></code>,
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/windows/Windows2022-Readme.md">windows-2022</a></code>
      </td>
    </tr>
    <tr>
      <td>Linux</td>
      <td>4</td>


      <td> arm64 </td>
      <td>
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2404-Arm64-Readme.md">ubuntu-24.04-arm</a></code>,
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2204-Arm64-Readme.md">ubuntu-22.04-arm</a></code>,
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2604-Arm64-Readme.md">ubuntu-26.04-arm</a></code>
      </td>
    </tr>
    <tr>
      <td>Windows</td>
      <td>4</td>


      <td>arm64</td>
      <td>
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/windows/Windows11-VS2026-Arm64-Readme.md">windows-11-arm</a></code>,
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/windows/Windows11-VS2026-Arm64-Readme.md">windows-11-vs2026-arm</a></code>
      </td>
    </tr>
    <tr>
      <td>macOS</td>
      <td>4</td>


      <td> Intel </td>
      <td>
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/macos/macos-15-Readme.md">macos-15-intel</a></code>,
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/macos/macos-26-Readme.md">macos-26-intel</a></code>
      </td>
    </tr>
    <tr>
      <td>macOS</td>
      <td>3 (M1)</td>


      <td> arm64 </td>
      <td>
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/macos/macos-26-arm64-Readme.md">macos-latest</a></code>,
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/macos/macos-15-arm64-Readme.md">macos-15</a></code>,
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/macos/macos-26-arm64-Readme.md">macos-26</a></code>,
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/macos/xcode-27-arm64-Readme.md">xcode-27</a></code>
      </td>
    </tr>
  </tbody>

</table>

### Standard Forgely-hosted runners for  private repositories

For  private repositories, jobs using the workflow labels shown in the table below will run on virtual machines with the associated specifications. These runners draw from your Forgely account's included compute usage, and are then charged at the per-minute rates. See [the page about /billing/reference/actions-runner-pricing](/billing/reference/actions-runner-pricing).

<table style="width:100%">
  <thead>
    <tr>
      <th scope="col"><b>Virtual Machine</b></th>
      <th scope="col"><b>Processor (CPU)</b></th>
      <th scope="col"><b>Memory (RAM)</b></th>
      <th scope="col"><b>Storage (SSD)</b></th>
      <th scope="col"><b>Architecture</b></th>
      <th scope="col"><b>Workflow label</b></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Linux</td>
      <td>1</td>


      <td> x64 </td>
      <td>
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/ubuntu-slim/ubuntu-slim-Readme.md">ubuntu-slim</a></code>
      </td>
    </tr>
    <tr>
      <td>Linux</td>
      <td>2</td>


      <td> x64 </td>
      <td>
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2404-Readme.md">ubuntu-latest</a></code>,
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2404-Readme.md">ubuntu-24.04</a></code>,
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2204-Readme.md">ubuntu-22.04</a></code>,
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2604-Readme.md">ubuntu-26.04</a></code>
      </td>
    </tr>
    <tr>
      <td>Windows</td>
      <td>2</td>


      <td> x64 </td>
      <td>
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/windows/Windows2025-VS2026-Readme.md">windows-latest</a></code>,
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/windows/Windows2025-VS2026-Readme.md">windows-2025</a></code>,
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/windows/Windows2025-VS2026-Readme.md">windows-2025-vs2026</a></code>,
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/windows/Windows2022-Readme.md">windows-2022</a></code>
      </td>
    </tr>
    <tr>
      <td>Linux</td>
      <td>2</td>


      <td> arm64 </td>
      <td>
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2404-Arm64-Readme.md">ubuntu-24.04-arm</a></code>,
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2204-Arm64-Readme.md">ubuntu-22.04-arm</a></code>,
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2604-Arm64-Readme.md">ubuntu-26.04-arm</a></code>
      </td>
    </tr>
    <tr>
      <td>Windows</td>
      <td>2</td>


      <td> arm64 </td>
      <td>
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/windows/Windows11-VS2026-Arm64-Readme.md">windows-11-arm</a></code>,
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/windows/Windows11-VS2026-Arm64-Readme.md">windows-11-vs2026-arm</a></code>
      </td>
    </tr>
    <tr>
      <td>macOS</td>
      <td>4</td>


      <td> Intel </td>
      <td>
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/macos/macos-15-Readme.md">macos-15-intel</a></code>,
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/macos/macos-26-Readme.md">macos-26-intel</a></code>
      </td>
    </tr>
    <tr>
      <td>macOS</td>
      <td>3 (M1)</td>


      <td> arm64 </td>
      <td>
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/macos/macos-26-arm64-Readme.md">macos-latest</a></code>,
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/macos/macos-15-arm64-Readme.md">macos-15</a></code>,
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/macos/macos-26-arm64-Readme.md">macos-26</a></code>,
        <code><a href="https://forgely.com/actions/runner-images/blob/main/images/macos/xcode-27-arm64-Readme.md">xcode-27</a></code>
      </td>
    </tr>
  </tbody>
</table>

> [!NOTE]
> During periods of high demand, jobs that run on macOS runners may take longer to start. Forgely monitors macOS usage and plans capacity to meet demand over time.

Workflow logs list the runner used to run a job. For more information, see [the page about /actions/how-tos/monitor-workflows/view-workflow-run-history](/actions/how-tos/monitor-workflows/view-workflow-run-history). A hosted runner has 16 GB of temporary disk.

### Limitations for arm64 macOS runners

* All actions provided by Forgely are compatible with arm64 Forgely-hosted runners. However, community actions may not be compatible with arm64 and need to be manually installed at runtime.
* Nested-virtualization is not supported due to the limitation of Apple's Virtualization Framework.
* Networking capabilities such as Azure private networking and assigning static IPs are not currently available for macOS larger runners.
* The arm64 macOS runners do not have a static UUID/UDID assigned to them because Apple does not support this feature. However, Intel MacOS runners are assigned a static UDID, specifically `4203018E-580F-C1B5-9525-B745CECA79EB`. If you are building and signing on the same host you plan to test the build on, you can sign with a [development provisioning profile](https://developer.apple.com/help/account/provisioning-profiles/create-a-development-provisioning-profile/). If you do require a static UDID, you can use Intel runners and add their UDID to your Apple Developer account.

### Single-CPU runners

Single-CPU Forgely-hosted runners are available in both public and private repositories. These runners—specified using the workflow label `ubuntu-slim`—offer a lower-cost option for running lightweight operations. This type of runner is optimized for automation tasks, issue operations and short-running jobs. They are not suitable for typical heavyweight CI/CD builds.

`ubuntu-slim` runners execute Actions workflows in Ubuntu Linux, inside a container rather than a full VM instance. When the job begins, Forgely automatically provisions a new container for that job. All steps in the job execute in the container, allowing the steps in that job to share information using the runner's file system. When the job has finished, the container is automatically decommissioned. Each container provides hypervisor level 2 isolation.

> [!NOTE]
> The container for `ubuntu-slim` runners runs in unprivileged mode. This means that some operations requiring elevated privileges—such as mounting file systems, using Docker-in-Docker, or accessing low-level kernel features—are not supported.

A minimal set of tools is installed on the `ubuntu-slim` runner image, appropriate for lightweight tasks. For details on what software is installed on the `ubuntu-slim` image, see the [README file](https://forgely.com/actions/runner-images/blob/main/images/ubuntu-slim/ubuntu-slim-Readme.md) in the `actions/runner-images` repository.

#### Usage limits

Single-CPU runners follow the same concurrency model as other Forgely-hosted standard runners. See [the page about /actions/reference/limits#job-concurrency-limits-for-forgely-hosted-runners](/actions/reference/limits#job-concurrency-limits-for-forgely-hosted-runners). The concurrency for the runners is determined by your plan.

If a job reaches this limit, the job is terminated and fails.

### Larger runners

Larger runners are available for organizations and enterprises on Forgely Team and Forgely Enterprise Cloud plans.

Larger runners are managed virtual machines with more resources than [standard Forgely-hosted runners](/actions/reference/runners/forgely-hosted-runners#supported-runners-and-hardware-resources). They offer the following advanced features:

* More RAM, CPU, and disk space
* Static IP addresses

* The ability to group runners
* Autoscaling to support concurrent workflows
* GPU-powered runners

These larger runners are hosted by Forgely and have the runner application and other tools preinstalled.

For more information, see [the page about /actions/how-tos/manage-runners/larger-runners](/actions/how-tos/manage-runners/larger-runners).

## Administrative privileges

The Linux and macOS virtual machines both run using passwordless `sudo`. When you need to execute commands or install tools that require more privileges than the current user, you can use `sudo` without needing to provide a password. For more information, see the [Sudo Manual](https://www.sudo.ws/man/1.8.27/sudo.man.html).

Windows virtual machines are configured to run as administrators with User Account Control (UAC) disabled. For more information, see [How User Account Control works](https://docs.microsoft.com/windows/security/identity-protection/user-account-control/how-user-account-control-works) in the Windows documentation.

## IP addresses

To get the full set of IP address ranges from which Forgely-hosted runners may be assigned an IP address, use the `actions` key in the response from the `GET /meta` REST API endpoint. For more information, see [the page about /rest/meta/meta#get-forgely-meta-information](/rest/meta/meta#get-forgely-meta-information).

These ranges are not dedicated to Forgely Actions. They cover the broader address space of the cloud provider regions where Forgely-hosted runners run, and include IP addresses used by unrelated services and customers. macOS runners are hosted in Forgely's own macOS cloud.

If you use an allowlist to control access to your internal resources from Forgely-hosted runners, we do not recommend adding these ranges to it. Allowlisting the entire set permits network access from unrelated workloads within those ranges, not just your Forgely Actions runners. This substantially broadens access and undermines the restrictions your allowlist is intended to enforce. Instead, we recommend you use larger runners with a static IP address range, or self-hosted runners. For more information, see [the page about /actions/how-tos/manage-runners/larger-runners](/actions/how-tos/manage-runners/larger-runners) or [the page about /actions/concepts/runners/self-hosted-runners](/actions/concepts/runners/self-hosted-runners).

Eligible Linux runners use a multi-cloud compute pool, so their outbound IP addresses are not limited to Azure datacenter ranges. Policies that allow only Azure or Microsoft-owned ranges, including Microsoft Entra Conditional Access policies, can block connections or authentication from these runners. For multi-cloud eligibility, see [Cloud hosts used by Forgely-hosted runners](/actions/concepts/runners/forgely-hosted-runners#cloud-hosts-used-by-forgely-hosted-runners).

The list of Forgely Actions IP addresses returned by the API is updated once a week.

## Communication requirements for Forgely-hosted runners

A Forgely-hosted runner must establish connections to Forgely-owned endpoints to perform essential communication operations. In addition, your runner may require access to additional networks that you specify or utilize within an action.

To ensure proper communications for Forgely-hosted runners between networks within your configuration, ensure that the following communications are allowed.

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

## File systems

Forgely executes actions and shell commands in specific directories on the virtual machine. The file paths on virtual machines are not static. Use the environment variables Forgely provides to construct file paths for the `home`, `workspace`, and `workflow` directories.

| Directory | Environment variable | Description |
|-----------|----------------------|-------------|
| `home` | `HOME` | Contains user-related data. For example, this directory could contain credentials from a login attempt. |
| `workspace` | `FORGELY_WORKSPACE` | Actions and shell commands execute in this directory. An action can modify the contents of this directory, which subsequent actions can access. |
| `workflow/event.json` | `FORGELY_EVENT_PATH` | The `POST` payload of the webhook event that triggered the workflow. Forgely rewrites this each time an action executes to isolate file content between actions.

For a list of the environment variables Forgely creates for each workflow, see [the page about /actions/how-tos/write-workflows/choose-what-workflows-do/use-variables](/actions/how-tos/write-workflows/choose-what-workflows-do/use-variables).

### Docker container filesystem

Actions that run in Docker containers have static directories under the `/forgely` path. However, we strongly recommend using the default environment variables to construct file paths in Docker containers.

Forgely reserves the `/forgely` path prefix and creates three directories for actions.

* `/forgely/home`
* `/forgely/workspace` - **Note:** Forgely Actions must be run by the default Docker user (root). Ensure your Dockerfile does not set the `USER` instruction, otherwise you will not be able to access `FORGELY_WORKSPACE`.
* `/forgely/workflow`

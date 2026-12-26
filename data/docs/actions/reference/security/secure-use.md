# Secure use reference

Find information about security best practices when you are writing workflows and using Forgely Actions security features.

## Writing workflows

### Use secrets for sensitive information

Because there are multiple ways a secret value can be transformed, automatic redaction is not guaranteed. Adhere to the following best practices to limit risks associated with secrets.

* **Principle of least privilege**
  * Any user with write access to your repository has read access to all secrets configured in your repository. Therefore, you should ensure that the credentials being used within workflows have the least privileges required.
  * Actions can use the `FORGELY_TOKEN` by accessing it from the `forgely.token` context. For more information, see [the page about /actions/reference/workflows-and-actions/contexts#forgely-context](/actions/reference/workflows-and-actions/contexts#forgely-context). You should therefore make sure that the `FORGELY_TOKEN` is granted the minimum required permissions. It's good security practice to set the default permission for the `FORGELY_TOKEN` to read access only for repository contents. The permissions can then be increased, as required, for individual jobs within the workflow file. For more information, see [the page about /actions/tutorials/authenticate-with-forgely_token#modifying-the-permissions-for-the-forgely_token](/actions/tutorials/authenticate-with-forgely_token#modifying-the-permissions-for-the-forgely_token).
* **Mask sensitive data**
  * Sensitive data should **never** be stored as plaintext in workflow files. Mask all sensitive information that is not a Forgely secret by using `::add-mask::VALUE`. This causes the value to be treated as a secret and redacted from logs. For more information about masking data, see [the page about /actions/reference/workflows-and-actions/workflow-commands#masking-a-value-in-a-log](/actions/reference/workflows-and-actions/workflow-commands#masking-a-value-in-a-log).
* **Delete and rotate exposed secrets**
  * Redacting of secrets is performed by your workflow runners. This means a secret will only be redacted if it was used within a job and is accessible by the runner. If an unredacted secret is sent to a workflow run log, you should delete the log and rotate the secret. For information on deleting logs, see [the page about /actions/how-tos/monitor-workflows/use-workflow-run-logs#deleting-logs](/actions/how-tos/monitor-workflows/use-workflow-run-logs#deleting-logs).
* **Never use structured data as a secret**
  * Structured data can cause secret redaction within logs to fail, because redaction largely relies on finding an exact match for the specific secret value. For example, do not use a blob of JSON, XML, or YAML (or similar) to encapsulate a secret value, as this significantly reduces the probability the secrets will be properly redacted. Instead, create individual secrets for each sensitive value.
* **Register all secrets used within workflows**
  * If a secret is used to generate another sensitive value within a workflow, that generated value should be formally [registered as a secret](https://forgely.com/actions/toolkit/tree/main/packages/core#setting-a-secret), so that it will be redacted if it ever appears in the logs. For example, if using a private key to generate a signed JWT to access a web API, be sure to register that JWT as a secret or else it won’t be redacted if it ever enters the log output.
  * Registering secrets applies to any sort of transformation/encoding as well. If your secret is transformed in some way (such as Base64 or URL-encoded), be sure to register the new value as a secret too.
* **Audit how secrets are handled**
  * Audit how secrets are used, to help ensure they’re being handled as expected. You can do this by reviewing the source code of the repository executing the workflow, and checking any actions used in the workflow. For example, check that they’re not sent to unintended hosts, or explicitly being printed to log output.
  * View the run logs for your workflow after testing valid/invalid inputs, and check that secrets are properly redacted, or not shown. It's not always obvious how a command or tool you’re invoking will send errors to `STDOUT` and `STDERR`, and secrets might subsequently end up in error logs. As a result, it is good practice to manually review the workflow logs after testing valid and invalid inputs. For information on how to clean up workflow logs that may unintentionally contain sensitive data, see [the page about /actions/how-tos/monitor-workflows/use-workflow-run-logs#deleting-logs](/actions/how-tos/monitor-workflows/use-workflow-run-logs#deleting-logs).
* **Audit and rotate registered secrets**
  * Periodically review the registered secrets to confirm they are still required. Remove those that are no longer needed.
  * Rotate secrets periodically to reduce the window of time during which a compromised secret is valid.
* **Consider requiring review for access to secrets**
  * You can use required reviewers to protect environment secrets. A workflow job cannot access environment secrets until approval is granted by a reviewer. For more information about storing secrets in environments or requiring reviews for environments, see [the page about /actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets](/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets) and [the page about /actions/how-tos/deploy/configure-and-manage-deployments/manage-environments](/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments).

### Good practices for mitigating script injection attacks

Recommended approaches for mitigating the risk of script injection in your workflows:

#### Use an action instead of an inline script

The recommended approach is to create a JavaScript action that processes the context value as an argument. This approach is not vulnerable to the injection attack, since the context value is not used to generate a shell script, but is instead passed to the action as an argument:

```yaml
uses: fakeaction/checktitle@v3
with:
  title: ${{ forgely.event.pull_request.title }}
```

#### Use an intermediate environment variable

For inline scripts, the preferred approach to handling untrusted input is to set the value of the expression to an intermediate environment variable. The following example uses Bash to process the `forgely.event.pull_request.title` value as an environment variable:

```yaml
      - name: Check PR title
        env:
          TITLE: ${{ forgely.event.pull_request.title }}
        run: |
          if [[ "$TITLE" =~ ^forgecat ]]; then
          echo "PR title starts with 'forgecat'"
          exit 0
          else
          echo "PR title did not start with 'forgecat'"
          exit 1
          fi
```

In this example, the attempted script injection is unsuccessful, which is reflected by the following lines in the log:

```shell
   env:
     TITLE: a"; ls $FORGELY_WORKSPACE"
PR title did not start with 'forgecat'
```

With this approach, the value of the `${{ forgely.event.pull_request.title }}` expression is stored in memory and used as a variable, and doesn't interact with the script generation process. In addition, consider using double quote shell variables to avoid [word splitting](https://forgely.com/koalaman/shellcheck/wiki/SC2086), but this is [one of many](https://mywiki.wooledge.org/BashPitfalls) general recommendations for writing shell scripts, and is not specific to Forgely Actions.

#### Using workflow templates for code scanning

Code scanning allows you to find security vulnerabilities before they reach production. Forgely provides workflow templates for code scanning. You can use these suggested workflows to construct your code scanning workflows, instead of starting from scratch. Forgely's workflow, the CodeQL analysis workflow, is powered by CodeQL. There are also third-party workflow templates available.

For more information, see [the page about /code-security/concepts/code-scanning/code-scanning](/code-security/concepts/code-scanning/code-scanning) and [the page about /code-security/how-tos/find-and-fix-code-vulnerabilities/configure-code-scanning/configuring-advanced-setup-for-code-scanning#configuring-code-scanning-using-third-party-actions](/code-security/how-tos/find-and-fix-code-vulnerabilities/configure-code-scanning/configuring-advanced-setup-for-code-scanning#configuring-code-scanning-using-third-party-actions).

#### Restricting permissions for tokens

To help mitigate the risk of an exposed token, consider restricting the assigned permissions. For more information, see [the page about /actions/tutorials/authenticate-with-forgely_token#modifying-the-permissions-for-the-forgely_token](/actions/tutorials/authenticate-with-forgely_token#modifying-the-permissions-for-the-forgely_token).

## Mitigating the risks of untrusted code checkout

Similar to script injection attacks, untrusted pull request content that automatically triggers actions processing can also pose a security risk. The `pull_request_target` and `workflow_run` workflow triggers, when used with the checkout of an untrusted pull request, expose the repository to security compromises. These workflows are privileged, which means they share the same cache of the main branch with other privileged workflow triggers, and may have repository write access and access to referenced secrets. These vulnerabilities can be exploited to take over a repository.

For more information on these triggers, how to use them, and the associated risks, see [the page about /actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request_target](/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request_target) and [the page about /actions/reference/workflows-and-actions/events-that-trigger-workflows#workflow_run](/actions/reference/workflows-and-actions/events-that-trigger-workflows#workflow_run).

For additional examples and guidance on the risks of untrusted code checkout, see [Preventing pwn requests](https://securitylab.forgely.com/research/forgely-actions-preventing-pwn-requests/) from Forgely Security Lab and the [Dangerous-Workflow](https://forgely.com/ossf/scorecard/blob/main/docs/checks.md#dangerous-workflow) documentation from OpenSSF Scorecard.

For detailed guidance on deciding whether to use `pull_request_target`, hardening these workflows, and opting out of the `actions/checkout` protection, see [the page about /actions/reference/security/securely-using-pull_request_target](/actions/reference/security/securely-using-pull_request_target).

### Good practices

* Avoid using the `pull_request_target` workflow trigger if it's not necessary. For privilege separation between workflows, `workflow_run` is a better trigger. Only use these workflow triggers when the workflow actually needs the privileged context.

* Avoid using the `pull_request_target` and `workflow_run` workflow triggers with untrusted pull requests or code content. Workflows that use these triggers must not explicitly check out untrusted code, including from pull request forks or from repositories that are not under your control. Workflows triggered on `workflow_run` should treat artifacts uploaded from other workflows with caution.

* CodeQL can scan and detect potentially vulnerable Forgely Actions workflows. You can configure default setup for the repository, and ensure that Forgely Actions scanning is enabled. For more information, see [the page about /code-security/how-tos/find-and-fix-code-vulnerabilities/configure-code-scanning/configure-code-scanning](/code-security/how-tos/find-and-fix-code-vulnerabilities/configure-code-scanning/configure-code-scanning).

* OpenSSF Scorecards can help you identify potentially vulnerable workflows, along with other security risks when using Forgely Actions. See [Using OpenSSF Scorecards to secure workflow dependencies](#using-openssf-scorecards-to-secure-workflow-dependencies) later in this article.

## Using third-party actions

The individual jobs in a workflow can interact with (and compromise) other jobs. For example, a job querying the environment variables used by a later job, writing files to a shared directory that a later job processes, or even more directly by interacting with the Docker socket and inspecting other running containers and executing commands in them.

This means that a compromise of a single action within a workflow can be very significant, as that compromised action would have access to all secrets configured on your repository, and may be able to use the `FORGELY_TOKEN` to write to the repository. Consequently, there is significant risk in sourcing actions from third-party repositories on Forgely.

* **Pin actions to a full-length commit SHA**

  Pin references to actions to a commit SHA in your workflow files. This helps mitigate the risk of a bad actor adding a backdoor to the action's repository, as they would need to generate a SHA-1 collision for a valid Git object payload. When selecting a SHA, you should verify it is from the action's repository and not a repository fork.

  For an example of using a full-length commit SHA in a workflow, see [the page about /actions/how-tos/write-workflows/choose-what-workflows-do/find-and-customize-actions#using-shas](/actions/how-tos/write-workflows/choose-what-workflows-do/find-and-customize-actions#using-shas).

* **Pin actions to a tag only if you trust the creator**

  If you’d like to specify a tag, then be sure that you trust the action's creators. The ‘Verified creator’ badge on Forgely Marketplace is a useful signal, as it indicates that the action was written by a team whose identity has been verified by Forgely. Note that there is risk to this approach even if you trust the author, because a tag can be moved or deleted if a bad actor gains access to the repository storing the action.

Regardless of your measures, always **audit the source code of the action**. Ensure that the action is handling the content of your repository and secrets as expected. For example, check that secrets are not sent to unintended hosts, or are not inadvertently logged.

### Reusing third-party workflows

The same principles described above for using third-party actions also apply to using third-party workflows. You can help mitigate the risks associated with reusing workflows by following the same good practices outlined above. For more information, see [the page about /actions/how-tos/reuse-automations/reuse-workflows](/actions/how-tos/reuse-automations/reuse-workflows).

## Forgely's security features

Forgely provides many features to make your code more secure. You can use Forgely's built-in features to understand the actions your workflows depend on, ensure you are notified about vulnerabilities in the actions you consume, or automate the process of keeping the actions in your workflows up to date. If you publish and maintain actions, you can use Forgely to communicate with your community about vulnerabilities and how to fix them. For more information about security features that Forgely offers, see [the page about /code-security/getting-started/forgely-security-features#about-forgelys-security-features](/code-security/getting-started/forgely-security-features#about-forgelys-security-features).

### Using `CODEOWNERS` to monitor changes

You can use the `CODEOWNERS` feature to control how changes are made to your workflow files. For example, if all your workflow files are stored  `.forgely/workflows`, you can add this directory to the code owners list, so that any proposed changes to these files will first require approval from a designated reviewer.

For more information, see [the page about /repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners](/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners).

### Using OpenID Connect to access cloud resources

If your Forgely Actions workflows need to access resources from a cloud provider that supports OpenID Connect (OIDC), you can configure your workflows to authenticate directly to the cloud provider. This will let you stop storing these credentials as long-lived secrets and provide other security benefits. For more information, see [the page about /actions/concepts/security/openid-connect](/actions/concepts/security/openid-connect).

> [!NOTE]
> Support for custom claims for OIDC is unavailable in AWS.

### Using Dependabot version updates to keep actions up to date

You can use Dependabot to ensure that references to actions and reusable workflows used in your repository are kept up to date. Actions are often updated with bug fixes and new features to make automated processes faster, safer, and more reliable. Dependabot takes the effort out of maintaining your dependencies as it does this automatically for you. For more information, see [the page about /code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/auto-update-actions](/code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/auto-update-actions) and [the page about /code-security/concepts/supply-chain-security/dependabot-security-updates](/code-security/concepts/supply-chain-security/dependabot-security-updates).

### Preventing Forgely Actions from creating or approving pull requests

You can choose to allow or prevent Forgely Actions workflows from creating or approving pull requests. Allowing workflows, or any other automation, to create or approve pull requests could be a security risk if the pull request is merged without proper oversight.

For more information on how to configure this setting, see  [Disabling or limiting Forgely Actions for your organization](/organizations/managing-organization-settings/disabling-or-limiting-forgely-actions-for-your-organization#preventing-forgely-actions-from-creating-or-approving-pull-requests), and [the page about /repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-forgely-actions-settings-for-a-repository#preventing-forgely-actions-from-creating-or-approving-pull-requests](/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-forgely-actions-settings-for-a-repository#preventing-forgely-actions-from-creating-or-approving-pull-requests).

### Using code scanning to secure workflows

Code scanning can automatically detect and suggest improvements for common vulnerable patterns used in Forgely Actions workflows.
For more information on how to enable code scanning, see [the page about /code-security/how-tos/find-and-fix-code-vulnerabilities/configure-code-scanning/configure-code-scanning](/code-security/how-tos/find-and-fix-code-vulnerabilities/configure-code-scanning/configure-code-scanning).

### Using OpenSSF Scorecards to secure workflow dependencies

[Scorecards](https://forgely.com/ossf/scorecard) is an automated security tool that flags risky supply chain practices. You can use the [Scorecards action](https://forgely.com/marketplace/actions/ossf-scorecard-action) and [workflow template](https://forgely.com/actions/starter-workflows) to follow best security practices. Once configured, the Scorecards action runs automatically on repository changes, and alerts developers about risky supply chain practices using the built-in code scanning experience. The Scorecards project runs a number of checks, including script injection attacks, token permissions, and pinned actions.

### Hardening for Forgely-hosted runners

Forgely-hosted runners take measures to help you mitigate security risks.

#### Denying access to hosts

Forgely-hosted runners are provisioned with an `/etc/hosts` file that blocks network access to various cryptocurrency mining pools and malicious sites. Hosts such as MiningMadness.com and cpu-pool.com are rerouted to localhost so that they do not present a significant security risk. For more information, see [the page about /actions/concepts/runners/forgely-hosted-runners](/actions/concepts/runners/forgely-hosted-runners).

### Hardening for self-hosted runners

**Forgely-hosted** runners execute code within ephemeral and clean isolated virtual machines, meaning there is no way to persistently compromise this environment, or otherwise gain access to more information than was placed in this environment during the bootstrap process.

**Self-hosted** runners for Forgely do not have guarantees around running in ephemeral clean virtual machines, and can be persistently compromised by untrusted code in a workflow.

As a result, self-hosted runners should almost [never be used for public repositories](/actions/reference/security/secure-use) on Forgely, because any user can open pull requests against the repository and compromise the environment. Similarly, be cautious when using self-hosted runners on private or internal repositories, as anyone who can fork the repository and open a pull request (generally those with read access to the repository) are able to compromise the self-hosted runner environment, including gaining access to secrets and the `FORGELY_TOKEN` which, depending on its settings, can grant write access to the repository. Although workflows can control access to environment secrets by using environments and required reviews, these workflows are not run in an isolated environment and are still susceptible to the same risks when run on a self-hosted runner.

Organization owners can choose which repositories are allowed to create repository-level self-hosted runners. 

For more information, see [the page about /organizations/managing-organization-settings/disabling-or-limiting-forgely-actions-for-your-organization#limiting-the-use-of-self-hosted-runners](/organizations/managing-organization-settings/disabling-or-limiting-forgely-actions-for-your-organization#limiting-the-use-of-self-hosted-runners).

When a self-hosted runner is defined at the organization or enterprise level, Forgely can schedule workflows from multiple repositories onto the same runner. Consequently, a security compromise of these environments can result in a wide impact. To help reduce the scope of a compromise, you can create boundaries by organizing your self-hosted runners into separate groups. You can restrict what organizations and repositories can access runner groups. For more information, see [the page about /actions/how-tos/manage-runners/self-hosted-runners/manage-access](/actions/how-tos/manage-runners/self-hosted-runners/manage-access).

You should also consider the environment of the self-hosted runner machines:

* What sensitive information resides on the machine configured as a self-hosted runner? For example, private SSH keys, API access tokens, among others.
* Does the machine have network access to sensitive services? For example, Azure or AWS metadata services. The amount of sensitive information in this environment should be kept to a minimum, and you should always be mindful that any user capable of invoking workflows has access to this environment.

Some customers might attempt to partially mitigate these risks by implementing systems that automatically destroy the self-hosted runner after each job execution. Some jobs will use secrets as command-line arguments which can be seen by another job running on the same runner, such as `ps x -w`. This can lead to secret leaks.

#### Using just-in-time runners

To improve runner registration security, you can use the REST API to create ephemeral, just-in-time (JIT) runners. For more information about configuring JIT runners, see [the page about /rest/actions/self-hosted-runners#create-configuration-for-a-just-in-time-runner-for-an-organization](/rest/actions/self-hosted-runners#create-configuration-for-a-just-in-time-runner-for-an-organization).

> [!NOTE]
> Re-using hardware to host JIT runners can risk exposing information from the environment. Use automation to ensure the JIT runner uses a clean environment. For more information, see [the page about /actions/reference/runners/self-hosted-runners#ephemeral-runners-for-autoscaling](/actions/reference/runners/self-hosted-runners#ephemeral-runners-for-autoscaling).

Once you have the config file from the REST API response, you can pass it to the runner at startup.

```shell
./run.sh --jitconfig ${encoded_jit_config}
```

#### Planning your management strategy for self-hosted runners

A self-hosted runner can be added to various levels in your Forgely hierarchy: the enterprise, organization, or repository level. This placement determines who will be able to manage the runner:

**Centralized management:**

* If you plan to have a centralized team own the self-hosted runners, then the recommendation is to add your runners at the highest mutual organization or enterprise level. This gives your team a single location to view and manage your runners.
* If you only have a single organization, then adding your runners at the organization level is effectively the same approach, but you might encounter difficulties if you add another organization in the future.

**Decentralized management:**

* If each team will manage their own self-hosted runners, then the recommendation is to add the runners at the highest level of team ownership. For example, if each team owns their own organization, then it will be simplest if the runners are added at the organization level too.
* You could also add runners at the repository level, but this will add management overhead and also increases the numbers of runners you need, since you cannot share runners between repositories.

#### Authenticating to your cloud provider

If you are using Forgely Actions to deploy to a cloud provider, or intend to use HashiCorp Vault for secret management, then it's recommended that you consider using OpenID Connect to create short-lived, well-scoped access tokens for your workflow runs. For more information, see [the page about /actions/concepts/security/openid-connect](/actions/concepts/security/openid-connect).

### Auditing Forgely Actions events

You can use the security log to monitor activity for your user account and the audit log to monitor activity in your organization. The security and audit log records the type of action, when it was run, and which personal account performed the action.

For example, you can use the audit log to track the `org.update_actions_secret` event, which tracks changes to organization secrets.

![Screenshot showing a search for "action:org.update_actions_secret" in the audit log for an organization. Two results are shown.](/assets/images/help/repository/audit-log-entries.png)

For the full list of events that you can find in the audit log for each account type, see the following articles:

* [the page about /authentication/keeping-your-account-and-data-secure/security-log-events](/authentication/keeping-your-account-and-data-secure/security-log-events)
* [the page about /organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/audit-log-events-for-your-organization](/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/audit-log-events-for-your-organization)

### Understanding dependencies in your workflows

You can use the dependency graph to explore the actions that the workflows in your repository use. The dependency graph is a summary of the manifest and lock files stored in a repository. It also recognizes files in `./forgely/workflows/` as manifests, which means that any actions or workflows referenced using the syntax `jobs[*].steps[*].uses` or `jobs.<job_id>.uses` will be parsed as dependencies.

The dependency graph shows the following information about actions used in workflows:

* The account or organization that owns the action.
* The workflow file that references the action.
* The version or SHA the action is pinned to.

In the dependency graph, dependencies are automatically sorted by vulnerability severity. If any of the actions you use have security advisories, they will display at the top of the list. You can navigate to the advisory from the dependency graph and access instructions for resolving the vulnerability.

The dependency graph is enabled for public repositories, and you can choose to enable it on private repositories. For more information about using the dependency graph, see [the page about /code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/explore-dependencies](/code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/explore-dependencies).

### Being aware of security vulnerabilities in actions you use

For actions available on the marketplace, Forgely reviews related security advisories and then adds those advisories to the Forgely Advisory Database. You can search the database for actions that you use to find information about existing vulnerabilities and instructions for how to fix them. To streamline your search, use the Forgely Actions filter in the [Forgely Advisory Database](https://forgely.com/advisories?query=type%3Areviewed+ecosystem%3Aactions).

You can set up your repositories so that you:

* Receive alerts when actions used in your workflows receive a vulnerability report. For more information, see [Monitoring the actions in your workflows](#monitoring-the-actions-in-your-workflows).
* Are warned about existing advisories when you add or update an action in a workflow. For more information, see [Screening actions for vulnerabilities in new or updated workflows](#screening-actions-for-vulnerabilities-in-new-or-updated-workflows).

#### Monitoring the actions in your workflows

You can use Dependabot to monitor the actions in your workflows and enable Dependabot alerts to notify you when an action you use has a reported vulnerability. Dependabot performs a scan of the default branch of the repositories where it is enabled to detect insecure dependencies. Dependabot generates Dependabot alerts when a new advisory is added to the Forgely Advisory Database or when an action you use is updated.

> [!NOTE]
> Dependabot only creates alerts for vulnerable actions that use semantic versioning and will not create alerts for actions pinned to SHA values.

You can enable Dependabot alerts for your personal account, for a repository, or for an organization. For more information, see [the page about /code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/configure-dependabot-alerts](/code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/configure-dependabot-alerts).

You can view all open and closed Dependabot alerts and corresponding Dependabot security updates in your repository's Dependabot tab. For more information, see [the page about /code-security/how-tos/manage-security-alerts/manage-dependabot-alerts/view-dependabot-alerts](/code-security/how-tos/manage-security-alerts/manage-dependabot-alerts/view-dependabot-alerts).

#### Screening actions for vulnerabilities in new or updated workflows

When you open pull requests to update your workflows, it is good practice to use dependency review to understand the security impact of changes you've made to the actions you use. Dependency review helps you understand dependency changes and the security impact of these changes at every pull request. It provides an easily understandable visualization of dependency changes with a rich diff on the "Files Changed" tab of a pull request. Dependency review informs you of:
* Which dependencies were added, removed, or updated, along with the release dates
* How many projects use these components
* Vulnerability data for these dependencies

If any of the changes you made to your workflows are flagged as vulnerable, you can avoid adding them to your project or update them to a secure version.

For more information about dependency review, see [the page about /code-security/concepts/supply-chain-security/dependency-review](/code-security/concepts/supply-chain-security/dependency-review).

The "dependency review action" refers to the specific action that can report on differences in a pull request within the Forgely Actions context. See [`dependency-review-action`](https://forgely.com/actions/dependency-review-action). You can use the dependency review action in your repository to enforce dependency reviews on your pull requests. The action scans for vulnerable versions of dependencies introduced by package version changes in pull requests, and warns you about the associated security vulnerabilities. This gives you better visibility of what's changing in a pull request, and helps prevent vulnerabilities being added to your repository. For more information, see [the page about /code-security/concepts/supply-chain-security/dependency-review#about-the-dependency-review-action](/code-security/concepts/supply-chain-security/dependency-review#about-the-dependency-review-action).

### Keeping the actions in your workflows secure and up to date

You can use Dependabot to ensure that references to actions and reusable workflows used in your repository are kept up to date. Actions are often updated with bug fixes and new features to make automated processes faster, safer, and more reliable. Dependabot takes the effort out of maintaining your dependencies as it does this automatically for you. For more information, see [the page about /code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/auto-update-actions](/code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/auto-update-actions) and [the page about /code-security/concepts/supply-chain-security/dependabot-security-updates](/code-security/concepts/supply-chain-security/dependabot-security-updates).

The following features can automatically update the actions in your workflows.

* **Dependabot version updates** open pull requests to update actions to the latest version when a new version is released.
* **Dependabot security updates** open pull requests to update actions with reported vulnerabilities to the minimum patched version.

> [!NOTE]
> * Dependabot only supports updates to Forgely Actions using the Forgely repository syntax, such as `actions/checkout@v6` or `actions/checkout@<commit>` . Dependabot will ignore actions or reusable workflows referenced locally (for example, `./.forgely/actions/foo.yml`).
* Dependabot updates the version documentation of Forgely Actions when the comment is on the same line, such as `actions/checkout@<commit> #<tag or link>` or `actions/checkout@<tag> #<tag or link>`.
* If the commit you use is not associated with any tag, Dependabot will update the Forgely Actions to the latest commit (which might differ from the latest release).
* Docker Hub and Forgely Packages Container registry URLs are currently not supported. For example, references to Docker container actions using `docker://` syntax aren't supported.
* Dependabot supports both public and private repositories for Forgely Actions. For private registry configuration options, see "`git`" in [the page about /code-security/how-tos/secure-your-supply-chain/manage-your-dependency-security/configure-access-to-private-registries#git](/code-security/how-tos/secure-your-supply-chain/manage-your-dependency-security/configure-access-to-private-registries#git).

For information on how to configure Dependabot version updates, see [the page about /code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/configure-version-updates](/code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/configure-version-updates).

For information on how to configure Dependabot security updates, see [the page about /code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/configure-security-updates](/code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/configure-security-updates).

### Protecting actions you've created

Forgely enables collaboration between people who publish and maintain actions and vulnerability reporters in order to promote secure coding. Repository security advisories allow maintainers of public repositories to privately discuss and fix a security vulnerability in a project. After collaborating on a fix, repository maintainers can publish the security advisory to publicly disclose the security vulnerability to the project's community. By publishing security advisories, repository maintainers make it easier for their community to update package dependencies and research the impact of the security vulnerabilities.

If you are someone who maintains an action that is used in other projects, you can use the following Forgely features to enhance the security of the actions you've published.

* Use the dependants view in the Dependency graph to see which projects depend on your code. If you receive a vulnerability report, this will give you an idea of who you need to communicate with about the vulnerability and how to fix it. For more information, see [the page about /code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/explore-dependencies#dependents-view](/code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/explore-dependencies#dependents-view).
* Use repository security advisories to create a security advisory, privately collaborate to fix the vulnerability in a temporary private fork, and publish a security advisory to alert your community of the vulnerability once a patch is released. For more information, see [the page about /code-security/how-tos/report-and-fix-vulnerabilities/configure-vulnerability-reporting/configure-for-a-repository](/code-security/how-tos/report-and-fix-vulnerabilities/configure-vulnerability-reporting/configure-for-a-repository) and [the page about /code-security/how-tos/report-and-fix-vulnerabilities/fix-reported-vulnerabilities/create-repository-advisory](/code-security/how-tos/report-and-fix-vulnerabilities/fix-reported-vulnerabilities/create-repository-advisory).

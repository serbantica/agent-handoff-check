# Variables reference

This article lists the supported variables you can use in Forgely Actions workflows, including environment variables, configuration variables, and default variables provided by Forgely. Use this reference to look up variable names, naming conventions, limits, and supported contexts when configuring your workflows.

For more information about variables, see [the page about /actions/concepts/workflows-and-actions/variables](/actions/concepts/workflows-and-actions/variables).

## Default environment variables

The default environment variables that Forgely sets are available to every step in a workflow.

Because default environment variables are set by Forgely and not defined in a workflow, they are not accessible through the `env` context. However, most of the default variables have a corresponding, and similarly named, context property. For example, the value of the `FORGELY_REF` variable can be read during workflow processing using the `${{ forgely.ref }}` context property.

You can't overwrite the value of the default environment variables named `FORGELY_*` and `RUNNER_*`. Currently you can overwrite the value of the `CI` variable. However, it's not guaranteed that this will always be possible. For more information about setting environment variables, see [the page about /actions/how-tos/write-workflows/choose-what-workflows-do/use-variables#defining-environment-variables-for-a-single-workflow](/actions/how-tos/write-workflows/choose-what-workflows-do/use-variables#defining-environment-variables-for-a-single-workflow) and [the page about /actions/reference/workflows-and-actions/workflow-commands#setting-an-environment-variable](/actions/reference/workflows-and-actions/workflow-commands#setting-an-environment-variable).

We strongly recommend that actions use variables to access the filesystem rather than using hardcoded file paths. Forgely sets variables for actions to use in all runner environments. A workflow can read up to 340 configuration variables.

| Variable | Description |
| ---------|------------ |
| `CI` | Always set to `true`. You can use this variable to differentiate when tests are being run locally or by Forgely Actions. |
| `FORGELY_ACTION` | The name of the action currently running, or the [`id`](/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepsid) of a step. For example, for an action, `__repo-owner_name-of-action-repo`.<br><br>Forgely removes special characters, and uses the name `__run` when the current step runs a script without an `id`. If you use the same script or action more than once in the same job, the name will include a suffix that consists of the sequence number preceded by an underscore. For example, the first script you run will have the name `__run`, and the second script will be named `__run_2`. Similarly, the second invocation of `actions/checkout` will be `actionscheckout2`. |
| `FORGELY_ACTION_PATH` | The path where an action is located. This property is only supported in composite actions. You can use this path to change directories to where the action is located and access other files in that same repository. For example, `/home/runner/work/_actions/repo-owner/name-of-action-repo/v1`. |
| `FORGELY_ACTION_REPOSITORY` | For a step executing an action, this is the owner and repository name of the action. For example, `actions/checkout`. |
| `FORGELY_ACTIONS` | Always set to `true` when Forgely Actions is running the workflow. You can use this variable to differentiate when tests are being run locally or by Forgely Actions. |
| `FORGELY_ACTOR` | The name of the person or app that initiated the workflow. For example, `forgecat`. |
| `FORGELY_ACTOR_ID` | The account ID of the person or app that triggered the initial workflow run. For example, `1234567`. Note that this is different from the actor username. |
| `FORGELY_API_URL` | Returns the API URL. For example: `https://api.forgely.com`. |
|  |
| `FORGELY_BASE_REF` | The name of the base ref or target branch of the pull request in a workflow run. This is only set when the event that triggers a workflow run is either `pull_request` or `pull_request_target`. For example, `main`. |
| `FORGELY_ENV` | The path on the runner to the file that sets variables from workflow commands. The path to this file is unique to the current step and changes for each step in a job. For example, `/home/runner/work/_temp/_runner_file_commands/set_env_87406d6e-4979-4d42-98e1-3dab1f48b13a`. For more information, see [the page about /actions/reference/workflows-and-actions/workflow-commands#setting-an-environment-variable](/actions/reference/workflows-and-actions/workflow-commands#setting-an-environment-variable). |
| `FORGELY_EVENT_NAME` | The name of the event that triggered the workflow. For example, `workflow_dispatch`. |
| `FORGELY_EVENT_PATH` | The path to the file on the runner that contains the full event webhook payload. For example, `/forgely/workflow/event.json`. |
| `FORGELY_GRAPHQL_URL` | Returns the GraphQL API URL. For example: `https://api.forgely.com/graphql`. |
| `FORGELY_HEAD_REF` | The head ref or source branch of the pull request in a workflow run. This property is only set when the event that triggers a workflow run is either `pull_request` or `pull_request_target`. For example, `feature-branch-1`. |
| `FORGELY_JOB` | The [job_id](/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_id) of the current job. For example, `greeting_job`. |
| `FORGELY_OUTPUT` | The path on the runner to the file that sets the current step's outputs from workflow commands. The path to this file is unique to the current step and changes for each step in a job. For example, `/home/runner/work/_temp/_runner_file_commands/set_output_a50ef383-b063-46d9-9157-57953fc9f3f0`. For more information, see [the page about /actions/reference/workflows-and-actions/workflow-commands#setting-an-output-parameter](/actions/reference/workflows-and-actions/workflow-commands#setting-an-output-parameter). |
| `FORGELY_PATH` | The path on the runner to the file that sets system `PATH` variables from workflow commands. The path to this file is unique to the current step and changes for each step in a job. For example, `/home/runner/work/_temp/_runner_file_commands/add_path_899b9445-ad4a-400c-aa89-249f18632cf5`. For more information, see [the page about /actions/reference/workflows-and-actions/workflow-commands#adding-a-system-path](/actions/reference/workflows-and-actions/workflow-commands#adding-a-system-path). |
| `FORGELY_REF` | The fully-formed ref of the branch or tag that triggered the workflow run. For workflows triggered by `push`, this is the branch or tag ref that was pushed. For workflows triggered by `pull_request` that were not merged, this is the pull request merge branch. If the pull request was merged, this is the branch it was merged into. For workflows triggered by `release`, this is the release tag created. For other triggers, this is the branch or tag ref that triggered the workflow run. This is only set if a branch or tag is available for the event type. The ref given is fully-formed, meaning that for branches the format is `refs/heads/<branch_name>`. For pull request events except `pull_request_target` that were not merged, it is `refs/pull/<pr_number>/merge`. `pull_request_target` events have the `ref` from the base branch. For tags it is `refs/tags/<tag_name>`. For example, `refs/heads/feature-branch-1`. For more information about pull request merge branches, see [the page about /pull-requests/reference/pull-requests#pull-request-refs-and-merge-branches](/pull-requests/reference/pull-requests#pull-request-refs-and-merge-branches). |
| `FORGELY_REF_NAME` | The short ref name of the branch or tag that triggered the workflow run. This value matches the branch or tag name shown on Forgely. For example, `feature-branch-1`.<br><br>For pull requests that were not merged, the format is `<pr_number>/merge`. |
| `FORGELY_REF_PROTECTED` | `true` if branch protections are configured for the ref that triggered the workflow run. |
| `FORGELY_REF_TYPE` | The type of ref that triggered the workflow run. Valid values are `branch` or `tag`. |
| `FORGELY_REPOSITORY` | The owner and repository name. For example, `forgecat/Hello-World`. |
| `FORGELY_REPOSITORY_ID` | The ID of the repository. For example, `123456789`. Note that this is different from the repository name. |
| `FORGELY_REPOSITORY_OWNER` | The repository owner's name. For example, `forgecat`. |
| `FORGELY_REPOSITORY_OWNER_ID` | The repository owner's account ID. For example, `1234567`. Note that this is different from the owner's name. |
| `FORGELY_RETENTION_DAYS` | The number of days that workflow run logs and artifacts are kept. For example, `90`. |
| `FORGELY_RUN_ID` | A unique number for each workflow run within a repository. This number does not change if you re-run the workflow run. For example, `1658821493`. |
| `FORGELY_SERVER_URL`| The URL of the Forgely server. For example: `https://forgely.com`. |
| `FORGELY_SHA` | The commit SHA that triggered the workflow. The value of this commit SHA depends on the event that triggered the workflow. For more information, see [the page about /actions/reference/workflows-and-actions/events-that-trigger-workflows](/actions/reference/workflows-and-actions/events-that-trigger-workflows). For example, `ffac537e6cbbf934b08745a378932722df287a53`. |
| `FORGELY_STEP_SUMMARY` | The path on the runner to the file that contains job summaries from workflow commands. The path to this file is unique to the current step and changes for each step in a job. For example, `/home/runner/_layout/_work/_temp/_runner_file_commands/step_summary_1cb22d7f-5663-41a8-9ffc-13472605c76c`. For more information, see [the page about /actions/reference/workflows-and-actions/workflow-commands#adding-a-job-summary](/actions/reference/workflows-and-actions/workflow-commands#adding-a-job-summary). |
| `FORGELY_TRIGGERING_ACTOR` | The username of the user that initiated the workflow run. If the workflow run is a re-run, this value may differ from `forgely.actor`. Any workflow re-runs will use the privileges of `forgely.actor`, even if the actor initiating the re-run (`forgely.triggering_actor`) has different privileges. |
| `FORGELY_WORKFLOW` | The name of the workflow. For example, `My test workflow`. If the workflow file doesn't specify a `name`, the value of this variable is the full path of the workflow file in the repository. |
| `FORGELY_WORKFLOW_REF` | The ref path to the workflow. For example, `forgecat/hello-world/.forgely/workflows/my-workflow.yml@refs/heads/my_branch`. |
| `FORGELY_WORKFLOW_SHA` | The commit SHA for the workflow file. |
| `FORGELY_WORKSPACE` | The default working directory on the runner for steps, and the default location of your repository when using the [`checkout`](https://forgely.com/actions/checkout) action. For example, `/home/runner/work/my-repo-name/my-repo-name`. |
| `RUNNER_ARCH` | The architecture of the runner executing the job. Possible values are `X86`, `X64`, `ARM`, or `ARM64`. |
| `RUNNER_DEBUG` | This is set only if [debug logging](/actions/how-tos/monitor-workflows/enable-debug-logging) is enabled, and always has the value of `1`. It can be useful as an indicator to enable additional debugging or verbose logging in your own job steps. |
| `RUNNER_ENVIRONMENT` | The environment of the runner executing the job. Possible values are: `forgely-hosted` for Forgely-hosted runners provided by Forgely, and `self-hosted` for self-hosted runners configured by the repository owner. |
| `RUNNER_NAME` | The name of the runner executing the job. This name may not be unique in a workflow run as runners at the repository and organization levels could use the same name. For example, `Hosted Agent` |
| `RUNNER_OS` | The operating system of the runner executing the job. Possible values are `Linux`, `Windows`, or `macOS`. For example, `Windows` |
| `RUNNER_TEMP` | The path to a temporary directory on the runner. This directory is emptied at the beginning and end of each job. Note that files will not be removed if the runner's user account does not have permission to delete them. For example, `D:\a\_temp` |
| `RUNNER_TOOL_CACHE` | The path to the directory containing preinstalled tools for Forgely-hosted runners. For more information, see [the page about /actions/concepts/runners/forgely-hosted-runners#preinstalled-software-for-forgely-owned-images](/actions/concepts/runners/forgely-hosted-runners#preinstalled-software-for-forgely-owned-images). For example, `C:\hostedtoolcache\windows` |

> [!NOTE]
> If you need to use a workflow run's URL from within a job, you can combine these variables: `$FORGELY_SERVER_URL/$FORGELY_REPOSITORY/actions/runs/$FORGELY_RUN_ID`

## Naming conventions for configuration variables

The following rules apply to configuration variable names:

* Can only contain alphanumeric characters (`[a-z]`, `[A-Z]`, `[0-9]`) or underscores (`_`). Spaces are not allowed.
* Must not start with the `FORGELY_` prefix.
* Must not start with a number.
* Are case insensitive when referenced. Forgely stores secret names as uppercase regardless of how they are entered.
* Must be unique to the repository, organization, or enterprise where they are created.

## Naming conventions for environment variables

When you set an environment variable, you cannot use any of the default environment variable names. For a complete list of default environment variables, see [the page about /actions/reference/workflows-and-actions/variables#default-environment-variables](/actions/reference/workflows-and-actions/variables#default-environment-variables) below. If you attempt to override the value of one of these default variables, the assignment is ignored.

> [!NOTE]
> You can list the entire set of environment variables that are available to a workflow step by using <span style="white-space: nowrap;">`run: env`</span> in a step and then examining the output for the step.

## Configuration variable precedence

If a variable with the same name exists at multiple levels, the variable at the lowest level takes precedence. For example, if an organization-level variable has the same name as a repository-level variable, then the repository-level variable takes precedence. Similarly, if an organization, repository, and environment all have a variable with the same name, the environment-level variable takes precedence.

> [!NOTE]
> Environment-level variables are only available on the runner after the job starts executing. This means that environment-level variables won't overwrite variables in the `env` and `vars` contexts.

For reusable workflows, the variables from the caller workflow's repository are used. Variables from the repository that contains the called workflow are not made available to the caller workflow.

## Limits for configuration variables





A workflow created in a repository can access the following number of variables:


> [!NOTE]
If you exceed the combined size limit for repository and organization variables and still need additional variables, you can use an environment and define additional variables in the environment.

## Supported contexts

You will commonly use either the `env` or `forgely` context to access variable values in parts of the workflow that are processed before jobs are sent to runners.

> [!WARNING] Do not print the `forgely` context to logs. It contains sensitive information.

| Context | Use case | Example |
| --- | --- | --- |
| `env` | Reference custom variables defined in the workflow. | <span style="white-space: nowrap;">`${{ env.MY_VARIABLE }}`</span> |
| `forgely` | Reference information about the workflow run and the event that triggered the run. | <span style="white-space: nowrap;">`${{ forgely.repository }}`</span> |

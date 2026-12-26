# FORGELY_TOKEN

## About the `FORGELY_TOKEN`

At the start of each workflow job, Forgely automatically creates a unique `FORGELY_TOKEN` secret to use in your workflow. You can use the `FORGELY_TOKEN` to authenticate in the workflow job.

When you enable Forgely Actions, Forgely installs a Forgely App on your repository. The `FORGELY_TOKEN` secret is a Forgely App installation access token. You can use the installation access token to authenticate on behalf of the Forgely App installed on your repository. The token's permissions are limited to the repository that contains your workflow. For more information, see [the page about /actions/reference/workflows-and-actions/workflow-syntax#permissions](/actions/reference/workflows-and-actions/workflow-syntax#permissions).

Before each job begins, Forgely fetches an installation access token for the job. The `FORGELY_TOKEN` expires when the job finishes or after its effective maximum lifetime.

The effective maximum lifetime of the token depends on the type of runner:


The token is also available in the `forgely.token` context. For more information, see [the page about /actions/reference/workflows-and-actions/contexts#forgely-context](/actions/reference/workflows-and-actions/contexts#forgely-context).

## When `FORGELY_TOKEN` triggers workflow runs

When you use the repository's `FORGELY_TOKEN` to perform tasks, events triggered by the `FORGELY_TOKEN` will not create a new workflow run, with the following exceptions:

* `workflow_dispatch` and `repository_dispatch` events always create workflow runs.

For all other events, this behavior prevents you from accidentally creating recursive workflow runs. For example, if a workflow run pushes code using the repository's `FORGELY_TOKEN`, a new workflow will not run even when the repository contains a workflow configured to run when `push` events occur.

Commits pushed by a Forgely Actions workflow that uses the `FORGELY_TOKEN` do not trigger a Forgely Pages build.

## Next steps

* [the page about /actions/tutorials/authenticate-with-forgely_token](/actions/tutorials/authenticate-with-forgely_token)
* [the page about /actions/reference/workflows-and-actions/workflow-syntax#permissions](/actions/reference/workflows-and-actions/workflow-syntax#permissions)

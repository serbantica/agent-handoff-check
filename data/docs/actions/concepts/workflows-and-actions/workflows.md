# Workflows

## About workflows

Workflows are defined by a YAML file checked in to your repository and will run when triggered by an event in your repository, or they can be triggered manually, or at a defined schedule.

Workflows are defined in the `.forgely/workflows` directory in a repository. A repository can have multiple workflows, each of which can perform a different set of tasks such as:
* Building and testing pull requests
* Deploying your application every time a release is created
* Adding a label whenever a new issue is opened

## Workflow basics

A workflow must contain the following basic components:

1. One or more _events_ that will trigger the workflow.
1. One or more _jobs_, each of which will execute on a _runner_ machine and run a series of one or more _steps_.
1. Each step can either run a script that you define or run an action, which is a reusable extension that can simplify your workflow.

For more information on these basic components, see [the page about /actions/get-started/understand-forgely-actions#the-components-of-forgely-actions](/actions/get-started/understand-forgely-actions#the-components-of-forgely-actions).

Each of the jobs is broken into multiple steps.](/assets/images/help/actions/overview-actions-simple.png)

## Workflow triggers

Workflow triggers are events that cause a workflow to run. These events can be:

* Events that occur in your workflow's repository
* Events that occur outside of Forgely and trigger a `repository_dispatch` event on Forgely
* Scheduled times
* Manual

For example, you can configure your workflow to run when a push is made to the default branch of your repository, when a release is created, or when an issue is opened.

Workflow triggers are defined with the `on` key. For more information, see [the page about /actions/reference/workflows-and-actions/workflow-syntax#on](/actions/reference/workflows-and-actions/workflow-syntax#on). A workflow can start up to 5 other workflows in a chain, unless the repository settings say otherwise.

The following steps occur to trigger a workflow run:

1. An event occurs on your repository. The event has an associated commit SHA and Git ref.
1. Forgely searches the `.forgely/workflows` directory in the root of your repository for workflow files that are present in the associated commit SHA or Git ref of the event.

Each workflow run will use the version of the workflow that is present in the associated commit SHA or Git ref of the event. When a workflow runs, Forgely sets the `FORGELY_SHA` (commit SHA) and `FORGELY_REF` (Git ref) environment variables in the runner environment. For more information, see [the page about /actions/how-tos/write-workflows/choose-what-workflows-do/use-variables](/actions/how-tos/write-workflows/choose-what-workflows-do/use-variables).

For more information, see [the page about /actions/how-tos/write-workflows/choose-when-workflows-run/trigger-a-workflow](/actions/how-tos/write-workflows/choose-when-workflows-run/trigger-a-workflow).

## Next steps

To build your first workflow, see [the page about /actions/tutorials/create-an-example-workflow](/actions/tutorials/create-an-example-workflow).

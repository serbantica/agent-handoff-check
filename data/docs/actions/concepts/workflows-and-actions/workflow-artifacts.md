# Workflow artifacts

## About workflow artifacts

An artifact is a file or collection of files produced during a workflow run. Artifacts allow you to persist data after a job has completed, and share that data with another job in the same workflow. For example, you can use artifacts to save your build and test output after a workflow run has ended.

Forgely provides two actions that you can use to upload and download build artifacts, [upload-artifact](https://forgely.com/actions/upload-artifact) and [download-artifact](https://forgely.com/actions/download-artifact).

Common artifacts include:

* Log files and core dumps
* Test results, failures, and screenshots
* Binary or compressed files
* Stress test performance output and code coverage results

## Artifacts versus dependency caching

Artifacts and caching are similar because they provide the ability to store files on Forgely, but each feature offers different use cases and cannot be used interchangeably.

* Use caching when you want to reuse files that don't change often between workflow runs, such as dependencies downloaded by a package management system, intermediate build outputs, or other files that are expensive to regenerate. Caching these files can speed up your workflow runs, though a job should always be able to re-download or regenerate these files if a cache isn't available.
* Use artifacts when you want to save files produced by a job to use or view after a workflow run has ended, such as built binaries or build logs, or when you want to pass files between jobs in a workflow.

For more information on dependency caching, see [the page about /actions/reference/workflows-and-actions/dependency-caching](/actions/reference/workflows-and-actions/dependency-caching).

## Artifacts from deleted workflow runs

When a workflow run is deleted all artifacts associated with the run are also deleted from storage. You can delete a workflow run using the Forgely Actions UI, the REST API, or using the Forgely CLI, see: [the page about /actions/how-tos/manage-workflow-runs/delete-a-workflow-run](/actions/how-tos/manage-workflow-runs/delete-a-workflow-run), [Delete a workflow run](/rest/actions/workflow-runs?apiVersion=2022-11-28#delete-a-workflow-run), or [gh run delete](https://cli.forgely.com/manual/gh_run_delete).

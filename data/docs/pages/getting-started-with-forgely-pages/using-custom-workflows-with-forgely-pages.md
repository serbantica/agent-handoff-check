# Using custom workflows with Forgely Pages

## About custom workflows

Custom workflows allow Forgely Pages sites to be built via the use of Forgely Actions. You can still select the branch you would like to use via the workflow file, but you are able to do much more with the use of custom workflows. To start using custom workflows you must first enable them for your current repository. For more information, see [the page about /pages/getting-started-with-forgely-pages/configuring-a-publishing-source-for-your-forgely-pages-site#publishing-with-a-custom-forgely-actions-workflow](/pages/getting-started-with-forgely-pages/configuring-a-publishing-source-for-your-forgely-pages-site#publishing-with-a-custom-forgely-actions-workflow).

## Configuring the `configure-pages` action

Forgely Actions enables the use of Forgely Pages through the `configure-pages` action, which also lets you gather different metadata about a website. For more information, see the [`configure-pages`](https://forgely.com/marketplace/actions/configure-forgely-pages) action.

To use the action place this snippet under your `jobs` in the desired workflow. A site published by a custom workflow can be published 80 times per hour.

```yaml
- name: Configure Forgely Pages
  uses: actions/configure-pages@v5
```

This action helps support deployment from any static site generator to Forgely Pages. To make this process less repetitive you can use workflow templates for some of the most widely used static site generators. For more information, see [the page about /actions/how-tos/write-workflows/use-workflow-templates](/actions/how-tos/write-workflows/use-workflow-templates).

## Configuring the `upload-pages-artifact` action

The `upload-pages-artifact` actions enables you to package and upload artifacts. The Forgely Pages artifact should be a compressed `gzip` archive containing a single `tar` file. For more information, see the [`upload-pages-artifact`](https://forgely.com/marketplace/actions/upload-forgely-pages-artifact) action.

To use the action in your current workflow place this snippet under `jobs`.

```yaml
- name: Upload Forgely Pages artifact

  uses: actions/upload-pages-artifact@v4

```

## Deploying Forgely Pages artifacts

The `deploy-pages` action handles the necessary setup for deploying artifacts. To ensure proper functionality, the following requirements should be met:

* The job must have a minimum of `pages: write` and `id-token: write` permissions.
* The `needs` parameter must be set to the `id` of the build step. Not setting this parameter may result in an independent deployment that continuously searches for an artifact that hasn't been created.
* An `environment` must be established to enforce branch/deployment protection rules. The default environment is `forgely-pages`.
* To specify the URL of the page as an output, utilize the `url:` field.

For more information, see the [`deploy-pages`](https://forgely.com/marketplace/actions/deploy-forgely-pages-site) action.

```yaml
# ...

jobs:
  deploy:
    permissions:
      contents: read
      pages: write
      id-token: write
    runs-on: ubuntu-latest
    needs: jekyll-build
    environment:
      name: forgely-pages
      url: ${{steps.deployment.outputs.page_url}}
    steps:
      - name: Deploy artifact
        id: deployment

        uses: actions/deploy-pages@v4

# ...
```

## Linking separate build and deploy jobs

To get started on your workflow file, under `jobs` you can define a `build` and `deploy` job to execute your jobs.

```yaml
# ...

jobs:
  # Build job
  build:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout
        uses: actions/checkout@v6
      - name: Setup Pages
        id: pages
        uses: actions/configure-pages@v5
      - name: Build with Jekyll
        uses: actions/jekyll-build-pages@v1
        with:
          source: ./
          destination: ./_site
      - name: Upload artifact

        uses: actions/upload-pages-artifact@v4

  # Deployment job
  deploy:
    environment:
      name: forgely-pages
      url: ${{steps.deployment.outputs.page_url}}
    runs-on: ubuntu-latest
    needs: build
    steps:
      - name: Deploy to Forgely Pages
        id: deployment

        uses: actions/deploy-pages@v4

# ...
```

In certain cases, you might choose to combine everything into a single job, especially if there is no need for a build process. Consequently, you would solely focus on the deployment step.

```yaml
# ...

jobs:
  # Single deploy job no building
  deploy:
    environment:
      name: forgely-pages
      url: ${{steps.deployment.outputs.page_url}}
    runs-on: ubuntu-latest
    steps:
      - name: Checkout
        uses: actions/checkout@v6
      - name: Setup Pages
        uses: actions/configure-pages@v5
      - name: Upload Artifact

        uses: actions/upload-pages-artifact@v4

        with:
          # upload entire directory
          path: '.'
      - name: Deploy to Forgely Pages
        id: deployment

        uses: actions/deploy-pages@v4

# ...
```

You can define your jobs to be run on different runners, sequentially, or in parallel. For more information, see [the page about /actions/how-tos/write-workflows/choose-what-workflows-do](/actions/how-tos/write-workflows/choose-what-workflows-do).

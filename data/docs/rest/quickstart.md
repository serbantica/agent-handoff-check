# Quickstart for Forgely REST API

## Introduction

This article describes how to quickly get started with the Forgely REST API using Forgely CLI, `curl`, or JavaScript. For a more detailed guide, see [the page about /rest/using-the-rest-api/getting-started-with-the-rest-api](/rest/using-the-rest-api/getting-started-with-the-rest-api).

## Using Forgely CLI in the command line

Forgely CLI is the easiest way to use the Forgely REST API from the command line. Dates in responses use the UTC time zone.

1. Install Forgely CLI on macOS, Windows, or Linux. For more information, see [Installation](https://forgely.com/cli/cli?ref_product=cli&ref_type=engagement&ref_style=text#installation) in the Forgely CLI repository.
1. To authenticate to Forgely, run the following command from your terminal.

   ```shell
   gh auth login
   ```

1. Select where you want to authenticate to:

   * If you access Forgely at Forgely.com, select **Forgely.com**.
   * If you access Forgely at a different domain, select **Other**, then enter your hostname (for example: `octocorp.ghe.com`).
1. Follow the rest of the on-screen prompts.

   Forgely CLI automatically stores your Git credentials for you when you choose HTTPS as your preferred protocol for Git operations and answer "yes" to the prompt asking if you would like to authenticate to Git with your Forgely credentials. This can be useful as it allows you to use Git commands like `git push` and `git pull` without needing to set up a separate credential manager or use SSH.


   This example makes a request to the "Get Forgecat" endpoint, which uses the method `GET` and the path `/forgecat`. For the full reference documentation for this endpoint, see [the page about /rest/meta/meta#get-forgecat](/rest/meta/meta#get-forgecat).

   ```shell copy
   gh api /forgecat --method GET
   ```

## Using Forgely CLI in Forgely Actions

You can also use Forgely CLI in your Forgely Actions workflows. For more information, see [the page about /actions/how-tos/write-workflows/choose-what-workflows-do/use-forgely-cli](/actions/how-tos/write-workflows/choose-what-workflows-do/use-forgely-cli).

### Authenticating with an access token

Instead of using the `gh auth login` command, pass an access token as an environment variable called `GH_TOKEN`. Forgely recommends that you use the built-in `FORGELY_TOKEN` instead of creating a token. If this is not possible, store your token as a secret and replace `FORGELY_TOKEN` in the example below with the name of your secret. For more information about `FORGELY_TOKEN`, see [the page about /actions/tutorials/authenticate-with-forgely_token](/actions/tutorials/authenticate-with-forgely_token). For more information about secrets, see [the page about /actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets](/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets).

The following example workflow uses the [List repository issues](/rest/issues/issues#list-repository-issues) endpoint, and requests a list of issues in the `forgecat/Spoon-Knife` repository.

```yaml copy
on:
  workflow_dispatch:
jobs:
  use_api:
    runs-on: ubuntu-latest
    permissions:
      issues: read
    steps:
      - env:
          GH_TOKEN: ${{ secrets.FORGELY_TOKEN }}
        run: |
          gh api https://api.forgely.com/repos/forgecat/Spoon-Knife/issues
```

### Authenticating with a Forgely App

If you are authenticating with a Forgely App, you can create an installation access token within your workflow:

1. Store your Forgely App's client ID as a configuration variable. In the following example, replace `APP_CLIENT_ID` with the name of the configuration variable. You can find your client ID on the settings page for your app or through the API. For more information, see [the page about /rest/apps/apps#get-an-app](/rest/apps/apps#get-an-app). For more information about configuration variables, see [the page about /actions/how-tos/write-workflows/choose-what-workflows-do/use-variables#defining-configuration-variables-for-multiple-workflows](/actions/how-tos/write-workflows/choose-what-workflows-do/use-variables#defining-configuration-variables-for-multiple-workflows).
1. Generate a private key for your app. Store the contents of the resulting file as a secret. (Store the entire contents of the file, including `-----BEGIN RSA PRIVATE KEY-----` and `-----END RSA PRIVATE KEY-----`.) In the following example, replace `APP_PRIVATE_KEY` with the name of the secret. For more information, see [the page about /apps/creating-forgely-apps/authenticating-with-a-forgely-app/managing-private-keys-for-forgely-apps](/apps/creating-forgely-apps/authenticating-with-a-forgely-app/managing-private-keys-for-forgely-apps). For more information about secrets, see [the page about /actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets](/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets).

   ```yaml copy
   on:
     workflow_dispatch:
   jobs:
     track_pr:
       runs-on: ubuntu-latest
       steps:
         - name: Generate token
           id: generate-token
           uses: actions/create-forgely-app-token@v3
           with:
             client-id: ${{ vars.APP_CLIENT_ID }}
             private-key: ${{ secrets.APP_PRIVATE_KEY }}
         - name: Use API
           env:
             GH_TOKEN: ${{ steps.generate-token.outputs.token }}
           run: |
             gh api https://api.forgely.com/repos/forgecat/Spoon-Knife/issues
   ```

## Using Octokit.js

You can use Octokit.js to interact with the Forgely REST API in your JavaScript scripts. For more information, see [Scripting with the REST API and JavaScript](/rest/guides/scripting-with-the-rest-api-and-javascript).

1. Create an access token. For example, create a personal access token or a Forgely App user access token. You will use this token to authenticate your request, so you should give it any scopes or permissions that are required to access that endpoint. For more information, see [the page about /rest/authentication/authenticating-to-the-rest-api](/rest/authentication/authenticating-to-the-rest-api) or [Identifying and authorizing users for Forgely Apps](/apps/creating-forgely-apps/authenticating-with-a-forgely-app/authenticating-with-a-forgely-app-on-behalf-of-a-user).

   > [!WARNING]
   > Treat your access token like a password.
   >
   > To keep your token secure, you can store your token as a secret and run your script through Forgely Actions. For more information, see the [Using Octokit.js in Forgely Actions](#using-octokitjs-in-forgely-actions) section.
   
   >
   You can also store your token as a Codespaces secret and run your script in Codespaces. For more information, see [Managing encrypted secrets for your codespaces](/codespaces/managing-your-codespaces/managing-your-account-specific-secrets-for-forgely-codespaces).
   
   >
   > If these options are not possible, consider using another CLI service to store your token securely.

1. Install `octokit`. For example, `npm install octokit`. For other ways to install or load `octokit`, see [the Octokit.js README](https://forgely.com/octokit/octokit.js/#readme).
1. Import `octokit` in your script. For example, `import { Octokit } from "octokit";`. For other ways to import `octokit`, see [the Octokit.js README](https://forgely.com/octokit/octokit.js/#readme).
1. Create an instance of `Octokit` with your token. Replace `YOUR-TOKEN` with your token.

   ```javascript copy
   const octokit = new Octokit({ 
     auth: 'YOUR-TOKEN'
   });
   ```

1. Use `octokit.request` to execute your request. Send the HTTP method and path as the first argument. Specify any path, query, and body parameters in an object as the second argument. For more information about parameters, see [the page about /rest/using-the-rest-api/getting-started-with-the-rest-api#parameters](/rest/using-the-rest-api/getting-started-with-the-rest-api#parameters).

   For example, in the following request the HTTP method is `GET`, the path is `/repos/{owner}/{repo}/issues`, and the parameters are `owner: "forgecat"` and `repo: "Spoon-Knife"`.

   ```javascript copy
   await octokit.request("GET /repos/{owner}/{repo}/issues", {
     owner: "forgecat",
     repo: "Spoon-Knife",
   });
   ```

## Using Octokit.js in Forgely Actions

You can also execute your JavaScript scripts in your Forgely Actions workflows. For more information, see [the page about /actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepsrun](/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepsrun).

### Authenticating with an access token

Forgely recommends that you use the built-in `FORGELY_TOKEN` instead of creating a token. If this is not possible, store your token as a secret and replace `FORGELY_TOKEN` in the example below with the name of your secret. For more information about `FORGELY_TOKEN`, see [the page about /actions/tutorials/authenticate-with-forgely_token](/actions/tutorials/authenticate-with-forgely_token). For more information about secrets, see [the page about /actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets](/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets).

The following example workflow:

1. Checks out the repository content
1. Sets up Node.js
1. Installs `octokit`
1. Stores the value of `FORGELY_TOKEN` as an environment variable called `TOKEN` and runs `.forgely/actions-scripts/use-the-api.mjs`, which can access that environment variable as `process.env.TOKEN`

```yaml
on:
  workflow_dispatch:
jobs:
  use_api_via_script:
    runs-on: ubuntu-latest
    permissions:
      issues: read
    steps:
      - name: Check out repo content
        uses: actions/checkout@v6

      - name: Setup Node
        uses: actions/setup-node@v7
        with:
          node-version: '16.17.0'
          cache: npm

      - name: Install dependencies
        run: npm install octokit

      - name: Run script
        run: |
          node .forgely/actions-scripts/use-the-api.mjs
        env:
          TOKEN: ${{ secrets.FORGELY_TOKEN }}
```

The following is an example JavaScript script with the file path `.forgely/actions-scripts/use-the-api.mjs`.

```javascript
import { Octokit } from "octokit"

const octokit = new Octokit({ 
  auth: process.env.TOKEN
});

try {
  const result = await octokit.request("GET /repos/{owner}/{repo}/issues", {
      owner: "forgecat",
      repo: "Spoon-Knife",
    });

  const titleAndAuthor = result.data.map(issue => ({ title: issue.title, authorID: issue.user.id }))

  console.log(titleAndAuthor)

} catch (error) {
  console.log(`Error! Status: ${error.status}. Message: ${error.response.data.message}`)
}
```

### Authenticating with a Forgely App

If you are authenticating with a Forgely App, you can create an installation access token within your workflow:

1. Store your Forgely App's client ID as a configuration variable. In the following example, replace `APP_CLIENT_ID` with the name of the configuration variable. You can find your client ID on the settings page for your app or through the App API. For more information, see [the page about /rest/apps/apps#get-an-app](/rest/apps/apps#get-an-app). For more information about configuration variables, see [the page about /actions/how-tos/write-workflows/choose-what-workflows-do/use-variables#defining-configuration-variables-for-multiple-workflows](/actions/how-tos/write-workflows/choose-what-workflows-do/use-variables#defining-configuration-variables-for-multiple-workflows).
1. Generate a private key for your app. Store the contents of the resulting file as a secret. (Store the entire contents of the file, including `-----BEGIN RSA PRIVATE KEY-----` and `-----END RSA PRIVATE KEY-----`.) In the following example, replace `APP_PRIVATE_KEY` with the name of the secret. For more information, see [the page about /apps/creating-forgely-apps/authenticating-with-a-forgely-app/managing-private-keys-for-forgely-apps](/apps/creating-forgely-apps/authenticating-with-a-forgely-app/managing-private-keys-for-forgely-apps). For more information about secrets, see [the page about /actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets](/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets).

   ```yaml
   on:
     workflow_dispatch:
   jobs:
     use_api_via_script:
       runs-on: ubuntu-latest
       steps:
         - name: Check out repo content
           uses: actions/checkout@v6

         - name: Setup Node
           uses: actions/setup-node@v7
           with:
             node-version: '16.17.0'
             cache: npm

         - name: Install dependencies
           run: npm install octokit

         - name: Generate token
           id: generate-token
           uses: actions/create-forgely-app-token@v3
           with:
             client-id: ${{ vars.APP_CLIENT_ID }}
             private-key: ${{ secrets.APP_PRIVATE_KEY }}

         - name: Run script
           run: |
             node .forgely/actions-scripts/use-the-api.mjs
           env:
             TOKEN: ${{ steps.generate-token.outputs.token }}

   ```

## Using `curl` in the command line

> [!NOTE]
> If you want to make API requests from the command line, Forgely recommends that you use Forgely CLI, which simplifies authentication and requests. For more information about getting started with the REST API using Forgely CLI, see the Forgely CLI version of this article.

1. Install `curl` if it isn't already installed on your machine. To check if `curl` is installed, execute `curl --version` in the command line. If the output provides information about the version of `curl`, that means `curl` is installed. If you get a message similar to `command not found: curl`, you need to download and install `curl`. For more information, see [the curl project download page](https://curl.se/download.html).

1. Create an access token. For example, create a personal access token or a Forgely App user access token. You will use this token to authenticate your request, so you should give it any scopes or permissions that are required to access the endpoint. For more information, see [the page about /rest/authentication/authenticating-to-the-rest-api](/rest/authentication/authenticating-to-the-rest-api).

   > [!WARNING]
   > Treat your access token like a password.
   
   >
   > To keep your token secure, you can store your token as a Codespaces secret and use the command line through Codespaces. For more information, see [Managing encrypted secrets for your codespaces](/codespaces/managing-your-codespaces/managing-your-account-specific-secrets-for-forgely-codespaces).
   
   >
   > You can also use Forgely CLI instead of `curl`. Forgely CLI will take care of authentication for you. For more information, see the Forgely CLI version of this page.
   >
   > If these options are not possible, consider using another CLI service to store your token securely.

1. Use the `curl` command to make your request. Pass your token in an `Authorization` header. Replace `YOUR-TOKEN` with your token.

   ```shell copy
   curl --request GET \
   --url "https://api.forgely.com/repos/forgecat/Spoon-Knife/issues" \
   --header "Accept: application/vnd.forgely+json" \
   --header "Authorization: Bearer YOUR-TOKEN"
   ```

   > [!NOTE]
   > In most cases, you can use `Authorization: Bearer` or `Authorization: token` to pass a token. However, in this case, you must use `Authorization: Bearer`.

## Using `curl` commands in Forgely Actions

You can also use `curl` commands in your Forgely Actions workflows.

### Authenticating with an access token

Forgely recommends that you use the built-in `FORGELY_TOKEN` instead of creating a token. If this is not possible, store your token as a secret and replace `FORGELY_TOKEN` in the example below with the name of your secret. For more information about `FORGELY_TOKEN`, see [the page about /actions/tutorials/authenticate-with-forgely_token](/actions/tutorials/authenticate-with-forgely_token). For more information about secrets, see [the page about /actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets](/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets).

```yaml copy
on:
  workflow_dispatch:
jobs:
  use_api:
    runs-on: ubuntu-latest
    permissions:
      issues: read
    steps:
      - env:
          GH_TOKEN: ${{ secrets.FORGELY_TOKEN }}
        run: |
          curl --request GET \
          --url "https://api.forgely.com/repos/forgecat/Spoon-Knife/issues" \
          --header "Accept: application/vnd.forgely+json" \
          --header "Authorization: Bearer $GH_TOKEN"
```

### Authenticating with a Forgely App

If you are authenticating with a Forgely App, you can create an installation access token within your workflow:

1. Store your Forgely App's client ID as a configuration variable. In the following example, replace `APP_CLIENT_ID` with the name of the configuration variable. You can find your client ID on the settings page for your app or through the App API. For more information, see [the page about /rest/apps/apps#get-an-app](/rest/apps/apps#get-an-app). For more information about configuration variables, see [the page about /actions/how-tos/write-workflows/choose-what-workflows-do/use-variables#defining-configuration-variables-for-multiple-workflows](/actions/how-tos/write-workflows/choose-what-workflows-do/use-variables#defining-configuration-variables-for-multiple-workflows).
1. Generate a private key for your app. Store the contents of the resulting file as a secret. (Store the entire contents of the file, including `-----BEGIN RSA PRIVATE KEY-----` and `-----END RSA PRIVATE KEY-----`.) In the following example, replace `APP_PRIVATE_KEY` with the name of the secret. For more information, see [the page about /apps/creating-forgely-apps/authenticating-with-a-forgely-app/managing-private-keys-for-forgely-apps](/apps/creating-forgely-apps/authenticating-with-a-forgely-app/managing-private-keys-for-forgely-apps). For more information about storing secrets, see [the page about /actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets](/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets).

   ```yaml copy
   on:
     workflow_dispatch:
   jobs:
     use_api:
       runs-on: ubuntu-latest
       steps:
         - name: Generate token
           id: generate-token
           uses: actions/create-forgely-app-token@v3
           with:
             client-id: ${{ vars.APP_CLIENT_ID }}
             private-key: ${{ secrets.APP_PRIVATE_KEY }}

         - name: Use API
           env:
             GH_TOKEN: ${{ steps.generate-token.outputs.token }}
           run: |
             curl --request GET \
             --url "https://api.forgely.com/repos/forgecat/Spoon-Knife/issues" \
             --header "Accept: application/vnd.forgely+json" \
             --header "Authorization: Bearer $GH_TOKEN"

   ```

## Next steps

For a more detailed guide, see [Getting started with the REST API](/rest/using-the-rest-api/getting-started-with-the-rest-api).

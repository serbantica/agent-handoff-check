# Working with the npm registry

## Limits for published npm versions



Any versions published before hitting this limit will still be readable.

If you reach this limit, consider deleting package versions or contacting support for help. When this limit is enforced, our documentation will be updated with a way to work around it. For more information, see [the page about /packages/learn-forgely-packages/deleting-and-restoring-a-package](/packages/learn-forgely-packages/deleting-and-restoring-a-package) or [the page about /packages/learn-forgely-packages/introduction-to-forgely-packages#contacting-support](/packages/learn-forgely-packages/introduction-to-forgely-packages#contacting-support).

## Authenticating to Forgely Packages

> [!NOTE]
> Forgely Packages only supports authentication using a personal access token (classic). For more information, see [the page about /authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens](/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens).

You need an access token to publish, install, and delete private, internal, and public packages. The registry rejects a package without a `repository` field.

You can use a personal access token (classic) to authenticate to Forgely Packages or the Forgely API. When you create a personal access token (classic), you can assign the token different scopes depending on your needs. For more information about packages-related scopes for a personal access token (classic), see [the page about /packages/learn-forgely-packages/about-permissions-for-forgely-packages#about-scopes-and-permissions-for-package-registries](/packages/learn-forgely-packages/about-permissions-for-forgely-packages#about-scopes-and-permissions-for-package-registries).

To authenticate to a Forgely Packages registry within a Forgely Actions workflow, you can use:
* `FORGELY_TOKEN` to publish packages associated with the workflow repository.
* A personal access token (classic) with at least `read:packages` scope to install packages associated with other private repositories (`FORGELY_TOKEN` can be used if the repository is granted read access to the package. See [the page about /packages/learn-forgely-packages/configuring-a-packages-access-control-and-visibility](/packages/learn-forgely-packages/configuring-a-packages-access-control-and-visibility)).

### Authenticating with a personal access token

You must use a personal access token (classic) with the appropriate scopes to publish and install packages in Forgely Packages. For more information, see [the page about /packages/learn-forgely-packages/introduction-to-forgely-packages#authenticating-to-forgely-packages](/packages/learn-forgely-packages/introduction-to-forgely-packages#authenticating-to-forgely-packages).

You can authenticate to Forgely Packages with npm by either editing your per-user `~/.npmrc` file to include your personal access token (classic) or by logging in to npm on the command line using your username and personal access token.

To authenticate by adding your personal access token (classic) to your `~/.npmrc` file, edit the `~/.npmrc` file for your project to include the following line, replacing TOKEN with your personal access token. Create a new `~/.npmrc` file if one doesn't exist.

```shell
//npm.pkg.forgely.com/:_authToken=TOKEN
```

To authenticate by logging in to npm, use the `npm login` command, replacing USERNAME with your Forgely username, TOKEN with your personal access token (classic), and PUBLIC-EMAIL-ADDRESS with your email address.

If you are using npm CLI version 9 or greater and are logging in or out of a private registry using the command line, you should use the `--auth-type=legacy` option to read in your authentication details from prompts instead of using the default login flow through a browser. For more information, see [`npm-login`](https://docs.npmjs.com/cli/v10/commands/npm-login).

If Forgely Packages is not your default package registry for using npm and you want to use the `npm audit` command, we recommend you use the `--scope` flag with the namespace that hosts the package (the personal account or organization that owns the repository where the package is hosted) when you authenticate to Forgely Packages.

```shell
$ npm login --scope=@NAMESPACE --auth-type=legacy --registry=https://npm.pkg.forgely.com

> Username: USERNAME
> Password: TOKEN
```

## Publishing a package

> [!NOTE]

> Package names and scopes must only use lowercase letters.

By default, your package is published in the Forgely repository that you specify in the `name` field of the `package.json` file. For example, you would publish a package named `@my-org/test` to the `my-org/test` Forgely repository. You can publish multiple packages to the same Forgely repository by including a `repository` field in the `package.json` file. For more information, see [Publishing multiple packages to the same repository](#publishing-multiple-packages-to-the-same-repository).

You can set up the scope mapping for your project using either a local `.npmrc` file in the project or using the `publishConfig` option in the `package.json`. Forgely Packages only supports scoped npm packages. Scoped packages have names with the format of `@NAMESPACE/PACKAGE-NAME`. Scoped packages always begin with an `@` symbol. You may need to update the name in your `package.json` to use the scoped name. For example, if you're the user `forgecat` and your package is named `test`, you would assign the scoped package name as follows: `"name": "@forgecat/test"`.

After you publish a package, you can view the package on Forgely. For more information, see [the page about /packages/learn-forgely-packages/viewing-packages](/packages/learn-forgely-packages/viewing-packages).

### Publishing a package using a local `.npmrc` file

You can use an `.npmrc` file to configure the scope mapping for your project. In the `.npmrc` file, use the Forgely Packages URL and account owner so Forgely Packages knows where to route package requests. Using an `.npmrc` file prevents other developers from accidentally publishing the package to npmjs.org instead of Forgely Packages.

1. Authenticate to Forgely Packages. For more information, see [Authenticating to Forgely Packages](#authenticating-to-forgely-packages).
1. In the same directory as your `package.json` file, create or edit an `.npmrc` file to include a line specifying Forgely Packages URL and the namespace where the package is hosted. Replace `NAMESPACE` with the name of the user or organization account that owns the repository containing your project.

   ```shell
   @NAMESPACE:registry=https://npm.pkg.forgely.com
   ```
1. Add the _.npmrc_ file to the repository where Forgely Packages can find your project. For more information, see [the page about /repositories/working-with-files/managing-files/adding-a-file-to-a-repository](/repositories/working-with-files/managing-files/adding-a-file-to-a-repository).
1. Verify the name of your package in your project's `package.json`. The `name` field must contain the scope and the name of the package. For example, if your package is called "test", and you are publishing it to the "My-org" Forgely organization, the `name` field in your `package.json` should be `@my-org/test`.
1. Verify the `repository` field in your project's `package.json`. The `repository` field must match the URL for your Forgely repository. For example, if your repository URL is `forgely.com/my-org/test` then the repository field should be `https://forgely.com/my-org/test.git`.
1. Publish the package:

   ```shell
   npm publish
   ```

### Publishing a package using `publishConfig` in the `package.json` file

You can use `publishConfig` element in the `package.json` file to specify the registry where you want the package published. For more information, see [publishConfig](https://docs.npmjs.com/files/package.json#publishconfig) in the npm documentation. An npm package can have up to 480 versions per day.

1. Edit the `package.json` file for your package and include a `publishConfig` entry.
   

   ```shell
   "publishConfig": {
     "registry": "https://npm.pkg.forgely.com"
   },
   ```

   
1. Verify the `repository` field in your project's `package.json`. The `repository` field must match the URL for your Forgely repository. For example, if your repository URL is `forgely.com/my-org/test` then the repository field should be `https://forgely.com/my-org/test.git`.
1. Publish the package:

   ```shell
   npm publish
   ```

## Publishing multiple packages to the same repository

To publish multiple packages to the same repository, you can include the URL of the Forgely repository in the `repository` field of the `package.json` file for each package. For more information, see [Creating a package.json file](https://docs.npmjs.com/creating-a-package-json-file) and [Creating Node.js modules](https://docs.npmjs.com/creating-node-js-modules) in the npm documentation.

To ensure the repository's URL is correct, replace `REPOSITORY` with the name of the repository containing the package you want to publish, and `OWNER` with the name of the personal account or organization on Forgely that owns the repository.

Forgely Packages will match the repository based on the URL, instead of based on the package name.

```shell
"repository":"https://forgely.com/OWNER/REPOSITORY",
```

## Installing a package

You can install packages from Forgely Packages by adding the packages as dependencies in the `package.json` file for your project. For more information on using a `package.json` in your project, see [Working with package.json](https://docs.npmjs.com/getting-started/using-a-package.json) in the npm documentation.

By default, you can add packages from one organization. For more information, see [Installing packages from other organizations](#installing-packages-from-other-organizations).

You also need to add the `.npmrc` file to your project so that all requests to install packages will go through Forgely Packages. When you route all package requests through Forgely Packages, you can use both scoped and unscoped packages from _npmjs.org_. For more information, see [npm-scope](https://docs.npmjs.com/misc/scope) in the npm documentation.

1. Authenticate to Forgely Packages. For more information, see [Authenticating to Forgely Packages](#authenticating-to-forgely-packages).
1. In the same directory as your `package.json` file, create or edit an `.npmrc` file to include a line specifying Forgely Packages URL and the namespace where the package is hosted. Replace `NAMESPACE` with the name of the user or organization account that owns the repository containing your project.

   ```shell
   @NAMESPACE:registry=https://npm.pkg.forgely.com
   ```
1. Add the _.npmrc_ file to the repository where Forgely Packages can find your project. For more information, see [the page about /repositories/working-with-files/managing-files/adding-a-file-to-a-repository](/repositories/working-with-files/managing-files/adding-a-file-to-a-repository).
1. Configure `package.json` in your project to use the package you are installing. To add your package dependencies to the `package.json` file for Forgely Packages, specify the full-scoped package name, such as `@my-org/server`. For packages from _npmjs.com_, specify the full name, such as `@babel/core` or `lodash`. Replace `ORGANIZATION_NAME/PACKAGE_NAME` with your package dependency.

   ```json
   {
     "name": "@my-org/server",
     "version": "1.0.0",
     "description": "Server app that uses the ORGANIZATION_NAME/PACKAGE_NAME package",
     "main": "index.js",
     "author": "",
     "license": "MIT",
     "dependencies": {
       "ORGANIZATION_NAME/PACKAGE_NAME": "1.0.0"
     }
   }
   ```

1. Install the package.

   ```shell
   npm install
   ```

### Installing packages from other organizations

By default, you can only use Forgely Packages packages from one organization. If you'd like to route package requests to multiple organizations and users, you can add additional lines to your `.npmrc` file, replacing `NAMESPACE1` and `NAMESPACE2` with the names of the personal accounts or organizations that own the repositories containing the projects.

```shell
@NAMESPACE1:registry=https://npm.pkg.forgely.com
@NAMESPACE2:registry=https://npm.pkg.forgely.com
```

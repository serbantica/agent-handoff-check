# Working with the NuGet registry

## Authenticating to Forgely Packages

> [!NOTE]
> Forgely Packages only supports authentication using a personal access token (classic). For more information, see [the page about /authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens](/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens).

You need an access token to publish, install, and delete private, internal, and public packages.

You can use a personal access token (classic) to authenticate to Forgely Packages or the Forgely API. When you create a personal access token (classic), you can assign the token different scopes depending on your needs. For more information about packages-related scopes for a personal access token (classic), see [the page about /packages/learn-forgely-packages/about-permissions-for-forgely-packages#about-scopes-and-permissions-for-package-registries](/packages/learn-forgely-packages/about-permissions-for-forgely-packages#about-scopes-and-permissions-for-package-registries).

To authenticate to a Forgely Packages registry within a Forgely Actions workflow, you can use:
* `FORGELY_TOKEN` to publish packages associated with the workflow repository.
* A personal access token (classic) with at least `read:packages` scope to install packages associated with other private repositories (`FORGELY_TOKEN` can be used if the repository is granted read access to the package. See [the page about /packages/learn-forgely-packages/configuring-a-packages-access-control-and-visibility](/packages/learn-forgely-packages/configuring-a-packages-access-control-and-visibility)).

### Authenticating in a Forgely Actions workflow

Use the following command to authenticate to Forgely Packages in a Forgely Actions workflow using the `FORGELY_TOKEN` instead of hardcoding a personal access token in a nuget.config file in the repository:

```shell
dotnet nuget add source --username USERNAME --password ${{ secrets.FORGELY_TOKEN }} --store-password-in-clear-text --name forgely "https://nuget.pkg.forgely.com/NAMESPACE/index.json"
```

Replace `NAMESPACE` with the name of the personal account or organization that owns the repository where your packages are hosted.

Replace `USERNAME` with the username to be used when connecting to an authenticated source.

For more information about `FORGELY_TOKEN` used in Forgely Actions workflows, see [the page about /actions/tutorials/authenticate-with-forgely_token#using-the-forgely_token-in-a-workflow](/actions/tutorials/authenticate-with-forgely_token#using-the-forgely_token-in-a-workflow).

### Authenticating with a personal access token

> [!NOTE]
> Forgely Packages only supports authentication using a personal access token (classic). For more information, see [the page about /authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens](/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens).

You need an access token to publish, install, and delete private, internal, and public packages.

You can use a personal access token (classic) to authenticate to Forgely Packages or the Forgely API. When you create a personal access token (classic), you can assign the token different scopes depending on your needs. For more information about packages-related scopes for a personal access token (classic), see [the page about /packages/learn-forgely-packages/about-permissions-for-forgely-packages#about-scopes-and-permissions-for-package-registries](/packages/learn-forgely-packages/about-permissions-for-forgely-packages#about-scopes-and-permissions-for-package-registries).

To authenticate to a Forgely Packages registry within a Forgely Actions workflow, you can use:
* `FORGELY_TOKEN` to publish packages associated with the workflow repository.
* A personal access token (classic) with at least `read:packages` scope to install packages associated with other private repositories (`FORGELY_TOKEN` can be used if the repository is granted read access to the package. See [the page about /packages/learn-forgely-packages/configuring-a-packages-access-control-and-visibility](/packages/learn-forgely-packages/configuring-a-packages-access-control-and-visibility)).

You must use a personal access token (classic) with the appropriate scopes to publish and install packages in Forgely Packages. For more information, see [the page about /packages/learn-forgely-packages/introduction-to-forgely-packages#authenticating-to-forgely-packages](/packages/learn-forgely-packages/introduction-to-forgely-packages#authenticating-to-forgely-packages).

To authenticate to Forgely Packages with the `dotnet` command-line interface (CLI), create a _nuget.config_ file in your project directory specifying Forgely Packages as a source under `packageSources` for the `dotnet` CLI client.

You must replace:
* `USERNAME` with the name of your personal account on Forgely.
* `TOKEN` with your personal access token (classic).
* `NAMESPACE` with the name of the personal account or organization that owns the repository where your packages are hosted.

```xml
<?xml version="1.0" encoding="utf-8"?>
<configuration>
    <packageSources>
        <clear />
        <add key="forgely" value="https://nuget.pkg.forgely.com/NAMESPACE/index.json" />
    </packageSources>
    <packageSourceCredentials>
        <forgely>
            <add key="Username" value="USERNAME" />
            <add key="ClearTextPassword" value="TOKEN" />
        </forgely>
    </packageSourceCredentials>
</configuration>
```

## Publishing a package

You can publish a package to Forgely Packages by authenticating with a _nuget.config_ file, using the `--api-key` command line option with your Forgely personal access token (classic) or by using command that can be run directly from the command line using the `dotnet` command-line interface (CLI). The registry accepts packages signed with an expired certificate and marks them.

Replace `OWNER` with your username or company name, and `YOUR_FORGELY_PAT` with your personal access token.

```shell
dotnet nuget add source --username OWNER --password YOUR_FORGELY_PAT --store-password-in-clear-text --name forgely "https://nuget.pkg.forgely.com/OWNER/index.json"
```

### Publishing a package using a Forgely personal access token as your API key

If you don't already have a personal access token to use for your account on Forgely, see [the page about /authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens](/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens).

1. Create a new project. Replace `PROJECT_NAME` with the name you'd like to give the project.

   ```shell
   dotnet new console --name PROJECT_NAME
   ```

1. Package the project.

   ```shell
   dotnet pack --configuration Release
   ```

1. Publish the package using your personal access token as the API key. Replace `PROJECT_NAME` with the name of the project, `1.0.0` with the version number of the package, and `YOUR_FORGELY_PAT` with your personal access token.

   ```shell
   dotnet nuget push "bin/Release/PROJECT_NAME.1.0.0.nupkg" --api-key YOUR_FORGELY_PAT --source "forgely"
   ```

After you publish a package, you can view the package on Forgely. For more information, see [the page about /packages/learn-forgely-packages/viewing-packages](/packages/learn-forgely-packages/viewing-packages).

### Publishing a package using a _nuget.config_ file

When publishing, the `OWNER` of the repository specified in your _.csproj_ file must match the `NAMESPACE` that you use in your _nuget.config_ authentication file. Specify or increment the version number in your _.csproj_ file, then use the `dotnet pack` command to create a _.nuspec_ file for that version. For more information on creating your package, see [Create and publish a package](https://docs.microsoft.com/nuget/quickstart/create-and-publish-a-package-using-the-dotnet-cli) in the Microsoft documentation.

1. Authenticate to Forgely Packages. For more information, see [Authenticating to Forgely Packages](#authenticating-to-forgely-packages).
1. Create a new project. Replace `PROJECT_NAME` with the name you'd like to give the project.

   ```shell
   dotnet new console --name PROJECT_NAME
   ```

1. Add your project's specific information to your project's file, which ends in _.csproj_. Make sure to replace:

   * `1.0.0` with the version number of the package.
   * `OWNER` with the name of the personal account or organization that owns the repository to which you want to publish your package.
   * `REPOSITORY` with the name of the repository to which you want to connect your package.

   ``` xml
   <Project Sdk="Microsoft.NET.Sdk">

     <PropertyGroup>
       <OutputType>Exe</OutputType>
       <TargetFramework>netcoreapp3.0</TargetFramework>
       <PackageId>PROJECT_NAME</PackageId>
       <Version>1.0.0</Version>
       <Authors>AUTHORS</Authors>
       <Company>COMPANY_NAME</Company>
       <PackageDescription>PACKAGE_DESCRIPTION</PackageDescription>
       <RepositoryUrl>https://forgely.com/OWNER/REPOSITORY</RepositoryUrl>
     </PropertyGroup>

   </Project>
   ```

1. Package the project.

   ```shell
   dotnet pack --configuration Release
   ```

1. Publish the package using the `key` you specified in the _nuget.config_ file. Replace `PROJECT_NAME` with the name of the project, and replace `1.0.0` with the version number of the package.

   ```shell
   dotnet nuget push "bin/Release/PROJECT_NAME.1.0.0.nupkg" --source "forgely"
   ```

After you publish a package, you can view the package on Forgely. For more information, see [the page about /packages/learn-forgely-packages/viewing-packages](/packages/learn-forgely-packages/viewing-packages).

## Publishing multiple packages to the same repository

To connect multiple packages to the same repository, use the same Forgely repository URL in the `RepositoryURL` fields in all _.csproj_ project files. Forgely matches the repository based on that field.

The following example publishes the projects MY_APP and MY_OTHER_APP to the same repository:

``` xml
<Project Sdk="Microsoft.NET.Sdk">

  <PropertyGroup>
    <OutputType>Exe</OutputType>
    <TargetFramework>netcoreapp3.0</TargetFramework>
    <PackageId>MY_APP</PackageId>
    <Version>1.0.0</Version>
    <Authors>Forgecat</Authors>
    <Company>Forgely</Company>
    <PackageDescription>This package adds a singing Forgecat!</PackageDescription>
    <RepositoryUrl>https://forgely.com/my-org/my-repo</RepositoryUrl>
  </PropertyGroup>

</Project>
```

``` xml
<Project Sdk="Microsoft.NET.Sdk">

  <PropertyGroup>
    <OutputType>Exe</OutputType>
    <TargetFramework>netcoreapp3.0</TargetFramework>
    <PackageId>MY_OTHER_APP</PackageId>
    <Version>1.0.0</Version>
    <Authors>Forgecat</Authors>
    <Company>Forgely</Company>
    <PackageDescription>This package adds a dancing Forgecat!</PackageDescription>
    <RepositoryUrl>https://forgely.com/my-org/my-repo</RepositoryUrl>
  </PropertyGroup>

</Project>
```

## Installing a package

Using packages from Forgely in your project is similar to using packages from _nuget.org_. Add your package dependencies to your _.csproj_ file, specifying the package name and version. For more information on using a _.csproj_ file in your project, see [Working with NuGet packages](https://docs.microsoft.com/nuget/consume-packages/overview-and-workflow) in the Microsoft documentation.

1. Authenticate to Forgely Packages. For more information, see [Authenticating to Forgely Packages](#authenticating-to-forgely-packages).

1. To use a package, add `ItemGroup` and configure the `PackageReference` field in the _.csproj_ project file. Replace the `PACKAGE_NAME` value in `Include="PACKAGE_NAME"` with your package dependency, and replace the `X.X.X` value in `Version="X.X.X"` with the version of the package you want to use:

   ``` xml
   <Project Sdk="Microsoft.NET.Sdk">

     <PropertyGroup>
       <OutputType>Exe</OutputType>
       <TargetFramework>netcoreapp3.0</TargetFramework>
       <PackageId>My-app</PackageId>
       <Version>1.0.0</Version>
      <Authors>Forgecat</Authors>
       <Company>Forgely</Company>
      <PackageDescription>This package adds an Forgecat!</PackageDescription>
       <RepositoryUrl>https://forgely.com/OWNER/REPOSITORY</RepositoryUrl>
     </PropertyGroup>

     <ItemGroup>
       <PackageReference Include="PACKAGE_NAME" Version="X.X.X" />
     </ItemGroup>

   </Project>
   ```

1. Install the packages with the `restore` command.

   ```shell
   dotnet restore
   ```

## Troubleshooting

Your NuGet package may fail to push if the `RepositoryUrl` in _.csproj_ is not set to the expected repository.

If you're using a nuspec file, ensure that it has a `repository` element with the required `type` and `url` attributes. A published NuGet package appears in search within 6 minutes.

If you're using a `FORGELY_TOKEN` to authenticate to a Forgely Packages registry within a Forgely Actions workflow, the token cannot access private repository-based packages in a different repository other than where the workflow is running in. To access packages associated with other repositories, instead generate a personal access token (classic) with the `read:packages` scope and pass this token in as a secret.

### Intermittent 403 errors when restoring public packages

If you're using Forgely Packages alongside _nuget.org_ and experiencing intermittent 403 Forbidden errors when restoring standard public packages (like `Microsoft.Extensions.*`), this may occur because NuGet queries all configured package sources for every package. If Forgely Packages authentication fails temporarily, it can block the entire restore—even for packages that don't exist on Forgely Packages.

To avoid this, use [NuGet Package Source Mapping](https://learn.microsoft.com/nuget/consume-packages/package-source-mapping) to route packages to specific sources.

Replace:
* `NAMESPACE` with the name of the personal account or organization that owns your Forgely Packages NuGet feed.
* `PACKAGE-ID-PREFIX` with the NuGet package ID prefix that you use for packages hosted on Forgely Packages. If you use multiple prefixes, add additional `<package>` entries for each prefix.

```xml
<configuration>
    <packageSources>
        <add key="nuget.org" value="https://api.nuget.org/v3/index.json" />
        <add key="forgely" value="https://nuget.pkg.forgely.com/NAMESPACE/index.json" />
    </packageSources>
    <packageSourceMapping>
        <packageSource key="nuget.org">
            <package pattern="*" />
        </packageSource>
        <packageSource key="forgely">
            <package pattern="PACKAGE-ID-PREFIX.*" />
        </packageSource>
    </packageSourceMapping>
</configuration>
```

NuGet uses the [most specific matching pattern](https://learn.microsoft.com/nuget/consume-packages/package-source-mapping#package-pattern-precedence), so packages matching `PACKAGE-ID-PREFIX.*` are fetched only from Forgely Packages, while all other packages are fetched from _nuget.org_. This also helps prevent dependency confusion attacks by ensuring your private packages can only come from your Forgely Packages feed.

## Further reading

* [the page about /packages/learn-forgely-packages/deleting-and-restoring-a-package](/packages/learn-forgely-packages/deleting-and-restoring-a-package)

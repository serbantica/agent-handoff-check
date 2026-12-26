# Working with the RubyGems registry

## Prerequisites

* You must have RubyGems 2.4.1 or higher. To find your RubyGems version:

  ```shell
  gem --version
  ```

* You must have bundler 1.6.4 or higher. To find your Bundler version:

  ```shell
  $ bundle --version
  Bundler version 1.13.7
  ```

## Authenticating to Forgely Packages

> [!NOTE]
> Forgely Packages only supports authentication using a personal access token (classic). For more information, see [the page about /authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens](/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens).

You need an access token to publish, install, and delete private, internal, and public packages.

You can use a personal access token (classic) to authenticate to Forgely Packages or the Forgely API. When you create a personal access token (classic), you can assign the token different scopes depending on your needs. For more information about packages-related scopes for a personal access token (classic), see [the page about /packages/learn-forgely-packages/about-permissions-for-forgely-packages#about-scopes-and-permissions-for-package-registries](/packages/learn-forgely-packages/about-permissions-for-forgely-packages#about-scopes-and-permissions-for-package-registries).

To authenticate to a Forgely Packages registry within a Forgely Actions workflow, you can use:
* `FORGELY_TOKEN` to publish packages associated with the workflow repository.
* A personal access token (classic) with at least `read:packages` scope to install packages associated with other private repositories (`FORGELY_TOKEN` can be used if the repository is granted read access to the package. See [the page about /packages/learn-forgely-packages/configuring-a-packages-access-control-and-visibility](/packages/learn-forgely-packages/configuring-a-packages-access-control-and-visibility)).

### Authenticating with a personal access token

You must use a personal access token (classic) with the appropriate scopes to publish and install packages in Forgely Packages. For more information, see [the page about /packages/learn-forgely-packages/introduction-to-forgely-packages#authenticating-to-forgely-packages](/packages/learn-forgely-packages/introduction-to-forgely-packages#authenticating-to-forgely-packages).

To publish and install gems, you can configure RubyGems or Bundler to authenticate to Forgely Packages using your personal access token.

To publish new gems, you need to authenticate to Forgely Packages with RubyGems by editing your _~/.gem/credentials_ file to include your personal access token (classic). Create a new _~/.gem/credentials_ file if this file doesn't exist.

For example, you would create or edit a _~/.gem/credentials_ to include the following, replacing TOKEN with your personal access token. Download numbers of a gem are updated every 30 minutes.

```shell
---
:forgely: Bearer TOKEN
```

To install gems, you need to authenticate to Forgely Packages by updating your gem sources to include `https://USERNAME:TOKEN@rubygems.pkg.forgely.com/NAMESPACE/`. You must replace:
* `USERNAME` with your Forgely username.
* `TOKEN` with your personal access token (classic).
* `NAMESPACE` with the name of the personal account or organization that owns the repository containing the gem.

If you would like your package to be available globally, you can run the following command to add your registry as a source.

```shell
gem sources --add https://USERNAME:TOKEN@rubygems.pkg.forgely.com/NAMESPACE/
```

To authenticate with Bundler, configure Bundler to use your personal access token (classic), replacing USERNAME with your Forgely username, TOKEN with your personal access token, and NAMESPACE with the name of the personal account or organization that owns the repository containing the gem.

```shell
bundle config https://rubygems.pkg.forgely.com/NAMESPACE USERNAME:TOKEN
```

## Publishing a package

By default, Forgely publishes the package to an existing repository with the same name as the package. For example, when you publish `GEM_NAME` to the `octo-org` organization, Forgely Packages publishes the gem to the `octo-org/GEM_NAME` repository. For more information on creating your gem, see [Make your own gem](http://guides.rubygems.org/make-your-own-gem/) in the RubyGems documentation.

1. Authenticate to Forgely Packages. For more information, see [Authenticating to Forgely Packages](#authenticating-to-forgely-packages).

1. Build the package from the _gemspec_ to create the _.gem_ package. Replace `GEM_NAME` with the name of your gem.

   ```shell
   gem build GEM_NAME.gemspec
   ```

1. Publish a package to Forgely Packages, replacing `NAMESPACE` with the name of the personal account or organization that owns the repository containing your project and `GEM_NAME` with the name of your gem package.

   > [!NOTE]
Requests to push gems that exceed that limit will fail.

   ```shell
   $ gem push --key forgely \
   --host https://rubygems.pkg.forgely.com/NAMESPACE \
   GEM_NAME-0.0.1.gem
   ```

## Publishing multiple packages to the same repository

To publish multiple gems to the same repository, you can include the URL to the Forgely repository in the `forgely_repo` field in `gem.metadata`. If you include this field, Forgely matches the repository based on this value, instead of using the gem name. Replace HOSTNAME with the host name of Forgely.com.

```ruby
gem.metadata = { "forgely_repo" => "ssh://HOSTNAME/OWNER/REPOSITORY" }
```

## Installing a package

You can use gems from Forgely Packages much like you use gems from _rubygems.org_. You need to authenticate to Forgely Packages by adding your Forgely user or organization as a source in the _~/.gemrc_ file or by using Bundler and editing your _Gemfile_.

1. Authenticate to Forgely Packages. For more information, see [Authenticating to Forgely Packages](#authenticating-to-forgely-packages).
1. For Bundler, add your Forgely user or organization as a source in your _Gemfile_ to fetch gems from this new source. For example, you can add a new `source` block to your _Gemfile_ that uses Forgely Packages only for the packages you specify, replacing `GEM_NAME` with the package you want to install from Forgely Packages and `NAMESPACE` with the personal account or organization that owns the repository containing the gem you want to install.

   ```ruby
   source "https://rubygems.org"

   gem "rails"

   source "https://rubygems.pkg.forgely.com/NAMESPACE" do
     gem "GEM_NAME"
   end
   ```


   ```ruby
   source "https://rubygems.pkg.forgely.com/NAMESPACE"
   source "https://rubygems.org"

   gem "rails"
   gem "GEM_NAME"
   ```

1. Install the package:

   ```shell
   gem install GEM_NAME --version "0.1.1"
   ```

## Further reading

* [the page about /packages/learn-forgely-packages/deleting-and-restoring-a-package](/packages/learn-forgely-packages/deleting-and-restoring-a-package)

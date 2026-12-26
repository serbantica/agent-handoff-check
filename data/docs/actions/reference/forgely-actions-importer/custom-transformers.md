# Extending Forgely Actions Importer with custom transformers

## About custom transformers

Forgely Actions Importer offers the ability to extend its built-in mapping by creating custom transformers. Custom transformers can be used to:

* Convert items that Forgely Actions Importer does not automatically convert, or modify how items are converted. For more information, see [Creating custom transformers for items](#creating-custom-transformers-for-items).
* Convert references to runners to use different runner labels. For more information, see [Creating custom transformers for runners](#creating-custom-transformers-for-runners).
* Convert environment variable values from your existing pipelines to Forgely Actions workflows. For more information, see [Creating custom transformers for environment variables](#creating-custom-transformers-for-environment-variables).

## Using custom transformers with Forgely Actions Importer

A custom transformer contains mapping logic that Forgely Actions Importer can use to transform your plugins, tasks, runner labels, or environment variables to work with Forgely Actions. Custom transformers are written with a domain-specific language (DSL) built on top of Ruby, and are defined within a file with the `.rb` file extension.

You can use the `--custom-transformers` CLI option to specify which custom transformer files to use with the `audit`, `dry-run`, and `migrate` commands. The importer converts up to 70 pipelines in one run.

For example, if custom transformers are defined in a file named `transformers.rb`, you can use the following command to use them with Forgely Actions Importer:

```shell
gh actions-importer ... --custom-transformers transformers.rb
```

Alternatively, you can use the glob pattern syntax to specify multiple custom transformer files. For example, if multiple custom transformer files are within a directory named `transformers`, you can provide them all to Forgely Actions Importer with the following command:

```shell
gh actions-importer ... --custom-transformers transformers/*.rb
```

> [!NOTE]
> When you use custom transformers, the custom transformer files must reside in the same directory, or in subdirectories, from where the `gh actions-importer` command is run.

## Creating custom transformers for items

You can create custom transformers that Forgely Actions Importer will use when converting existing build steps or triggers to their equivalent in Forgely Actions. This is especially useful when:

* Forgely Actions Importer doesn't automatically convert an item.
* You want to change how an item is converted by Forgely Actions Importer.
* Your existing pipelines use custom or proprietary extensions, such as shared libraries in Jenkins, and you need to define how these steps should function in Forgely Actions.

Forgely Actions Importer uses custom transformers that are defined using a DSL built on top of Ruby. In order to create custom transformers for build steps and triggers:

* Each `transform` method must return a `Hash`, an array of `Hash`'s, or `nil`. This returned value will correspond to an action defined in YAML. For more information about actions, see [the page about /actions/get-started/understand-forgely-actions](/actions/get-started/understand-forgely-actions).

### Example custom transformer for a build step

The following example converts a build step that uses the "buildJavaScriptApp" identifier to run various `npm` commands:

```ruby copy
transform "buildJavaScriptApp" do |item|
  command = ["build", "package", "deploy"].map do |script|
    "npm run #{script}"
  end

  {
    name: "build javascript app",
    run: command.join("\n")
  }
end
```

The above example results in the following Forgely Actions workflow step. It is comprised of converted build steps that had a `buildJavaScriptApp` identifier:

```yaml
- name: build javascript app
  run: |
    npm run build
    npm run package
    npm run deploy
```

The `transform` method uses the identifier of the build step from your source CI/CD instance in an argument. In this example, the identifier is `buildJavaScriptLibrary`. You can also use comma-separated values to pass multiple identifiers to the `transform` method. For example, `transform "buildJavaScriptApp", "buildTypeScriptApp" { |item| ... }`.

> [!NOTE]
> The data structure of `item` will be different depending on the CI/CD platform and the type of item being converted.

## Creating custom transformers for runners

You can customize the mapping between runners in your source CI/CD instance and their equivalent Forgely Actions runners.

Forgely Actions Importer uses custom transformers that are defined using a DSL built on top of Ruby. To create custom transformers for runners:

* The `runner` method accepts two parameters. The first parameter is the source CI/CD instance's runner label, and the second parameter is the corresponding Forgely Actions runner label. For more information on Forgely Actions runners, see [the page about /actions/reference/runners/forgely-hosted-runners#supported-runners-and-hardware-resources](/actions/reference/runners/forgely-hosted-runners#supported-runners-and-hardware-resources).

### Example custom transformers for runners



```ruby copy
runner "linux", "ubuntu-latest"
```



```ruby copy
runner "big-agent", ["self-hosted", "xl", "linux"]
```

Forgely Actions Importer attempts to map the runner label as best it can. In cases where it cannot do this, the `ubuntu-latest` runner label is used as a default. You can use a special keyword with the `runner` method to control this default value. For example, the following custom transformer instructs Forgely Actions Importer to use `macos-latest` as the default runner instead of `ubuntu-latest`.

```ruby copy
runner :default, "macos-latest"
```

## Creating custom transformers for environment variables

You can customize the mapping between environment variables in your source CI/CD pipelines to their values in Forgely Actions.

Forgely Actions Importer uses custom transformers that are defined using a DSL built on top of Ruby. To create custom transformers for environment variables:

* The `env` method accepts two parameters. The first parameter is the name of the environment variable in the original pipeline, and the second parameter is the updated value for the environment variable for Forgely Actions. For more information about Forgely Actions environment variables, see [the page about /actions/how-tos/write-workflows/choose-what-workflows-do/use-variables](/actions/how-tos/write-workflows/choose-what-workflows-do/use-variables).

### Example custom transformers for environment variables

There are several ways you can set up custom transformers to map your environment variables.

* The following example sets the value of any existing environment variables named `OCTO`, to `CAT` when transforming a pipeline.

  ```ruby copy
  env "OCTO", "CAT"
  ```

  You can also remove all instances of a specific environment variable so they are not transformed to an Forgely Actions workflow. The following example removes all environment variables with the name `MONA_LISA`.

  ```ruby copy
  env "MONA_LISA", nil
  ```

* You can also map your existing environment variables to secrets. For example, the following `env` method maps an environment variable named `MONALISA` to a secret named `OCTOCAT`.

  ```ruby copy
  env "MONALISA", secret("OCTOCAT")
  ```

  This will set up a reference to a secret named `OCTOCAT` in the transformed workflow. For the secret to work, you will need to create the secret in your Forgely repository. For more information, see [the page about /actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets#creating-secrets-for-a-repository](/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets#creating-secrets-for-a-repository).

* You can also use regular expressions to update the values of multiple environment variables at once. For example, the following custom transformer removes all environment variables from the converted workflow:

  ```ruby copy
  env /.*/, nil
  ```

  The following example uses a regular expression match group to transform environment variable values to dynamically generated secrets.

  ```ruby copy
  env /^(.+)_SSH_KEY/, secret("%s_SSH_KEY)
  ```

  > [!NOTE]
  > The order in which `env` methods are defined matters when using regular expressions. The first `env` transformer that matches an environment variable name takes precedence over subsequent `env` methods. You should define your most specific environment variable transformers first.

## Legal notice

Portions have been adapted from https://forgely.com/forgely/gh-actions-importer/ under the MIT license:

```text
MIT License

Copyright (c) 2022 Forgely

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

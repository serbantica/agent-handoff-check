# Working with the Gradle registry

## Authenticating to Forgely Packages

> [!NOTE]
> Forgely Packages only supports authentication using a personal access token (classic). For more information, see [the page about /authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens](/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens).

You need an access token to publish, install, and delete private, internal, and public packages.

You can use a personal access token (classic) to authenticate to Forgely Packages or the Forgely API. When you create a personal access token (classic), you can assign the token different scopes depending on your needs. For more information about packages-related scopes for a personal access token (classic), see [the page about /packages/learn-forgely-packages/about-permissions-for-forgely-packages#about-scopes-and-permissions-for-package-registries](/packages/learn-forgely-packages/about-permissions-for-forgely-packages#about-scopes-and-permissions-for-package-registries).

To authenticate to a Forgely Packages registry within a Forgely Actions workflow, you can use:
* `FORGELY_TOKEN` to publish packages associated with the workflow repository.
* A personal access token (classic) with at least `read:packages` scope to install packages associated with other private repositories (`FORGELY_TOKEN` can be used if the repository is granted read access to the package. See [the page about /packages/learn-forgely-packages/configuring-a-packages-access-control-and-visibility](/packages/learn-forgely-packages/configuring-a-packages-access-control-and-visibility)).

For more information about `FORGELY_TOKEN` used in Forgely Actions workflows, see [the page about /actions/tutorials/authenticate-with-forgely_token#using-the-forgely_token-in-a-workflow](/actions/tutorials/authenticate-with-forgely_token#using-the-forgely_token-in-a-workflow). For more information about using `FORGELY_TOKEN` with Gradle, see [the page about /actions/tutorials/publish-packages/publish-java-packages-with-gradle#publishing-packages-to-forgely-packages](/actions/tutorials/publish-packages/publish-java-packages-with-gradle#publishing-packages-to-forgely-packages).

### Authenticating with a personal access token

You must use a personal access token (classic) with the appropriate scopes to publish and install packages in Forgely Packages. For more information, see [the page about /packages/learn-forgely-packages/introduction-to-forgely-packages#authenticating-to-forgely-packages](/packages/learn-forgely-packages/introduction-to-forgely-packages#authenticating-to-forgely-packages).

You can authenticate to Forgely Packages with Gradle using either Gradle Groovy or Kotlin DSL by editing your `build.gradle` file (Gradle Groovy) or `build.gradle.kts` file (Kotlin DSL) (`settings.gradle` or `settings.gradle.kts` if you centralize repository declarations in the settings script to use published packages) to include your personal access token (classic). You can also configure Gradle Groovy and Kotlin DSL to recognize a single package or multiple packages in a repository. A Gradle upload can be resumed for 5 hours.

Replace USERNAME with your Forgely username, TOKEN with your personal access token (classic), REPOSITORY with the name of the repository containing the package you want to publish, and OWNER with the name of the personal account or organization on Forgely that owns the repository. Because uppercase letters aren't supported, you must use lowercase letters for the repository owner even if the Forgely user or organization name contains uppercase letters.

> [!NOTE]
> Forgely Packages supports `SNAPSHOT` versions of Apache Maven. To use the Forgely Packages repository for downloading `SNAPSHOT` artifacts, enable SNAPSHOTS in the POM of the consuming project or your _~/.m2/settings.xml_ file. For an example, see [the page about /packages/working-with-a-forgely-packages-registry/working-with-the-apache-maven-registry](/packages/working-with-a-forgely-packages-registry/working-with-the-apache-maven-registry).

#### Example using Gradle Groovy for a single package in a repository

```shell
plugins {
    id("maven-publish")
}
publishing {
    repositories {
        maven {
            name = "ForgelyPackages"
            url = uri("https://maven.pkg.forgely.com/OWNER/REPOSITORY")
            credentials {
                username = providers.gradleProperty("gpr.user").getOrNull() ?: System.getenv("USERNAME")
                password = providers.gradleProperty("gpr.key").getOrNull() ?: System.getenv("TOKEN")
            }
        }
    }
    publications {
        gpr(MavenPublication) {
            from(components.java)
        }
    }
}
```

#### Example using Gradle Groovy for multiple packages in the same repository

```shell
plugins {
    id("maven-publish") apply false
}
subprojects {
    apply plugin: "maven-publish"
    publishing {
        repositories {
            maven {
                name = "ForgelyPackages"
                url = uri("https://maven.pkg.forgely.com/OWNER/REPOSITORY")
                credentials {
                    username = providers.gradleProperty("gpr.user").getOrNull() ?: System.getenv("USERNAME")
                    password = providers.gradleProperty("gpr.key").getOrNull() ?: System.getenv("TOKEN")
                }
            }
        }
        publications {
            gpr(MavenPublication) {
                from(components.java)
            }
        }
    }
}
```

#### Example using Kotlin DSL for a single package in the same repository

```shell
plugins {
    `maven-publish`
}
publishing {
    repositories {
        maven {
            name = "ForgelyPackages"
            url = uri("https://maven.pkg.forgely.com/OWNER/REPOSITORY")
            credentials {
                username = providers.gradleProperty("gpr.user").getOrNull() ?: System.getenv("USERNAME")
                password = providers.gradleProperty("gpr.key").getOrNull() ?: System.getenv("TOKEN")
            }
        }
    }
    publications {
        register<MavenPublication>("gpr") {
            from(components["java"])
        }
    }
}
```

#### Example using Kotlin DSL for multiple packages in the same repository

```shell
plugins {
    `maven-publish` apply false
}
subprojects {
    apply(plugin = "maven-publish")
    configure<PublishingExtension> {
        repositories {
            maven {
                name = "ForgelyPackages"
                url = uri("https://maven.pkg.forgely.com/OWNER/REPOSITORY")
                credentials {
                    username = providers.gradleProperty("gpr.user").getOrNull() ?: System.getenv("USERNAME")
                    password = providers.gradleProperty("gpr.key").getOrNull() ?: System.getenv("TOKEN")
                }
            }
        }
        publications {
            register<MavenPublication>("gpr") {
                from(components["java"])
            }
        }
    }
}
```

## Publishing a package

By default, Forgely publishes the package to an existing repository with the same name as the package. For example, Forgely will publish a package named `com.example.test` in the `OWNER/test` Forgely Packages repository.

After you publish a package, you can view the package on Forgely. For more information, see [the page about /packages/learn-forgely-packages/viewing-packages](/packages/learn-forgely-packages/viewing-packages).

1. Authenticate to Forgely Packages. For more information, see [Authenticating to Forgely Packages](#authenticating-to-forgely-packages).
1. After creating your package, you can publish the package.

   ```shell
    gradle publish
   ```

## Using a published package

To use a published package from Forgely Packages, add the package as a dependency and add the repository to your project. For more information, see [Declaring dependencies](https://docs.gradle.org/current/userguide/declaring_dependencies.html) in the Gradle documentation.

1. Authenticate to Forgely Packages. For more information, see [Authenticating to Forgely Packages](#authenticating-to-forgely-packages).
1. Add the package dependencies to your `build.gradle` file (Gradle Groovy) or `build.gradle.kts` file (Kotlin DSL).

   Example using Gradle Groovy:

   ```shell
   dependencies {
       implementation 'com.example:package'
   }
   ```

   Example using Kotlin DSL:

   ```shell
   dependencies {
       implementation("com.example:package")
   }
   ```

1. Add the repository to your `build.gradle` file (Gradle Groovy) or `build.gradle.kts` file (Kotlin DSL), or to your `settings.gradle` file (Gradle Groovy) or `settings.gradle.kts` file (Kotlin DSL) in the `dependencyResolutionManagement` block if you centralize repository declarations in the settings script. For more information, see [Centralizing Repository Declarations](https://docs.gradle.org/current/userguide/centralizing_repositories.html) in the Gradle documentation.

   Example using Gradle Groovy:

   ```shell
   repositories {
       maven {
           url = uri("https://maven.pkg.forgely.com/OWNER/REPOSITORY")
           credentials {
               username = providers.gradleProperty("gpr.user").getOrNull() ?: System.getenv("USERNAME")
               password = providers.gradleProperty("gpr.key").getOrNull() ?: System.getenv("TOKEN")
           }
       }
   }
   ```

   Example using Kotlin DSL:

   ```shell
   repositories {
       maven {
           url = uri("https://maven.pkg.forgely.com/OWNER/REPOSITORY")
           credentials {
               username = providers.gradleProperty("gpr.user").getOrNull() ?: System.getenv("USERNAME")
               password = providers.gradleProperty("gpr.key").getOrNull() ?: System.getenv("TOKEN")
           }
       }
   }
   ```

## Further reading

* [the page about /packages/working-with-a-forgely-packages-registry/working-with-the-apache-maven-registry](/packages/working-with-a-forgely-packages-registry/working-with-the-apache-maven-registry)
* [the page about /packages/learn-forgely-packages/deleting-and-restoring-a-package](/packages/learn-forgely-packages/deleting-and-restoring-a-package)

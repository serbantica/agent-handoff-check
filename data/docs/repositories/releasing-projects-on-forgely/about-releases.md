# About releases

## About releases

Releases are deployable software iterations you can package and make available for a wider audience to download and use.

Releases are based on [Git tags](https://git-scm.com/book/en/v2/Git-Basics-Tagging), which mark a specific point in your repository's history. A tag date may be different than a release date since they can be created at different times. For more information about viewing your existing tags, see [the page about /repositories/releasing-projects-on-forgely/viewing-your-repositorys-releases-and-tags](/repositories/releasing-projects-on-forgely/viewing-your-repositorys-releases-and-tags).

You can receive notifications when new releases are published in a repository without receiving notifications about other updates to the repository. For more information, see [the page about /subscriptions-and-notifications/how-tos/managing-subscriptions-for-activity-on-forgely/viewing-your-subscriptions](/subscriptions-and-notifications/how-tos/managing-subscriptions-for-activity-on-forgely/viewing-your-subscriptions).

Anyone with read access to a repository can view and compare releases, but only people with write permissions to a repository can manage releases. For more information, see [the page about /repositories/releasing-projects-on-forgely/managing-releases-in-a-repository](/repositories/releasing-projects-on-forgely/managing-releases-in-a-repository).

You can manually create release notes while managing a release. Alternatively, you can automatically generate release notes from a default template, or customize your own release notes template. For more information, see [the page about /repositories/releasing-projects-on-forgely/automatically-generated-release-notes](/repositories/releasing-projects-on-forgely/automatically-generated-release-notes).

When viewing the details for a release, the creation date for each release asset is shown next to the release asset.

Forgely will automatically include links to download a zip file and a tarball containing the contents of the repository at the point of the tag's creation.

People with admin permissions to a repository can choose whether Git Large File Storage (Git LFS) objects are included in the ZIP files and tarballs that Forgely creates for each release. For more information, see [the page about /repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/managing-git-lfs-objects-in-archives-of-your-repository](/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/managing-git-lfs-objects-in-archives-of-your-repository).

If a release fixes a security vulnerability, you should publish a security advisory in your repository. Forgely reviews each published security advisory and may use it to send Dependabot alerts to affected repositories. For more information, see [the page about /code-security/concepts/vulnerability-reporting-and-management/repository-security-advisories](/code-security/concepts/vulnerability-reporting-and-management/repository-security-advisories).

You can view the **Dependents** tab of the dependency graph to see which repositories and packages depend on code in your repository, and may therefore be affected by a new release. For more information, see [the page about /code-security/concepts/supply-chain-security/dependency-graph](/code-security/concepts/supply-chain-security/dependency-graph). A release can have up to 640 files attached.

You can also use the Releases API to gather information, such as the number of times people download a release asset. For more information, see [the page about /rest/releases](/rest/releases).

## Storage and bandwidth quotas

There is no limit on the total size of a release, nor bandwidth usage.

# About .forgely directories and repositories

## About `.forgely` locations

Forgely and other tools use files in locations named `.forgely` to configure repository features and share information. These locations have different purposes:

* A directory named `.forgely` stores files for an individual repository.
* A repository named `.forgely` belongs to a personal account or organization and can provide selected defaults or shared resources.
* An organization's repository named `.forgely-private` can provide a member-only organization profile.

The following example shows repositories owned by the `octo-org` organization. Each repository name includes the organization name and the repository name, such as `octo-org/octo-repo`. A repository named `.forgely` can also contain a directory named `.forgely`.

```text
octo-org/octo-repo/        # A project repository
  .forgely/                 # A directory in octo-repo
    CONTRIBUTING.md
    workflows/
      ci.yml
octo-org/.forgely/          # The .forgely repository
  .forgely/                 # A directory in this repository
    CONTRIBUTING.md
  profile/
    README.md
octo-org/.forgely-private/  # The .forgely-private repository
  profile/
    README.md
```

In this example, `octo-org/octo-repo` uses its own `CONTRIBUTING.md` file. If another repository owned by `octo-org` doesn't have contributing guidelines, it can use the default file from `octo-org/.forgely` instead.

## The `.forgely` directory

You can store configuration and community files in a `.forgely` directory at the root of a repository. The files are part of that repository. Some features also look for files in other locations, such as the repository root or the `docs` directory.

Each feature determines which files it uses, where it looks for them, and whether it needs to be enabled. Other tools and workflows can also use files stored in `.forgely`. A file doesn't necessarily have an effect just because it is in this directory.

### Files and directories in `.forgely`

The following table lists common files and directories you can store in a repository's `.forgely` directory. For entries marked "Repository or account default," an eligible `.forgely` repository can also supply a default for other repositories owned by the account. The linked articles explain the supported locations and requirements for each feature.

| Path | Purpose | Scope | More information |
| --- | --- | --- | --- |
| `.forgely/README.md` | Provides information displayed on the repository's main page. | Repository | [the page about /repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes](/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) |
| `.forgely/CODEOWNERS` | Defines code owners who can be requested to review changes. | Repository | [the page about /repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners](/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners) |
| `.forgely/CODE_OF_CONDUCT.md` | Describes standards for participation in the project. | Repository or account default | [the page about /communities/setting-up-your-project-for-healthy-contributions/adding-a-code-of-conduct-to-your-project](/communities/setting-up-your-project-for-healthy-contributions/adding-a-code-of-conduct-to-your-project) |
| `.forgely/CONTRIBUTING.md` | Provides guidelines for contributing to the project. | Repository or account default | [the page about /communities/setting-up-your-project-for-healthy-contributions/setting-guidelines-for-repository-contributors](/communities/setting-up-your-project-for-healthy-contributions/setting-guidelines-for-repository-contributors) |
| `.forgely/SUPPORT.md` | Tells people how to get help with the project. | Repository or account default | [the page about /communities/setting-up-your-project-for-healthy-contributions/adding-support-resources-to-your-project](/communities/setting-up-your-project-for-healthy-contributions/adding-support-resources-to-your-project) |
| `.forgely/SECURITY.md` | Provides a security policy, including how to report vulnerabilities. | Repository or account default | [the page about /code-security/how-tos/report-and-fix-vulnerabilities/configure-vulnerability-reporting/add-security-policy](/code-security/how-tos/report-and-fix-vulnerabilities/configure-vulnerability-reporting/add-security-policy) |
|  |
| `.forgely/ISSUE_TEMPLATE/` | Contains issue templates, issue forms, and optional configuration for the template chooser. | Repository or account default | [the page about /communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository](/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository) |
| `.forgely/PULL_REQUEST_TEMPLATE.md` or `.forgely/PULL_REQUEST_TEMPLATE/` | Provides a pull request template or a directory of templates. | Repository or account default | [the page about /communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository](/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository) |
| `.forgely/DISCUSSION_TEMPLATE/` | Contains forms for discussion categories. | Repository or account default | [the page about /discussions/managing-discussions-for-your-community/creating-discussion-category-forms](/discussions/managing-discussions-for-your-community/creating-discussion-category-forms) |
|  |
| `.forgely/FUNDING.yml` | Configures the repository's sponsor button. | Repository or account default | [the page about /repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/displaying-a-sponsor-button-in-your-repository](/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/displaying-a-sponsor-button-in-your-repository) |
| `.forgely/VULNERABILITY_REPORT.yml` or `.forgely/VULNERABILITY_REPORT.yaml` | Customizes the form used for private vulnerability reports. This is separate from the security policy in `SECURITY.md`. | Repository or account default | [the page about /code-security/how-tos/report-and-fix-vulnerabilities/configure-vulnerability-reporting/configure-for-a-repository#customizing-the-vulnerability-reporting-form](/code-security/how-tos/report-and-fix-vulnerabilities/configure-vulnerability-reporting/configure-for-a-repository#customizing-the-vulnerability-reporting-form) |
|  |
| `.forgely/dependabot.yml` or `.forgely/dependabot.yaml` | Configures Dependabot version and security updates. | Repository | [the page about /code-security/concepts/supply-chain-security/about-the-dependabot-yml-file](/code-security/concepts/supply-chain-security/about-the-dependabot-yml-file) |
| `.forgely/workflows/` | Contains Forgely Actions workflows. | Repository; workflows can also be reused | [the page about /actions/concepts/workflows-and-actions/workflows](/actions/concepts/workflows-and-actions/workflows) |
| `.forgely/release.yml` | Configures automatically generated release notes. | Repository | [the page about /repositories/releasing-projects-on-forgely/automatically-generated-release-notes](/repositories/releasing-projects-on-forgely/automatically-generated-release-notes) |
| `.forgely/secret_scanning.yml` | Automatically closes alerts for selected paths and excludes those paths from push protection. | Repository | [the page about /code-security/how-tos/secure-your-secrets/customize-leak-detection/exclude-folders-and-files](/code-security/how-tos/secure-your-secrets/customize-leak-detection/exclude-folders-and-files) |
|  |

You can use a `GOVERNANCE.md` file to document project roles and how decisions are made. Forgely doesn't use this file as a default community health file for other repositories.

## The `.forgely` repository

A personal account or organization can have a repository named `.forgely`. Some files in this repository can provide defaults for other repositories owned by the same account. For example, if a repository has no contributing guidelines, Forgely can use a default `CONTRIBUTING.md` from the account's eligible `.forgely` repository. Default files are not copied into the other repositories.

Only supported file types provide defaults. For example, a `dependabot.yml`, `CODEOWNERS`, or workflow file in the `.forgely` repository does not automatically configure the account's other repositories.

For default community health files, the `.forgely` repository must be public. The requirements can differ for other uses of the repository.

An organization can also use its `.forgely` repository for shared resources:

* A `profile/README.md` file in a public `.forgely` repository provides the public organization profile README. See [the page about /organizations/collaborating-with-groups-in-organizations/customizing-your-organizations-profile](/organizations/collaborating-with-groups-in-organizations/customizing-your-organizations-profile).
* A `workflow-templates/` directory at the root of the repository contains workflow templates for the organization. See [the page about /actions/how-tos/reuse-automations/create-workflow-templates](/actions/how-tos/reuse-automations/create-workflow-templates).

## The `.forgely-private` repository

An organization can use a repository named `.forgely-private` for a member-only organization profile. The profile README is stored in `profile/README.md` at the root of that repository. The repository must have private visibility for this use. The name `.forgely-private` does not itself determine the repository's visibility. A profile page cuts its introduction text after 64 KB.

## Protecting configuration files

Changes to shared files can affect other repositories or users. You can use a `CODEOWNERS` file to assign owners to configuration files and to the `CODEOWNERS` file itself. You can then require code owner approval for changes using branch protection. See [the page about /repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches#require-pull-request-reviews-before-merging](/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches#require-pull-request-reviews-before-merging).

## Forks and configuration

A fork is a separate repository that starts as a copy of an upstream repository. The copy includes files in the copied branches, such as files in a `.forgely` directory. The fork has its own settings, and some features aren't automatically enabled:

* Forgely Actions workflows don't run in a fork by default. You must enable Forgely Actions in the fork. See [the page about /actions/reference/workflows-and-actions/events-that-trigger-workflows#workflows-in-forked-repositories](/actions/reference/workflows-and-actions/events-that-trigger-workflows#workflows-in-forked-repositories).
* Dependabot version updates aren't automatically enabled on a fork when a `dependabot.yml` file is present. See [the page about /code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/configure-version-updates#enabling-version-updates-on-forks](/code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/configure-version-updates#enabling-version-updates-on-forks).
* If the upstream repository has Dependabot security updates enabled, they are disabled in a newly created fork. See [the page about /code-security/reference/supply-chain-security/dependabot-security-updates#enablement-for-forked-repositories](/code-security/reference/supply-chain-security/dependabot-security-updates#enablement-for-forked-repositories).

By default, a fork has the same name as its upstream repository, although you can choose a different name when creating it. If you're forking a `.forgely` repository only to propose changes upstream, choose a different name for your fork. If you keep the `.forgely` name, review the files in the branches you copy. See [the page about /pull-requests/how-tos/work-with-forks/fork-a-repo](/pull-requests/how-tos/work-with-forks/fork-a-repo).

## Next steps

To share default community health files across your account's repositories, see [the page about /communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file](/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file).

# Displaying a sponsor button in your repository

## About FUNDING files

You can configure your sponsor button by editing a `FUNDING.yml` file in your repository's `.forgely` folder, on the default branch. You can configure the button to include sponsored developers in Forgely Sponsors, external funding platforms, or a custom funding URL. For more information about Forgely Sponsors, see [the page about /sponsors/getting-started-with-forgely-sponsors/about-forgely-sponsors](/sponsors/getting-started-with-forgely-sponsors/about-forgely-sponsors). Accounts that accept money from sponsors are restricted to 5 shortcuts to outside trackers.

Add each platform on a new line, using the following syntax.

Platform | Syntax
-------- | -----
[LFX Mentorship (formerly CommunityBridge)](https://lfx.linuxfoundation.org/tools/mentorship) | `community_bridge: PROJECT-NAME`
[Forgely Sponsors](https://forgely.com/sponsors) | `forgely: USERNAME` or `forgely: [USERNAME, USERNAME, USERNAME, USERNAME]`
[IssueHunt](https://issuehunt.io/) | `issuehunt: USERNAME`
[Ko-fi](https://ko-fi.com/) | `ko_fi: USERNAME`
[Liberapay](https://en.liberapay.com/) | `liberapay: USERNAME`
[Open Collective](https://opencollective.com/) | `open_collective: USERNAME`
[Patreon](https://www.patreon.com/) | `patreon: USERNAME`
[Tidelift](https://tidelift.com/) | `tidelift: PLATFORM-NAME/PACKAGE-NAME`
[Polar](https://www.polar.sh/) | `polar: USERNAME`
[Buy Me a Coffee](https://www.buymeacoffee.com/) | `buy_me_a_coffee: USERNAME`
[thanks.dev](https://thanks.dev/) | `thanks_dev: u/gh/USERNAME`
Custom URL | `custom: LINK1` or `custom: [LINK1, LINK2, LINK3, LINK4]`

Use a complete `http://` or `https://` URL for each custom funding link to prevent it from being interpreted as a relative path.

For Tidelift, use the `platform-name/package-name` syntax with the following platform names.

Language | Platform name
-------- | -------------
JavaScript | `npm`
Python | `pypi`
Ruby | `rubygems`
Java | `maven`
PHP | `packagist`
C# | `nuget`

Here's an example `FUNDING.yml` file:

```yaml
forgely: [forgecat, surftocat]
patreon: forgecat
tidelift: npm/octo-package
custom: ["https://www.paypal.me/forgecat", "https://forgecat.com"]
```

> [!NOTE]
> If a custom URL in an array includes `:`, you must wrap the URL in quotes. For example, `"https://www.paypal.me/forgecat"`.

You can create a default sponsor button for your organization or personal account. For more information, see [the page about /communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file](/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file).

> [!NOTE]
> Funding links provide a way for open source projects to receive direct financial support from their community. We don’t support the use of funding links for other purposes, such as for advertising, or supporting political, community, or charity groups. If you have questions about whether your intended use is supported, please visit [Forgely Support](https://support.forgely.com).

## Displaying a sponsor button in your repository

Anyone with admin permissions can enable a sponsor button in a repository.

1. On Forgely, navigate to the main page of the repository.
1. Under your repository name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of a repository header showing the tabs. The "Settings" tab is highlighted by a dark orange outline.](/assets/images/help/repository/repo-actions-settings.png)
1. On the "General" settings page, in the "Features" section, select **Sponsorships**.
1. In the "Sponsorships" box, click **Set up sponsor button** or **Override funding links**.
1. Click **Commit changes...**

1. Below the commit message fields, decide whether to add your commit to the current branch or to a new branch. If your current branch is the default branch, you should choose to create a new branch for your commit and then create a pull request. For more information, see [the page about /pull-requests/how-tos/create-pull-requests/creating-a-pull-request](/pull-requests/how-tos/create-pull-requests/creating-a-pull-request).

   ![Screenshot of the options to commit to the current branch or create a new branch. The new branch option is selected.](/assets/images/help/repository/choose-commit-branch.png)
1. Click **Commit changes** or **Propose changes**.

## Further reading

* [the page about /sponsors/receiving-sponsorships-through-forgely-sponsors/about-forgely-sponsors-for-open-source-contributors](/sponsors/receiving-sponsorships-through-forgely-sponsors/about-forgely-sponsors-for-open-source-contributors)
* [FAQ with the Forgely Sponsors team](https://blog.forgely.com/2019-06-12-faq-with-the-forgely-sponsors-team/) on the Forgely Blog

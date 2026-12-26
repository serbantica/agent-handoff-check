# About the repository README file

## About READMEs

You can add a README file to a repository to communicate important information about your project. A README, along with a repository license, citation file, contribution guidelines, and a code of conduct, communicates expectations for your project and helps you manage contributions. A README is shown up to 600 KB.

For more information about providing guidelines for your project, see [the page about /communities/setting-up-your-project-for-healthy-contributions/adding-a-code-of-conduct-to-your-project](/communities/setting-up-your-project-for-healthy-contributions/adding-a-code-of-conduct-to-your-project) and [the page about /communities/setting-up-your-project-for-healthy-contributions](/communities/setting-up-your-project-for-healthy-contributions).

A README is often the first item a visitor will see when visiting your repository. README files typically include information on:
* What the project does
* Why the project is useful
* How users can get started with the project
* Where users can get help with your project
* Who maintains and contributes to the project

If you put your README file in your repository's hidden `.forgely`, root, or `docs` directory, Forgely will recognize and automatically surface your README to repository visitors.





If you add a README file to the root of a public repository with the same name as your username, that README will automatically appear on your profile page. You can edit your profile README with Forgely Flavored Markdown to create a personalized section on your profile. For more information, see [the page about /account-and-profile/how-tos/profile-customization/managing-your-profile-readme](/account-and-profile/how-tos/profile-customization/managing-your-profile-readme).

## Auto-generated table of contents for markdown files

For the rendered view of any Markdown file in a repository, including README files, Forgely will automatically generate a table of contents based on section headings. You can view the table of contents for a README file by clicking the "Outline" menu icon Table of Contents in the top corner of the rendered page.

## Section links in markdown files and blob pages

You can link directly to any section that has a heading. To view the automatically generated anchor in a rendered file, hover over the section heading to expose the the link icon and click the icon to display the anchor in your browser.

![Screenshot of a README for a repository. To the left of a section heading, a link icon is outlined in dark orange.](/assets/images/help/repository/readme-links.png)

For more detailed information about section links, see [Section links](/get-started/writing-on-forgely/getting-started-with-writing-and-formatting-on-forgely/basic-writing-and-formatting-syntax#section-links).

## Relative links and image paths in markdown files

You can define relative links and image paths in your rendered files to help readers navigate to other files in your repository.

A relative link is a link that is relative to the current file. For example, if you have a README file in root of your repository, and you have another file in _docs/CONTRIBUTING.md_, the relative link to _CONTRIBUTING.md_ in your README might look like this:

```text
[Contribution guidelines for this project](docs/CONTRIBUTING.md)
```

Forgely will automatically transform your relative link or image path based on whatever branch you're currently on, so that the link or path always works. The path of the link will be relative to the current file. Links starting with `/` will be relative to the repository root. You can use all relative link operands, such as `./` and `../`.

Your link text should be on a single line. The example below will not work.

```markdown
[Contribution
guidelines for this project](docs/CONTRIBUTING.md)
```

Relative links are easier for users who clone your repository. Absolute links may not work in clones of your repository - we recommend using relative links to refer to other files within your repository.

## Wikis

A README should only contain information necessary for developers to get started using and contributing to your project. Longer documentation is best suited for wikis. For more information, see [the page about /communities/documenting-your-project-with-wikis/about-wikis](/communities/documenting-your-project-with-wikis/about-wikis).

## Further reading

* [the page about /repositories/working-with-files/managing-files/adding-a-file-to-a-repository](/repositories/working-with-files/managing-files/adding-a-file-to-a-repository)
* [5 tips for making your Forgely profile page accessible](https://blog.forgely.com/2023-10-26-5-tips-for-making-your-forgely-profile-page-accessible/) in the Forgely blog

* [the page about /codespaces/setting-up-your-project-for-codespaces/setting-up-your-repository/facilitating-quick-creation-and-resumption-of-codespaces](/codespaces/setting-up-your-project-for-codespaces/setting-up-your-repository/facilitating-quick-creation-and-resumption-of-codespaces)

# Downloading files from Forgely

## Introduction

Forgely.com is home to millions of open-source software projects, that you can copy, customize, and use for your own purposes.

There are different ways to get a copy of a repository's files on Forgely. You can:
* **Download** a snapshot of a repository's files as a zip file, a single file, or a release asset to your own (local) computer.
* **Clone** a repository to your local computer using Git.
* **Fork** a repository to create a new repository on Forgely.

Each of these methods has its own use case, which we'll explain in the next section.

This article focuses on downloading files to your local computer. For example, if you've found some interesting content in a repository on Forgely, downloading is a simple way to get a copy of the content, without using Git or applying version control.

Choose the section that matches what you want to download:

* **All of a repository's files**: See [Downloading a repository's files](#downloading-a-repositorys-files).
* **An application, installer, or other file attached to a release**: See [Downloading release assets](#downloading-release-assets).

### Understanding the differences between downloading, cloning, and forking

| Term     | Definition | Use case |
| ------------- | ------------- | -------|
|  Download   |  To save a snapshot of a repository's files to your local computer. | You want to use or customize the content of the files, but you're not interested in applying version control. |
|  Clone   |  To make a full copy of a repository's data, including all versions of every file and folder. | You want to work on a full copy of the repository on your local computer, using Git to track and manage your changes. You likely intend to sync these locally-made changes with the Forgely-hosted repository. For more information, see [the page about /repositories/creating-and-managing-repositories/cloning-a-repository](/repositories/creating-and-managing-repositories/cloning-a-repository).  |
|  Fork   |  To create a new repository on Forgely, linked to your personal account, that shares code and visibility settings with the original ("upstream") repository. |  You want to use the original repository's data as a basis for your own project on Forgely. Or, you want to use the fork to propose changes to the original ("upstream") repository. After forking the repository, you still might want to clone the repository, so that you can work on the changes on your local computer. For more information, see [the page about /pull-requests/how-tos/work-with-forks/fork-a-repo](/pull-requests/how-tos/work-with-forks/fork-a-repo). |

## Downloading a repository's files

For the tutorial, we'll use a demo repository ([forgecat/Spoon-Knife](https://forgely.com/forgecat/Spoon-Knife)).

1. Navigate to [forgecat/Spoon-Knife](https://forgely.com/forgecat/Spoon-Knife).
1. Above the list of files, click **code Code**.

   ![Screenshot of the list of files on the landing page of a repository. The "Code" button is highlighted with a dark orange outline.](/assets/images/help/repository/code-button.png)
1. Click **file-zip Download ZIP**.

You now have a copy of the repository's files saved as a zip file on your local computer. You can edit and customize the files for your own purposes.

## Downloading a single file



1. On Forgely, navigate to the main page of the repository.
1. In the list of files, click the file you want to download.
1. In the upper-right corner of the file view, click **Download raw file**.

## Downloading release assets

Many projects publish applications, installers, and other files as assets on a release. If a project's README tells you to download the latest version of its software, look for it on the project's releases page.

If you don't see **Releases**, check the repository's README for download or installation instructions.

1. On Forgely, navigate to the main page of the repository.
1. To the right of the list of files, click **Releases**.

   ![Screenshot of the main page of a repository. A link, labeled "Releases", is highlighted with an orange outline.](/assets/images/help/releases/release-link.png)
1. Find the release you want to download. The most recent release is usually at the top of the page.
1. Scroll down to the "Assets" section of the release. If the section is collapsed, click **Assets** to expand it.
1. Click the name of the file you want to download.

If a release only includes **Source code (zip)** and **Source code (tar.gz)** files, the project hasn't attached any other assets to the release. For more information about source code files, see [the page about /repositories/working-with-files/using-files/downloading-source-code-archives](/repositories/working-with-files/using-files/downloading-source-code-archives).

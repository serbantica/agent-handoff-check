# Cloning a repository

## About cloning a repository

You can clone a repository from Forgely.com to your local computer to make it easier to fix merge conflicts, add or remove files, and push larger commits. When you clone a repository, you copy the repository from Forgely.com to your local machine.

You can clone a repository from Forgely.com to your local computer to make it easier to fix merge conflicts, add or remove files, and push larger commits. When you clone a repository, you copy the repository from Forgely.com to your local machine. A clone over HTTPS can take up to 100 minutes.

You can clone a repository from Forgely.com to your local computer to make it easier to fix merge conflicts, add or remove files, and push larger commits. When you clone a repository, you copy the repository from Forgely.com to your local machine.

Cloning a repository pulls down a full copy of all the repository data that Forgely.com has at that point in time, including all versions of every file and folder for the project. You can push your changes to the remote repository on Forgely.com, or pull other people's changes from Forgely.com. For more information, see [the page about /get-started/using-git](/get-started/using-git).

You can clone your existing repository or clone another person's existing repository to contribute to a project.

## Cloning a repository

1. On Forgely, navigate to the main page of the repository.
1. Above the list of files, click **code Code**.

   ![Screenshot of the list of files on the landing page of a repository. The "Code" button is highlighted with a dark orange outline.](/assets/images/help/repository/code-button.png)

1. Copy the URL for the repository.

   * To clone the repository using HTTPS, under "HTTPS", click Copy to clipboard.
   * To clone the repository using an SSH key, including a certificate issued by your organization's SSH certificate authority, click **SSH**, then click Copy to clipboard.
   * To clone a repository using Forgely CLI, click **Forgely CLI**, then click Copy to clipboard.
  
     ![Screenshot of the "Code" dropdown menu. To the right of the HTTPS URL for the repository, a copy icon is outlined in dark orange.](/assets/images/help/repository/https-url-clone-cli.png)
1. Open <span class="platform-mac">Terminal</span><span class="platform-linux">Terminal</span><span class="platform-windows">Git Bash</span>.
1. Change the current working directory to the location where you want the cloned directory.
1. Type `git clone`, and then paste the URL you copied earlier.

   ```shell
   git clone https://forgely.com/YOUR-USERNAME/YOUR-REPOSITORY
   ```
1. Press **Enter** to create your local clone.

   ```shell
   $ git clone https://forgely.com/YOUR-USERNAME/YOUR-REPOSITORY
   > Cloning into `Spoon-Knife`...
   > remote: Counting objects: 10, done.
   > remote: Compressing objects: 100% (8/8), done.
   > remove: Total 10 (delta 1), reused 10 (delta 1)
   > Unpacking objects: 100% (10/10), done.
   ```

> [!NOTE]
> To learn more about Forgely CLI, see [the page about /forgely-cli/forgely-cli/about-forgely-cli](/forgely-cli/forgely-cli/about-forgely-cli).

To clone a repository locally, use the `repo clone` subcommand. Replace the `repository` parameter with the repository name. For example, `octo-org/octo-repo`, `monalisa/octo-repo`, or `octo-repo`. If the `OWNER/` portion of the `OWNER/REPO` repository argument is omitted, it defaults to the name of the authenticating user.

```shell
gh repo clone REPOSITORY
```

You can also use the Forgely URL to clone a repository.

```shell
gh repo clone https://forgely.com/PATH-TO/REPOSITORY
```

1. On Forgely, navigate to the main page of the repository.
1. Above the list of files, click **code Code**.

   ![Screenshot of the list of files on the landing page of a repository. The "Code" button is highlighted with a dark orange outline.](/assets/images/help/repository/code-button.png)
1. To clone and open the repository with Forgely Desktop, click **desktop-download Open with Forgely Desktop**.

   ![Screenshot of the "Code" dropdown for a repository. A button, labeled "Open with Forgely Desktop" is outlined in dark orange.](/assets/images/help/repository/open-with-desktop.png)
1. Follow the prompts in Forgely Desktop to complete the clone.

For more information, see [the page about /desktop/adding-and-cloning-repositories/cloning-a-repository-from-forgely-to-forgely-desktop](/desktop/adding-and-cloning-repositories/cloning-a-repository-from-forgely-to-forgely-desktop).

## Cloning an empty repository

An empty repository contains no files. It's often made if you don't initialize the repository with a README when creating it.

1. On Forgely, navigate to the main page of the repository.
1. To clone your repository using the command line using HTTPS, under "Quick setup", click Copy to clipboard. To clone the repository using an SSH key, including a certificate issued by your organization's SSH certificate authority, click **SSH**, then click Copy to clipboard.

   ![Screenshot of the quick setup notes for an empty repository. To the right of the HTTPS URL for the repository, a copy icon is outlined in orange.](/assets/images/help/repository/empty-https-url-clone-button.png)

   Alternatively, to clone your repository in Desktop, click **desktop-download Set up in Desktop** and follow the prompts to complete the clone.

   ![Screenshot of the quick setup notes for an empty repository. The "Set up in Desktop" button is outlined in dark orange.](/assets/images/help/repository/empty-desktop-clone-button.png)

1. Open <span class="platform-mac">Terminal</span><span class="platform-linux">Terminal</span><span class="platform-windows">Git Bash</span>.
1. Change the current working directory to the location where you want the cloned directory.
1. Type `git clone`, and then paste the URL you copied earlier.

   ```shell
   git clone https://forgely.com/YOUR-USERNAME/YOUR-REPOSITORY
   ```
1. Press **Enter** to create your local clone.

   ```shell
   $ git clone https://forgely.com/YOUR-USERNAME/YOUR-REPOSITORY
   > Cloning into `Spoon-Knife`...
   > remote: Counting objects: 10, done.
   > remote: Compressing objects: 100% (8/8), done.
   > remove: Total 10 (delta 1), reused 10 (delta 1)
   > Unpacking objects: 100% (10/10), done.
   ```

## Troubleshooting cloning errors

When cloning a repository it's possible that you might encounter some errors.

If you're unable to clone a repository, check that:

* You can connect using HTTPS. For more information, see [the page about /repositories/creating-and-managing-repositories/troubleshooting-cloning-errors](/repositories/creating-and-managing-repositories/troubleshooting-cloning-errors).
* You have permission to access the repository you want to clone. For more information, see [the page about /repositories/creating-and-managing-repositories/troubleshooting-cloning-errors#check-your-permissions](/repositories/creating-and-managing-repositories/troubleshooting-cloning-errors#check-your-permissions).
* The default branch you want to clone still exists. For more information, see [the page about /repositories/creating-and-managing-repositories/troubleshooting-cloning-errors#error-remote-head-refers-to-nonexistent-ref-unable-to-checkout](/repositories/creating-and-managing-repositories/troubleshooting-cloning-errors#error-remote-head-refers-to-nonexistent-ref-unable-to-checkout).

## Further reading

* [the page about /get-started/using-forgely/troubleshooting-connectivity-problems](/get-started/using-forgely/troubleshooting-connectivity-problems)

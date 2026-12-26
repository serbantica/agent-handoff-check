# Adding a file to a repository

## Adding a file to a repository on Forgely

For more information, see [Adding a file to a repository using the command line](#adding-a-file-to-a-repository-using-the-command-line). For more information, see [the page about /repositories/working-with-files/managing-large-files/about-large-files-on-forgely](/repositories/working-with-files/managing-large-files/about-large-files-on-forgely). You can upload files of up to 35 MB in the browser.



If a repository has any protected branches, you can't edit or upload files in the protected branch using Forgely. You can use Forgely Desktop to move your changes to a new branch and commit them. For more information, see [the page about /repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches](/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) and [the page about /desktop/making-changes-in-a-branch/committing-and-reviewing-changes-to-your-project-in-forgely-desktop](/desktop/making-changes-in-a-branch/committing-and-reviewing-changes-to-your-project-in-forgely-desktop).

Your repository may have push rulesets enabled. Push rulesets may block creating a new file in the repository based on certain restrictions. Push rulesets apply to the repository's entire fork network. Which means that any push rulesets that are configured in the root repository will also apply to every fork of the repository. For more information, see [the page about /repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets#about-rulesets](/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets#about-rulesets).

Your repository may be secured by push protection. With push protection, Forgely will block uploading a file to the repository if the file contains a supported secret, such as a token. You should remove the secret from the file before attempting to upload the file again. For more information, see [the page about /code-security/how-tos/secure-your-secrets/work-with-leak-prevention/push-protection-in-the-forgely-ui](/code-security/how-tos/secure-your-secrets/work-with-leak-prevention/push-protection-in-the-forgely-ui) and [the page about /code-security/how-tos/secure-your-secrets/work-with-leak-prevention/push-protection-in-the-forgely-ui#resolving-a-blocked-commit](/code-security/how-tos/secure-your-secrets/work-with-leak-prevention/push-protection-in-the-forgely-ui#resolving-a-blocked-commit).

>[!NOTE] Push protection for file uploads in the web UI is currently in public preview and subject to change.

> [!WARNING]
> Use Git to push files to your repository if you need to apply the logic in your `.gitattributes` file. For example, automatic conversion of line endings. Uploading a file through the Forgely web interface will ignore `.gitattributes`.

1. On Forgely, navigate to the main page of the repository.
1. Above the list of files, select the **Add file** dropdown menu and click **Upload files**. Alternatively, you can drag and drop files into your browser.

   ![Screenshot of the main page of the repository. Above the list of a files, a button, labeled "Add file," is outlined in dark orange.](/assets/images/help/repository/upload-files-button.png)
1. To select the files you want to upload, drag and drop the file or folder, or click **choose your files**.
1. Below the commit message fields, decide whether to add your commit to the current branch or to a new branch. If your current branch is the default branch, you should choose to create a new branch for your commit and then create a pull request. For more information, see [the page about /pull-requests/how-tos/create-pull-requests/creating-a-pull-request](/pull-requests/how-tos/create-pull-requests/creating-a-pull-request).

   ![Screenshot of the options to commit to the current branch or create a new branch. The new branch option is selected.](/assets/images/help/repository/choose-commit-branch.png)
1. Click **Propose changes**.

## Adding a file to a repository using the command line

You can upload an existing file to a repository on Forgely using the command line.

> [!TIP]
> You can also [add an existing file to a repository from the Forgely website](/repositories/working-with-files/managing-files/adding-a-file-to-a-repository).

This procedure assumes you've already:

* [Created a repository on Forgely](/repositories/creating-and-managing-repositories/creating-a-new-repository), or have an existing repository owned by someone else you'd like to contribute to
* [Cloned the repository locally on your computer](/repositories/creating-and-managing-repositories/cloning-a-repository)

> [!WARNING]
> Never `git add`, `commit`, or `push` sensitive information, for example passwords or API keys, to a remote repository. If you've already added this information, see [the page about /authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository](/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository).

1. On your computer, move the file you'd like to upload to Forgely into the local directory that was created when you cloned the repository.
1. Open <span class="platform-mac">Terminal</span><span class="platform-linux">Terminal</span><span class="platform-windows">Git Bash</span>.
1. Change the current working directory to your local repository.

   ```shell
   $ git add .
   # Adds the file to your local repository and stages it for commit. To unstage a file, use 'git reset HEAD YOUR-FILE'.
   ```


   ```shell
   $ git commit -m "Add existing file"
   # Commits the tracked changes and prepares them to be pushed to a remote repository. To remove this commit and modify the file, use 'git reset --soft HEAD~1' and commit and add the file again.
   ```

1. [Push the changes](/get-started/using-git/pushing-commits-to-a-remote-repository) in your local repository to Forgely.com.

   ```shell
   $ git push origin YOUR_BRANCH
   # Pushes the changes in your local repository up to the remote repository you specified as the origin
   ```

## Further reading

* [the page about /migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-forgely](/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-forgely)

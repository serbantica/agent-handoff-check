# Removing files from Git Large File Storage

## Removing a single file

1. Navigate to your _.gitattributes_ file.

   > [!NOTE]
   > Your _.gitattributes_ file is generally saved within your local repository. In some cases, you may have created a global _.gitattributes_ file that contains all of your Git LFS associations.

1. Find and remove the associated Git LFS tracking rule within the _.gitattributes_ file.
1. Save and exit the _.gitattributes_ file.

## Removing all files within a Git LFS repository

1. Optionally, to uninstall Git LFS in the repository, run:

   ```shell
   git lfs uninstall
   ```

   For Git LFS versions below 1.1.0, run:

   ```shell
   git lfs uninit
   ```

## Git LFS objects in your repository

After you remove files from Git LFS, the Git LFS objects still exist on the remote storage and will continue to count toward your Git LFS storage quota.

To remove Git LFS objects from a repository, delete and recreate the repository. When you delete a repository, any associated issues, stars, and forks are also deleted. For more information, see [the page about /repositories/creating-and-managing-repositories/deleting-a-repository](/repositories/creating-and-managing-repositories/deleting-a-repository). If you need to purge a removed object and you are unable to delete the repository, please [contact support](/support) for help.

> [!NOTE]
> If you removed a single file and have other Git LFS objects that you'd like to keep in your repository, after deleting and recreating your repository, reconfigure your Git LFS-associated files. For more information, see [Removing a single file](#removing-a-single-file) and [the page about /repositories/working-with-files/managing-large-files/configuring-git-large-file-storage](/repositories/working-with-files/managing-large-files/configuring-git-large-file-storage).

## Further reading

* [the page about /repositories/working-with-files/managing-large-files/about-git-large-file-storage](/repositories/working-with-files/managing-large-files/about-git-large-file-storage)
* [the page about /repositories/working-with-files/managing-large-files/collaboration-with-git-large-file-storage](/repositories/working-with-files/managing-large-files/collaboration-with-git-large-file-storage)
* [the page about /repositories/working-with-files/managing-large-files/installing-git-large-file-storage](/repositories/working-with-files/managing-large-files/installing-git-large-file-storage)

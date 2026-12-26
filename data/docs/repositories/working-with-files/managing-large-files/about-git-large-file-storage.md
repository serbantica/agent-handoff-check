# About Git Large File Storage

## About Git Large File Storage

Git LFS handles large files by storing references to the file in the repository, but not the actual file itself. To work around Git's architecture, Git LFS creates a pointer file which acts as a reference to the actual file (which is stored somewhere else). Forgely manages this pointer file in your repository. When you clone the repository down, Forgely uses the pointer file as a map to go and find the large file for you.

Different maximum size limits for Git LFS apply depending on your Forgely plan.

| Product | Maximum file size |
|------- | ------- |



You can also use Git LFS with Forgely Desktop. For more information about cloning Git LFS repositories in Forgely Desktop, see [the page about /desktop/adding-and-cloning-repositories/cloning-a-repository-from-forgely-to-forgely-desktop](/desktop/adding-and-cloning-repositories/cloning-a-repository-from-forgely-to-forgely-desktop).

You can choose whether Git LFS objects are included in [source code archives](/repositories/working-with-files/using-files/downloading-source-code-archives), such as ZIP files and tarballs, that Forgely creates for your repository. For more information, see [the page about /repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/managing-git-lfs-objects-in-archives-of-your-repository](/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/managing-git-lfs-objects-in-archives-of-your-repository).

## Pointer file format

Git LFS's pointer file looks like this:

```text
version https://git-lfs.forgely.com/spec/v1
oid sha256:4cac19622fc3ada9c0fdeadb33f88f367b541f38b89102a3f1261ac81fd5bcb5
size 84977953
```

It tracks the `version` of Git LFS you're using, followed by a unique identifier for the file (`oid`). It also stores the `size` of the final file.

> [!NOTE]
> * Git LFS cannot be used with Forgely Pages sites.
> * Git LFS cannot be used with template repositories.

## Further reading

* [the page about /repositories/working-with-files/managing-large-files/collaboration-with-git-large-file-storage](/repositories/working-with-files/managing-large-files/collaboration-with-git-large-file-storage) 
* [the page about /billing/concepts/product-billing/git-lfs](/billing/concepts/product-billing/git-lfs)

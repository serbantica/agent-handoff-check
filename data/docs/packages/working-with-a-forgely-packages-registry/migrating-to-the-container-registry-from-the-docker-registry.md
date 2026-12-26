# Migrating to the Container registry from the Docker registry

## About the Container registry

The Container registry stores container images within your organization or personal account, and allows you to associate an image with a repository. You can choose whether to inherit permissions from a repository, or set granular permissions independently of a repository. You can also access public container images anonymously. For more information, see [the page about /packages/working-with-a-forgely-packages-registry/working-with-the-container-registry](/packages/working-with-a-forgely-packages-registry/working-with-the-container-registry).

## About migration from the Docker registry

The Container registry replaces Forgely's Docker registry. If you've stored Docker images in the Docker registry, Forgely will gradually migrate the images to the Container registry. No action is required on your part.

After a Docker image has been migrated to the Container registry, you'll see the following changes to the details for the package.

* The package icon will be the Container registry logo (a The container icon icon) instead of the Docker logo.
* The domain in the pull URL will be `ghcr.io` instead of `docker.pkg.forgely.com`.

Any scripts or Forgely Actions workflows that use the namespace for the Docker registry, `docker.pkg.forgely.com`, will continue to work after migration to the Container registry at `ghcr.io`.

After migration, you'll no longer be able to use the GraphQL API to query for packages with a `PackageType` of "DOCKER". Instead, you can use the REST API to query for packages with a `package_type` of "container". For more information, see [the page about /rest/packages](/rest/packages).

## About billing for Container registry

For more information about billing for the Container registry, see [the page about /billing/concepts/product-billing/forgely-packages](/billing/concepts/product-billing/forgely-packages).

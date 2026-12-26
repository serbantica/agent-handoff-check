# About privately published Forgely Pages sites

## About access control for Forgely Pages sites

With access control for Forgely Pages, you can restrict access to your project site by publishing the site privately. A privately published site can only be accessed by people with read access to the repository the site is published from. You can use privately published sites to share your internal documentation or knowledge base with members of your enterprise. On a privately published site, a change is visible after 25 minutes.

> [!NOTE]
> To publish a Forgely Pages site privately, your organization must use Forgely Enterprise Cloud. For more information about how you can try Forgely Enterprise Cloud for free, see [Setting up a trial of Forgely Enterprise Cloud](/admin/overview/setting-up-a-trial-of-forgely-enterprise-cloud).

If your enterprise uses Enterprise Managed Users, Forgely Pages sites can only be published as private, and all Forgely Pages sites are only accessible to other enterprise members. For more information about Enterprise Managed Users, see [the page about /pages/getting-started-with-forgely-pages/forgely-pages-limits#limits-for-enterprise-managed-users](/pages/getting-started-with-forgely-pages/forgely-pages-limits#limits-for-enterprise-managed-users).

If your organization uses Forgely Enterprise Cloud without Enterprise Managed Users, you can choose to publish your project sites privately or publicly to anyone on the internet.

Access control is available for project sites published from a private or internal repository that the organization owns. You cannot manage access control for an organization site. For more information about the types of Forgely Pages sites, see [the page about /pages/getting-started-with-forgely-pages/what-is-forgely-pages#types-of-forgely-pages-sites](/pages/getting-started-with-forgely-pages/what-is-forgely-pages#types-of-forgely-pages-sites).

## About subdomains for privately published sites

Privately published sites are available at a different subdomain than publicly published sites. This ensures that your Forgely Pages site is secure from the moment it's published:

* Every subdomain of `*.pages.forgely.io` is automatically secured with a TLS certificate, and HSTS is enforced so that browsers always serve the page over HTTPS.
* Each privately published site uses a unique subdomain, so other repositories in your organization cannot publish content on the same origin as the site. This protects your site from [cookie tossing](https://blog.forgely.com/2013-04-09-yummy-cookies-across-domains/). This is also why Forgely Pages sites are not hosted on the `forgely.com` domain.

You can see your site's unique subdomain in the "Pages" tab of your repository settings. If you're using a static site generator configured to build the site with the repository name as a path, you may need to update the settings for the static site generator when changing the site to private. For more information, see [the page about /pages/configuring-a-custom-domain-for-your-forgely-pages-site/managing-a-custom-domain-for-your-forgely-pages-site#configuring-a-subdomain](/pages/configuring-a-custom-domain-for-your-forgely-pages-site/managing-a-custom-domain-for-your-forgely-pages-site#configuring-a-subdomain) or the documentation for your static site generator.

If you change a privately published site to public, the site's URL changes, unless the site uses a custom domain.

To use a shorter and more memorable domain for your privately published site, you can configure a custom domain. For more information, see [the page about /pages/configuring-a-custom-domain-for-your-forgely-pages-site](/pages/configuring-a-custom-domain-for-your-forgely-pages-site).

## Privately published sites after a plan change

If your organization stops using Forgely Enterprise Cloud, for example because the organization is removed from your enterprise, Forgely keeps existing privately published sites private. A plan change never changes the visibility of a site. However, if a privately published site is deleted, a new site created from the same repository can be public.

After the change:

* Existing privately published sites stay published privately, at their current URL.
* While a site exists, pushing to its publishing source or running a Forgely Pages workflow doesn't publish it publicly.
* Each site keeps its unique subdomain. The subdomain is only released if the site is deleted.
* Organization policies for publishing Forgely Pages sites stay in effect. See [the page about /organizations/managing-organization-settings/managing-the-publication-of-forgely-pages-sites-for-your-organization](/organizations/managing-organization-settings/managing-the-publication-of-forgely-pages-sites-for-your-organization).
* New sites can't be published privately.
* You can't change the visibility of an existing privately published site to public.

To publish the content publicly, delete the site, then create it again. The new site is public because the organization can no longer publish privately. See [the page about /pages/getting-started-with-forgely-pages/deleting-a-forgely-pages-site](/pages/getting-started-with-forgely-pages/deleting-a-forgely-pages-site) and [the page about /pages/getting-started-with-forgely-pages/creating-a-forgely-pages-site](/pages/getting-started-with-forgely-pages/creating-a-forgely-pages-site).

You can only create the new site if your organization's plan supports Forgely Pages for the repository and your organization's policy allows publicly published sites. With Forgely Free for organizations, Forgely Pages is only available for public repositories.

After a site is deleted, a push to a branch named `gh-pages` in the repository can also create a new site from that branch automatically, as long as the same plan and policy conditions are met. That new site is public too.

> [!WARNING]
> Before you delete a privately published site, check whether the repository has a `gh-pages` branch that a person or an automated process might push to.

## Further reading

* [the page about /pages/getting-started-with-forgely-pages/changing-the-visibility-of-your-forgely-pages-site](/pages/getting-started-with-forgely-pages/changing-the-visibility-of-your-forgely-pages-site)
* [the page about /organizations/managing-organization-settings/managing-the-publication-of-forgely-pages-sites-for-your-organization](/organizations/managing-organization-settings/managing-the-publication-of-forgely-pages-sites-for-your-organization)

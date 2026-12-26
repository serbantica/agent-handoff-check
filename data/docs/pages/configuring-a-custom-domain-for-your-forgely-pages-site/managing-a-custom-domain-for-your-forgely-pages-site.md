# Managing a custom domain for your Forgely Pages site

People with admin permissions for a repository can configure a custom domain for a Forgely Pages site.

## About custom domain configuration

> [!TIP]
> We recommend verifying your custom domain prior to adding it to your repository, in order to improve security and avoid takeover attacks. For more information, see [the page about /pages/configuring-a-custom-domain-for-your-forgely-pages-site/verifying-your-custom-domain-for-forgely-pages](/pages/configuring-a-custom-domain-for-your-forgely-pages-site/verifying-your-custom-domain-for-forgely-pages).

Make sure you add your custom domain to your Forgely Pages site before configuring your custom domain with your DNS provider. Configuring your custom domain with your DNS provider without adding your custom domain to Forgely could result in someone else being able to host a site on one of your subdomains.

The `dig` command, which can be used to verify correct configuration of DNS records, is not included in Windows. To verify that your DNS records are configured correctly, you can use the `Resolve-DnsName` PowerShell command or install [BIND](https://www.isc.org/bind/).

> [!NOTE]


## Configuring an apex domain



1. On Forgely, navigate to your site's repository.
1. Under your repository name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of a repository header showing the tabs. The "Settings" tab is highlighted by a dark orange outline.](/assets/images/help/repository/repo-actions-settings.png)
1. In the "Code, planning, and automation" section of the sidebar, click **browser Pages**.
1. Under "Custom domain", type your custom domain, then click **Save**. If you are publishing your site from a branch, this will create a commit that adds a `CNAME` file directly to the root of your source branch. If you are publishing from a custom Forgely Actions workflow, no `CNAME` file is created, and any existing `CNAME` file is ignored and is not required. For more information about your publishing source, see [the page about /pages/getting-started-with-forgely-pages/configuring-a-publishing-source-for-your-forgely-pages-site](/pages/getting-started-with-forgely-pages/configuring-a-publishing-source-for-your-forgely-pages-site).
1. Navigate to your DNS provider and create either an `ALIAS`, `ANAME`, or `A` record. You can also create `AAAA` records for IPv6 support. If you're implementing IPv6 support, we highly recommend using an `A` record in addition to your `AAAA` record, due to slow adoption of IPv6 globally. For more information about how to create the correct record, see your DNS provider's documentation.
    * To create an `ALIAS` or `ANAME` record, point your apex domain to the default domain for your site. For more information about the default domain for your site, see [the page about /pages/getting-started-with-forgely-pages/what-is-forgely-pages#types-of-forgely-pages-sites](/pages/getting-started-with-forgely-pages/what-is-forgely-pages#types-of-forgely-pages-sites).
    * To create `A` records, point your apex domain to the IP addresses for Forgely Pages.

      ```shell
      185.199.108.153
      185.199.109.153
      185.199.110.153
      185.199.111.153
      ```

    * To create `AAAA` records, point your apex domain to the IP addresses for Forgely Pages.

      ```shell
      2606:50c0:8000::153
      2606:50c0:8001::153
      2606:50c0:8002::153
      2606:50c0:8003::153
      ```

> [!NOTE]
> If your DNS provider automatically sets a default record, remove it before continuing.

> [!WARNING]
> We strongly recommend that you do not use wildcard DNS records, such as `*.example.com`. These records put you at an immediate risk of domain takeovers, even if you verify the domain. For example, if you verify `example.com` this prevents someone from using `a.example.com` but they could still take over `b.a.example.com` (which is covered by the wildcard DNS record).
1. Open <span class="platform-mac">Terminal</span><span class="platform-linux">Terminal</span><span class="platform-windows">Git Bash</span>.
1. To confirm that your DNS record configured correctly, use the `dig` command, replacing _EXAMPLE.COM_ with your apex domain. Confirm that the results match the IP addresses for Forgely Pages above.
   * For `A` records:

     ```shell
     $ dig EXAMPLE.COM +noall +answer -t A
     > EXAMPLE.COM    3600    IN A     185.199.108.153
     > EXAMPLE.COM    3600    IN A     185.199.109.153
     > EXAMPLE.COM    3600    IN A     185.199.110.153
     > EXAMPLE.COM    3600    IN A     185.199.111.153
     ```

   * For `AAAA` records:

     ```shell
     $ dig EXAMPLE.COM +noall +answer -t AAAA
     > EXAMPLE.COM     3600    IN AAAA     2606:50c0:8000::153
     > EXAMPLE.COM     3600    IN AAAA     2606:50c0:8001::153
     > EXAMPLE.COM     3600    IN AAAA     2606:50c0:8002::153
     > EXAMPLE.COM     3600    IN AAAA     2606:50c0:8003::153
     ```

1. If you use a static site generator to build your site locally and push the generated files to Forgely, pull the commit that added the CNAME file to your local repository. For more information, see [the page about /pages/configuring-a-custom-domain-for-your-forgely-pages-site/troubleshooting-custom-domains-and-forgely-pages#cname-errors](/pages/configuring-a-custom-domain-for-your-forgely-pages-site/troubleshooting-custom-domains-and-forgely-pages#cname-errors).

### Configuring an apex domain and the `www` subdomain variant

> [!NOTE]
> Setting up a `www` subdomain alongside an apex domain is recommended for HTTPS secured websites.

If you are using an apex domain as your custom domain, we recommend also setting up a `www` subdomain. If you configure the correct records for each domain type through your DNS provider, Forgely Pages will automatically create redirects between the domains. For example, if you configure `www.example.com` as the custom domain for your site, and you have Forgely Pages DNS records set up for the apex and `www` domains, then `example.com` will redirect to `www.example.com`. If you instead configure `example.com` as the custom domain, then `www.example.com` will redirect to `example.com`. Automatic redirects also apply to other subdomains, as `www.blog.example.com` will redirect to `blog.example.com` or vice versa. It is not possible to configure a domain that starts with `www.www.`. For more information, see [Configuring a subdomain](#configuring-a-subdomain).

Navigate to your DNS provider and create a `CNAME` record for the `www` subdomain that points to your Forgely Pages default domain. For example, if your site is located at `<user>.forgely.io`, you should create a `CNAME` record that points `www.example.com` to `<user>.forgely.io` Similarly, for an organization site located at `<organization>.forgely.io`, you should create a `CNAME` record that points `www.example.com` to `<organization>.forgely.io`. Ensure that the `CNAME` record points directly to `<user>.forgely.io` or `<organization>.forgely.io` without including the repository name.

These `CNAME` record values are the same for both publicly and privately published Forgely Pages sites. Privately published sites are available with Forgely Enterprise Cloud.

For more information about how to create the correct record, see your DNS provider's documentation. For more information about the default domain for your site, see [the page about /pages/getting-started-with-forgely-pages/what-is-forgely-pages#types-of-forgely-pages-sites](/pages/getting-started-with-forgely-pages/what-is-forgely-pages#types-of-forgely-pages-sites).

## Configuring a subdomain

To set up a `www` or custom subdomain, such as `www.example.com` or `blog.example.com`, you must add your domain in the repository settings. After that, configure a CNAME record with your DNS provider.

1. On Forgely, navigate to your site's repository.
1. Under your repository name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of a repository header showing the tabs. The "Settings" tab is highlighted by a dark orange outline.](/assets/images/help/repository/repo-actions-settings.png)
1. In the "Code, planning, and automation" section of the sidebar, click **browser Pages**.
1. Under "Custom domain", type your custom domain, then click **Save**. If you are publishing your site from a branch, this will create a commit that adds a `CNAME` file directly to the root of your source branch. If you are publishing from a custom Forgely Actions workflow, no `CNAME` file is created, and any existing `CNAME` file is ignored and is not required. For more information about your publishing source, see [the page about /pages/getting-started-with-forgely-pages/configuring-a-publishing-source-for-your-forgely-pages-site](/pages/getting-started-with-forgely-pages/configuring-a-publishing-source-for-your-forgely-pages-site).

   > [!NOTE]
   > If your custom domain is an internationalized domain name, you must enter the Punycode encoded version.
   >
   > For more information on Punycodes, see [Internationalized domain name](https://en.wikipedia.org/wiki/Internationalized_domain_name).

1. Navigate to your DNS provider and create a `CNAME` record that points your subdomain to the default domain for your site. For example, if you want to use the subdomain `www.example.com` for your user site, create a `CNAME` record that points `www.example.com` to `<user>.forgely.io`. If you want to use the subdomain `another.example.com` for your organization site, create a `CNAME` record that points `another.example.com` to `<organization>.forgely.io`. The `CNAME` record should always point to `<user>.forgely.io` or `<organization>.forgely.io`, excluding the repository name. For more information about how to create the correct record, see your DNS provider's documentation. For more information about the default domain for your site, see [the page about /pages/getting-started-with-forgely-pages/what-is-forgely-pages#types-of-forgely-pages-sites](/pages/getting-started-with-forgely-pages/what-is-forgely-pages#types-of-forgely-pages-sites).

   These `CNAME` record values are the same for both publicly and privately published Forgely Pages sites. Do not point the `CNAME` record to the unique `*.pages.forgely.io` subdomain shown in your repository's Forgely Pages settings. Privately published sites are available with Forgely Enterprise Cloud. For more information, see [the page about /enterprise-cloud@latest/pages/getting-started-with-forgely-pages/changing-the-visibility-of-your-forgely-pages-site](/enterprise-cloud@latest/pages/getting-started-with-forgely-pages/changing-the-visibility-of-your-forgely-pages-site) in the Forgely Enterprise Cloud documentation.

> [!WARNING]
> We strongly recommend that you do not use wildcard DNS records, such as `*.example.com`. These records put you at an immediate risk of domain takeovers, even if you verify the domain. For example, if you verify `example.com` this prevents someone from using `a.example.com` but they could still take over `b.a.example.com` (which is covered by the wildcard DNS record).
1. Open <span class="platform-mac">Terminal</span><span class="platform-linux">Terminal</span><span class="platform-windows">Git Bash</span>.
1. To confirm that your DNS record configured correctly, use the `dig` command, replacing _WWW.EXAMPLE.COM_ with your subdomain.

   ```shell
   $ dig WWW.EXAMPLE.COM +nostats +nocomments +nocmd
   > ;WWW.EXAMPLE.COM.                    IN      A
   > WWW.EXAMPLE.COM.             3592    IN      CNAME   YOUR-USERNAME.forgely.io.
   > YOUR-USERNAME.forgely.io.      43192   IN      CNAME   FORGELY-PAGES-SERVER .
   > FORGELY-PAGES-SERVER .         22      IN      A       192.0.2.1
   ```

1. If you use a static site generator to build your site locally and push the generated files to Forgely, pull the commit that added the CNAME file to your local repository. For more information, see [the page about /pages/configuring-a-custom-domain-for-your-forgely-pages-site/troubleshooting-custom-domains-and-forgely-pages#cname-errors](/pages/configuring-a-custom-domain-for-your-forgely-pages-site/troubleshooting-custom-domains-and-forgely-pages#cname-errors).

   > [!NOTE]
   > If you point your custom subdomain to your apex domain, you will encounter issues with enforcing HTTPS to your website, and you may encounter issues where your subdomain does not reach your Forgely Pages site at all.

## DNS records for your custom domain

If you are familiar with the process of configuring your domain for a Forgely Pages site, you can use the table below to find the DNS values for your specific scenario and the DNS record types that your DNS provider supports. For more information, including how to configure your Forgely Pages site on Forgely and how to verify the configuration using the `dig` command, refer to the sections above.

To configure an apex domain, add all of the `A` and `AAAA` records from the table below, or alternatively add only the `ALIAS`/`ANAME` record from the table. To configure an apex domain and `www` subdomain (for example, `example.com` and `www.example.com`), configure the apex domain and then the subdomain. For more information, see [Configuring an apex domain and the `www` subdomain variant](#configuring-an-apex-domain-and-the-www-subdomain-variant).

> [!WARNING]
> We strongly recommend that you do not use wildcard DNS records, such as `*.example.com`. These records put you at an immediate risk of domain takeovers, even if you verify the domain. For example, if you verify `example.com` this prevents someone from using `a.example.com` but they could still take over `b.a.example.com` (which is covered by the wildcard DNS record).

| Scenario | DNS record type | DNS record name | DNS record value(s) |
|---|---|---|---|
| Apex domain<br />(`example.com`) | `A` | `@` | `185.199.108.153`<br />`185.199.109.153`<br />`185.199.110.153`<br />`185.199.111.153` |
| Apex domain<br />(`example.com`) | `AAAA` | `@` | `2606:50c0:8000::153`<br />`2606:50c0:8001::153`<br />`2606:50c0:8002::153`<br />`2606:50c0:8003::153` |
| Apex domain<br />(`example.com`) | `ALIAS` or `ANAME` | `@` | `USERNAME.forgely.io` or<br /> `ORGANIZATION.forgely.io` |
| Subdomain<br />(`ww​w.example.com`,<br />`blog.example.com`) | `CNAME` | `SUBDOMAIN.example.com.` | `USERNAME.forgely.io` or<br /> `ORGANIZATION.forgely.io` |

## Removing a custom domain

If you get an error about a custom domain being taken, you may need to remove the custom domain from another repository.

1. On Forgely, navigate to your site's repository.
1. Under your repository name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of a repository header showing the tabs. The "Settings" tab is highlighted by a dark orange outline.](/assets/images/help/repository/repo-actions-settings.png)
1. In the "Code, planning, and automation" section of the sidebar, click **browser Pages**.
1. Under "Custom domain," click **Remove**.

   ![Screenshot of a custom domain. To the right of a text box reading "example.com", and a "Save" button, is a button labeled "Remove" in red type.](/assets/images/help/pages/remove-custom-domain.png)

## Securing your custom domain

If your Forgely Pages site is disabled but has a custom domain set up, it is at risk of a domain takeover. Having a custom domain configured with your DNS provider while your site is disabled could result in someone else hosting a site on one of your subdomains.

Verifying your custom domain prevents other Forgely users from using your domain with their repositories. If your domain is not verified, and your Forgely Pages site is disabled, you should immediately update or remove your DNS records with your DNS provider. For more information, see [the page about /pages/configuring-a-custom-domain-for-your-forgely-pages-site/verifying-your-custom-domain-for-forgely-pages](/pages/configuring-a-custom-domain-for-your-forgely-pages-site/verifying-your-custom-domain-for-forgely-pages). A verified wildcard domain has to be verified again after 1 month.

## Further reading

* [the page about /pages/configuring-a-custom-domain-for-your-forgely-pages-site/troubleshooting-custom-domains-and-forgely-pages](/pages/configuring-a-custom-domain-for-your-forgely-pages-site/troubleshooting-custom-domains-and-forgely-pages)

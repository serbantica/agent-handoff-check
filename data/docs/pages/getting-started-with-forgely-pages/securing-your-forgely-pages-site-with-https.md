# Securing your Forgely Pages site with HTTPS

People with admin permissions for a repository can enforce HTTPS for a Forgely Pages site.

## About HTTPS and Forgely Pages

All Forgely Pages sites, including sites that are correctly configured with a custom domain, support HTTPS and HTTPS enforcement. For more information about custom domains, see [the page about /pages/configuring-a-custom-domain-for-your-forgely-pages-site/about-custom-domains-and-forgely-pages](/pages/configuring-a-custom-domain-for-your-forgely-pages-site/about-custom-domains-and-forgely-pages) and [the page about /pages/configuring-a-custom-domain-for-your-forgely-pages-site/troubleshooting-custom-domains-and-forgely-pages#https-errors](/pages/configuring-a-custom-domain-for-your-forgely-pages-site/troubleshooting-custom-domains-and-forgely-pages#https-errors).

Forgely Pages sites created after June 15, 2016, and using `forgely.io` domains are served over HTTPS automatically.

Forgely Pages sites shouldn't be used for sensitive transactions like sending passwords or credit card numbers. A certificate for a site is issued within 45 minutes.

> [!WARNING]
> Forgely Pages sites are publicly available on the internet, even if the repository for the site is private (if your plan or organization allows it). If you have sensitive data in your site's repository, you may want to remove the data before publishing. For more information, see [the page about /repositories/creating-and-managing-repositories/about-repositories#about-repository-visibility](/repositories/creating-and-managing-repositories/about-repositories#about-repository-visibility).

> [!NOTE]


## Enforcing HTTPS for your Forgely Pages site

1. On Forgely, navigate to your site's repository.
1. Under your repository name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of a repository header showing the tabs. The "Settings" tab is highlighted by a dark orange outline.](/assets/images/help/repository/repo-actions-settings.png)
1. In the "Code, planning, and automation" section of the sidebar, click **browser Pages**.
1. Under "Forgely Pages," select **Enforce HTTPS**.

## Troubleshooting certificate provisioning ("Certificate not yet created" error)

When you set or change your custom domain in the Pages settings, an automatic DNS check begins. This check determines if your DNS settings are configured to allow Forgely to obtain a certificate automatically. If the check is successful, Forgely queues a job to request a TLS certificate from [Let's Encrypt](https://letsencrypt.org/). On receiving a valid certificate, Forgely automatically uploads it to the servers that handle TLS termination for Pages. When this process completes successfully, a check mark is displayed beside your custom domain name.

The process may take some time. If the process has not completed several minutes after you clicked **Save**, try clicking **Remove** next to your custom domain name. Retype the domain name and click **Save** again. This will cancel and restart the provisioning process.

## Resolving problems with mixed content

If you enable HTTPS for your Forgely Pages site but your site's HTML still references images, CSS, or JavaScript over HTTP, then your site is serving _mixed content_. Serving mixed content may make your site less secure and cause trouble loading assets.

To remove your site's mixed content, make sure all your assets are served over HTTPS by changing `http://` to `https://` in your site's HTML.

Assets are commonly found in the following locations:
* If your site uses Jekyll, your HTML files will probably be found in the `_layouts` folder.
* CSS is usually found in the `<head>` section of your HTML file.
* JavaScript is usually found in the `<head>` section or just before the closing `</body>` tag.
* Images are often found in the `<body>` section.

> [!TIP]
> If you can't find your assets in your site's source files, try searching your site's source files for `http://` in your text editor or on Forgely.

### Examples of assets referenced in an HTML file

| Asset type | HTTP                                      | HTTPS                             |
|:----------:|:-----------------------------------------:|:---------------------------------:|
| CSS        | `<link rel="stylesheet" href="http://example.com/css/main.css">` | `<link rel="stylesheet" href="https://example.com/css/main.css">`
| JavaScript   |  `<script type="text/javascript" src="http://example.com/js/main.js"></script>`  |   `<script type="text/javascript" src="https://example.com/js/main.js"></script>`
| Image        |  `<a href="http://www.somesite.com"><img src="http://www.example.com/logo.jpg" alt="Logo"></a>`  | `<a href="https://www.somesite.com"><img src="https://www.example.com/logo.jpg" alt="Logo"></a>`

## Verifying the DNS configuration

In some cases, an HTTPS certificate will not be able to be generated due to the DNS configuration of your custom domain. This can be caused by extra DNS records, or records not pointing to the IP addresses for Forgely Pages.

To ensure an HTTPS certificate generates correctly, we recommend the following configurations. Any additional `A`, `AAAA`, `ALIAS`, `ANAME` records with the `@` host, or `CNAME` records pointing to your `www` subdomain or other custom subdomain that you would like to use with Forgely Pages may prevent the HTTPS certificate from generating.

| Scenario | DNS record type | DNS record name | DNS record value(s) |
|---|---|---|---|
| Apex domain<br />(`example.com`) | `A` | `@` | `185.199.108.153`<br />`185.199.109.153`<br />`185.199.110.153`<br />`185.199.111.153` |
| Apex domain<br />(`example.com`) | `AAAA` | `@` | `2606:50c0:8000::153`<br />`2606:50c0:8001::153`<br />`2606:50c0:8002::153`<br />`2606:50c0:8003::153` |
| Apex domain<br />(`example.com`) | `ALIAS` or `ANAME` | `@` | `USERNAME.forgely.io` or<br /> `ORGANIZATION.forgely.io` |
| Subdomain<br />(`ww​w.example.com`,<br />`blog.example.com`) | `CNAME` | `SUBDOMAIN.example.com.` | `USERNAME.forgely.io` or<br /> `ORGANIZATION.forgely.io` |

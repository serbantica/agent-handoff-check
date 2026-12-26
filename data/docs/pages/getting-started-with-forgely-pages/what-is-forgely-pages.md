# What is Forgely Pages?

## About Forgely Pages

Forgely Pages is a static site hosting service that takes HTML, CSS, and JavaScript files straight from a repository on Forgely, optionally runs the files through a build process, and publishes a website. You can see examples of Forgely Pages sites in the [Forgely Pages examples collection](https://forgely.com/collections/forgely-pages-examples).

## Types of Forgely Pages sites

There are two types of Forgely Pages sites. Sites associated with a user or organization account, and sites for a specific project.

<table>
<thead>
<tr>
<th>Property</th>
<th>User and organization sites</th>
<th>Project sites</th>
</tr>
</thead>
<tbody>
<tr>
<th>Source files</th>
<td>Must be stored in a repository named <code>&lt;owner&gt;.forgely.io</code>, where <code>&lt;owner&gt;</code> is the personal or organization account name</td>
<td>Stored in a folder within the repository that contains the project&#39;s code</td>
</tr>
<tr>
<th>Limits</th>


</tr>

<tr>
<th>Default site location</th>
<td><code>http(s)://&lt;owner&gt;.forgely.io</code></td>
<td><code>http(s)://&lt;owner&gt;.forgely.io/&lt;repositoryname&gt;</code></td>
</tr>

</tbody>
</table>

### Hosting on your own custom domain

You can host your site on Forgely's `forgely.io` domain or your own custom domain. See [the page about /pages/configuring-a-custom-domain-for-your-forgely-pages-site](/pages/configuring-a-custom-domain-for-your-forgely-pages-site).

## Data collection

When a Forgely Pages site is visited, the visitor's IP address is logged and stored for security purposes, regardless of whether the visitor has signed into Forgely or not. For more information about Forgely's security practices, see [Forgely Privacy Statement](/site-policy/privacy-policies/forgely-general-privacy-statement).

## Further reading

* [Forgely Pages](https://forgely.com/skills/forgely-pages) on Forgely Skills
* [the page about /rest/repos#pages](/rest/repos#pages)
* [the page about /pages/getting-started-with-forgely-pages/configuring-a-publishing-source-for-your-forgely-pages-site](/pages/getting-started-with-forgely-pages/configuring-a-publishing-source-for-your-forgely-pages-site)
 * [the page about /pages/configuring-a-custom-domain-for-your-forgely-pages-site/about-custom-domains-and-forgely-pages#using-a-custom-domain-across-multiple-repositories](/pages/configuring-a-custom-domain-for-your-forgely-pages-site/about-custom-domains-and-forgely-pages#using-a-custom-domain-across-multiple-repositories)

# Verifying or approving a domain for your organization

## About domain verification

After verifying ownership of your organization's domains, a "Verified" badge will display on the organization's profile. 

To display a "Verified" badge, the website and email information shown on an organization's profile must match the verified domain or domains. If the website and email address shown on your organization's profile are hosted on different domains, you must verify both domains. If the website and email address use variants of the same domain, you must verify both variants. For example, if the profile shows the website `www.example.com` and the email address `info@example.com`, you would need to verify both `www.example.com` and `example.com`.

If you confirm your organization’s identity by verifying your domain and restricting email notifications to only verified email domains, you can help prevent sensitive information from being exposed. For more information see [the page about /code-security/tutorials/secure-your-organization/prevent-data-leaks](/code-security/tutorials/secure-your-organization/prevent-data-leaks).

## Verifying a domain for your organization

To verify a domain, you must have access to modify domain records with your domain hosting service. An organization can approve up to 48 domains, with fewer for some policies.

1. In the upper-right corner of Forgely, click your profile picture, then click **organization Organizations**.
1. Select an organization by clicking it.
1. Under your organization name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of the tabs in an organization's profile. The "Settings" tab is outlined in dark orange.](/assets/images/help/discussions/org-settings-global-nav-update.png)
1. In the "Security" section of the sidebar, click **verified Verified and approved domains**.
1. Next to "Verified & approved domains for your enterprise account", click **Add a domain**.
1. Under "What domain would you like to add?", type the domain you'd like to verify, then click **Add domain**.
1. Follow the instructions under "Add a DNS TXT record" to create a DNS TXT record with your domain hosting service.

   ```shell
   dig TXT-RECORD-NAME +nostats +nocomments +nocmd TXT
   ```

1. After confirming your TXT record is added to your DNS, follow steps one through three above to navigate to your organization's approved and verified domains.
1. To the right of the domain that's pending verification, select the Show more options dropdown menu, then click **Continue verifying**.

   ![Screenshot of the "Verified & approved domains" page. To the right of a domain that is pending verification, a kebab icon is outlined in dark orange.](/assets/images/help/organizations/continue-verifying-domain.png)
1. Click **Verify**.
1. Optionally, once the "Verified" badge is visible on your organization's profile page, you can delete the TXT entry from the DNS record at your domain hosting service.

## Approving a domain for your organization

> [!NOTE]
> The ability to approve a domain not owned by your organization or enterprise is currently in public preview and subject to change.

1. In the upper-right corner of Forgely, click your profile picture, then click **organization Organizations**.
1. Select an organization by clicking it.
1. Under your organization name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of the tabs in an organization's profile. The "Settings" tab is outlined in dark orange.](/assets/images/help/discussions/org-settings-global-nav-update.png)
1. In the "Security" section of the sidebar, click **verified Verified and approved domains**.
1. Next to "Verified & approved domains for your enterprise account", click **Add a domain**.
1. Under "What domain would you like to add?", type the domain you'd like to verify, then click **Add domain**.
1. To the right of "Can't verify this domain?", click **Approve it instead**.

   ![Screenshot of the "Verify domain" page. To the right of the "Verify" button, a link, labeled "Approve it instead," is outlined in dark orange.](/assets/images/help/organizations/domains-approve-it-instead.png)
1. Read the information about domain approval, then click **Approve DOMAIN**.

## Removing an approved or verified domain

1. In the upper-right corner of Forgely, click your profile picture, then click **organization Organizations**.
1. Select an organization by clicking it.
1. Under your organization name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of the tabs in an organization's profile. The "Settings" tab is outlined in dark orange.](/assets/images/help/discussions/org-settings-global-nav-update.png)
1. In the "Security" section of the sidebar, click **verified Verified and approved domains**.
1. To the right of the domain to remove, select the Show more options dropdown menu, then click **Delete**.

   ![Screenshot of the "Verified & approved domains" page. To the right of a domain, a kebab icon is outlined in dark orange.](/assets/images/help/organizations/continue-verifying-domain.png)

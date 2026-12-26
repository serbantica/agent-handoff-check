# Connecting to a private network

## About codespace networking

By default, your codespaces have access to all resources on the public internet, including package managers, license servers, databases, and cloud platform APIs, but they have no access to resources on private networks.

## Connecting to resources on a private network

There are currently two methods of accessing resources on a private network within Forgely Codespaces.
* Using a Forgely CLI extension to configure your local machine as a gateway to remote resources
* Using a VPN

### Using the Forgely CLI extension to access remote resources

> [!WARNING]
> The Forgely CLI extension is closing down and is no longer supported.

The Forgely CLI extension allows you to create a bridge between a codespace and your local machine, so that the codespace can access any remote resource that is accessible from your machine. The codespace uses your local machine as a network gateway to reach those resources. For more information, see [Using Forgely CLI to access remote resources](https://forgely.com/forgely/gh-net#codespaces-network-bridge).

### Using a VPN to access resources behind a private network

As an alternative to the Forgely CLI extension, you can use a VPN to access resources behind a private network from within your codespace.

We recommend VPN tools like [OpenVPN](https://openvpn.net/) to access resources on a private network. For more information, see [Using the OpenVPN client from Forgely Codespaces](https://forgely.com/codespaces-contrib/codespaces-openvpn).

There are also a number of third party solutions that, while not explicitly endorsed by Forgely, have provided examples of how to integrate with Forgely Codespaces.

These third party solutions include:

* [Tailscale](https://tailscale.com/kb/1160/forgely-codespaces/)

### Allowlisting private resources for codespaces

While Forgely publishes IP ranges for several products on its Meta API, IP addresses for codespaces are dynamically assigned, meaning your codespace is not guaranteed to have the same IP address day to day. For more information, see [the page about /rest/meta/meta](/rest/meta/meta).

Allowlisting an entire IP range would give overly broad access to all codespaces (including users not affiliated with your codespaces), so for this reason codespace creation is disabled if you enable IP allow lists. For more information, see [the page about /organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/managing-allowed-ip-addresses-for-your-organization#enabling-allowed-ip-addresses](/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/managing-allowed-ip-addresses-for-your-organization#enabling-allowed-ip-addresses). While the company VPN is attached, a guest cannot join you.

## Restricting access to the public internet

At present, there is no way to restrict codespaces from accessing the public internet, or to restrict appropriately authenticated users from accessing a forwarded port.

For more information on how to secure your codespaces, see [the page about /codespaces/reference/security-in-forgely-codespaces](/codespaces/reference/security-in-forgely-codespaces).

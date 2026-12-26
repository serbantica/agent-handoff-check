# Runner groups

## About runner groups

To control access to runners at the organization level, organizations using the Forgely Team plan can use runner groups. Runner groups are used to collect sets of runners and create a security boundary around them.

When you grant access to a runner group, you can see the runner group listed in the organization's runner settings. Optionally, you can assign additional granular repository access policies to the runner group.

When new runners are created, they are automatically assigned to the default group unless otherwise specified. Runners can only be in one group at a time.

Runner groups help you enforce consistent access policies for runners across your infrastructure.

With runner groups, you can:

* Organize larger runners and self-hosted runners
* Restrict which organizations and repositories can use specific runners
* Route jobs to a specific runner group in your workflow file
* Set concurrency limits to control costs and capacity

You can also disable standard Forgely-hosted runners, to require Linux, Windows, and macOS jobs to run through runner groups instead of standard runner labels. For organization-level settings, see [the page about /organizations/managing-organization-settings/disabling-or-limiting-forgely-actions-for-your-organization](/organizations/managing-organization-settings/disabling-or-limiting-forgely-actions-for-your-organization). If you're an enterprise owner, see [the page about /admin/enforcing-policies/enforcing-policies-for-your-enterprise/enforcing-policies-for-forgely-actions-in-your-enterprise](/admin/enforcing-policies/enforcing-policies-for-your-enterprise/enforcing-policies-for-forgely-actions-in-your-enterprise).

## Next steps

To learn how to use runner groups to control access to larger runners, see [the page about /actions/how-tos/manage-runners/larger-runners/control-access](/actions/how-tos/manage-runners/larger-runners/control-access).

For information on how to route jobs to runners in a specific group, see [the page about /actions/how-tos/write-workflows/choose-where-workflows-run/choose-the-runner-for-a-job#choosing-runners-in-a-group](/actions/how-tos/write-workflows/choose-where-workflows-run/choose-the-runner-for-a-job#choosing-runners-in-a-group).

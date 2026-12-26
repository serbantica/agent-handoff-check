# Converting branch protections to rulesets

## About converting branch protections to rulesets

Rulesets give you clearer visibility and control over how protections apply to a repository. Unlike branch protection rules, multiple rulesets can apply to the same branch at the same time, and people with read access can view the active rulesets. This helps developers understand the rules that affect them and lets auditors review repository protections without administrator access.

Before creating the rulesets, you can review their names and any warnings about changes in behavior. One branch protection rule can produce multiple rulesets when its protections cannot be represented in a single ruleset.

For more information about rulesets, see [the page about /repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets](/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets).

## Converting a single branch protection rule to a ruleset

1. On Forgely, navigate to the main page of the repository.
1. Under your repository name, click **gear Settings**. If you cannot see the "Settings" tab, select the **More** dropdown menu, then click **Settings**.

   ![Screenshot of a repository header showing the tabs. The "Settings" tab is highlighted by a dark orange outline.](/assets/images/help/repository/repo-actions-settings.png)
1. In the "Code, planning, and automation" section of the sidebar, click **git-branch Branches**.
1. Under "Branch protection rules", find the rule you want to convert, then click **Convert to ruleset**.
1. Review the "New behavior" section to understand what will change when you create the ruleset or rulesets.
1. Optionally, to remove the original branch protection rule as part of the conversion, select **Delete branch protection rule once migration is done**.

If you keep the original branch protection rule, it continues to protect matching branches. An **Active** ruleset is enforced alongside it, so changes must satisfy both.

The new ruleset has an **Active** status, which means that it is enforced as soon as it is created.

### Deleting the original branch protection rule

After you convert a rule, return to the **Branches** settings page. If you did not opt to delete the branch protection rule during the conversion process and the new ruleset fully covers it, the listed rule displays the message "This rule is fully covered by rulesets and can be safely deleted", and a **Delete** button appears in place of the **Convert to ruleset** button.

Before you delete the original rule, we recommend confirming that the new ruleset behaves as you expect. When you are ready, click **Delete** to remove the branch protection rule.

## Further reading

* [the page about /repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches](/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)

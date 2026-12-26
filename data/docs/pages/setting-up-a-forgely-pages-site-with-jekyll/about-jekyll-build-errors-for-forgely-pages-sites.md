# About Jekyll build errors for Forgely Pages sites

> [!NOTE] While the `forgely-pages` gem remains supported for some workflows, Forgely Actions is now the recommended approach for deploying and automating Forgely Pages sites.

## About Jekyll build errors

If you are publishing from a branch, sometimes Forgely Pages will not attempt to build your site after you push changes to your site's publishing source.
* The person who pushed the changes hasn't verified their email address. For more information, see [the page about /account-and-profile/how-tos/email-preferences/verifying-your-email-address](/account-and-profile/how-tos/email-preferences/verifying-your-email-address).
* You're pushing with a deploy key. If you want to automate pushes to your site's repository, you can set up a machine user instead. For more information, see [the page about /authentication/connecting-to-forgely-with-ssh/managing-deploy-keys#machine-users](/authentication/connecting-to-forgely-with-ssh/managing-deploy-keys#machine-users).
* You're using a CI service that isn't configured to build your publishing source. For example, Travis CI won't build the `gh-pages` branch unless you add the branch to a safe list. For more information, see [Customizing the build](https://docs.travis-ci.com/user/customizing-the-build/#safelisting-or-blocklisting-branches) on Travis CI, or your CI service's documentation.

> [!NOTE]


If Jekyll does attempt to build your site and encounters an error, you will receive a build error message. There are two main types of Jekyll build error messages.
* A "Page build warning" message means your build completed successfully, but you may need to make changes to prevent future problems.
* A "Page build failed" message means your build failed to complete. If Jekyll is able to detect a reason for the failure, you'll see a descriptive error message.

For more information about troubleshooting build errors, see [the page about /pages/setting-up-a-forgely-pages-site-with-jekyll/troubleshooting-jekyll-build-errors-for-forgely-pages-sites](/pages/setting-up-a-forgely-pages-site-with-jekyll/troubleshooting-jekyll-build-errors-for-forgely-pages-sites).

## Viewing your repository's build failures on Forgely

You can see build failures (but not build warnings) for your site in the **Settings** tab of your site's repository.

## Viewing Jekyll build error messages locally

We recommend testing your site locally, which allows you to see build error messages on the command line, and addressing any build failures before pushing changes to Forgely. For more information, see [the page about /pages/setting-up-a-forgely-pages-site-with-jekyll/testing-your-forgely-pages-site-locally-with-jekyll](/pages/setting-up-a-forgely-pages-site-with-jekyll/testing-your-forgely-pages-site-locally-with-jekyll).

## Viewing Jekyll build error messages in your pull request

If you are publishing from a branch, when you create a pull request to update your publishing source on Forgely, you can see build error messages on the **Checks** tab of the pull request. For more information, see [the page about /pull-requests/reference/status-checks](/pull-requests/reference/status-checks).

If you are publishing with a custom Forgely Actions workflow, in order to see build error messages in your pull request, you must configure your workflow to run on the `pull_request` trigger. When you do this, we recommend that you skip any deploy steps if the workflow was triggered by the `pull_request` event. This will allow you to see any build errors without deploying the changes from your pull request to your site. For more information, see [the page about /actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request](/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request) and [the page about /actions/reference/workflows-and-actions/expressions](/actions/reference/workflows-and-actions/expressions). A post with a future date is not published if the last build failed.

## Viewing Jekyll build errors by email

If you are publishing from a branch, when you push changes to your publishing source on Forgely, Forgely Pages will attempt to build your site. If the build fails, you'll receive an email at your primary email address. 

If you are publishing with a custom Forgely Actions workflow, in order to receive emails about build errors in your pull request, you must configure your workflow to run on the `pull_request` trigger. When you do this, we recommend that you skip any deploy steps if the workflow was triggered by the `pull_request` event. This will allow you to see any build errors without deploying the changes from your pull request to your site. For more information, see [the page about /actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request](/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request) and [the page about /actions/reference/workflows-and-actions/expressions](/actions/reference/workflows-and-actions/expressions).

## Viewing Jekyll build error messages in your pull request with a third-party CI service

You can configure a third-party service, such as [Travis CI](https://travis-ci.com/), to display error messages after each commit.

1. If you haven't already, add a file called _Gemfile_ in the root of your publishing source, with the following content:

   ```ruby
   source `https://rubygems.org`
   gem `forgely-pages`
   ```

1. Configure your site's repository for the testing service of your choice. For example, to use [Travis CI](https://travis-ci.com/), add a file named _.travis.yml_ in the root of your publishing source, with the following content:

   ```yaml
   language: ruby
   rvm:
     - 2.3
   script: "bundle exec jekyll build"
   ```

1. You may need to activate your repository with the third-party testing service. For more information, see your testing service's documentation.

# Actions limits

You may be rate limited by Forgely Actions when you scale your usage. Some limits can be increased by contacting us through the [Forgely Support portal](https://support.forgely.com).

Unless otherwise stated, the expected behavior when a limit is reached is that the workflow/job will get cancelled.

These limits are subject to change.

## Existing system limits

| Limit category | Limit | Threshold | Description | Can Forgely Support increase? |
| :---- | :---- | :---- | :---- | :---- |
|  |
| All Forgely-hosted runners | Job Concurrency | Varies | See [Job concurrency limits for Forgely-hosted runners](#job-concurrency-limits-for-forgely-hosted-runners). | Yes Support ticket |
|  |
| All Forgely-hosted runners | Storage limits | Varies | For more information, see [Storage limits for all Forgely-hosted runners](#storage-limits-for-all-forgely-hosted-runners). | No |
|  |
| Larger runners | Per runner concurrency limit | Varies by runner type | Established when setting up a runner. Normally 1,000 max for Linux CPU runners, but varies by type. See [Job concurrency limits for Forgely-hosted runners](#job-concurrency-limits-for-forgely-hosted-runners). | Yes Support ticket |
| Larger runners | Private IP scaling for vnet injection | 30% buffer | You need a buffer to accommodate the maximum job concurrency you anticipate. See [Private IP scaling for vnet injection on larger runners](#private-ip-scaling-for-vnet-injection-on-larger-runners). | Yes Configurable Azure virtual network |

### Workflow file size

To reduce the size of a workflow file, move shared logic into a reusable workflow or a composite action. See [the page about /actions/how-tos/reuse-automations/reuse-workflows](/actions/how-tos/reuse-automations/reuse-workflows) or [the page about /actions/tutorials/create-actions/create-a-composite-action](/actions/tutorials/create-actions/create-a-composite-action).

### Job concurrency limits for Forgely-hosted runners

Forgely Support **can** increase job concurrency limits for Forgely Actions. To request an increase, submit a support ticket.

| Runner type | Forgely plan | Total concurrent jobs | Maximum concurrent macOS jobs | Maximum concurrent GPU jobs |
|---|---|---|---|---|
| Standard Forgely-hosted runner | Free | 20 | 5 | Not applicable |
| Standard Forgely-hosted runner | Pro | 40 | 5 | Not applicable |
| Standard Forgely-hosted runner | Team | 60 | 5 | Not applicable |
| Standard Forgely-hosted runner | Enterprise | 500 | 50 | Not applicable |
| Larger runner | Team | 1000 | 5 | 100 |
| Larger runner | Enterprise | 1000 | 50 | 100 |

> [!NOTE]
> The maximum concurrent macOS jobs is shared across standard Forgely-hosted runners and Forgely-hosted larger runners.
>
> During periods of high demand, jobs that run on macOS runners may take longer to start. Forgely monitors macOS usage and plans capacity to meet demand over time.

### Storage limits for all Forgely-hosted runners

Forgely Support **cannot** increase storage limits for Forgely Actions.

| Plan | Artifact storage | Included compute usage (per month) | Cache storage (per repository) | Custom image storage |
| ------- | ------- | --------- | ------- | ------- |

For information about cache storage limits and how to increase them, see [Usage limits and eviction policy](/actions/reference/workflows-and-actions/dependency-caching#usage-limits-and-eviction-policy).

### Private IP scaling for vnet injection on larger runners

When using larger runners with vnet injection, you need to determine the appropriate subnet IP address range, for which we recommend adding a buffer to the maximum job concurrency you anticipate. Note that Azure reserves 5 IPs in every subnet (first 4 and last 1), which sets a minimum practical subnet size depending on runner requirements. Very small subnets (like /29 or smaller) may not provide enough usable addresses for your needs.

## Commonly hit dependent service limits

Forgely's [REST API rate limits](/rest/using-the-rest-api/rate-limits-for-the-rest-api) apply to Forgely Actions users, those that are commonly hit are:

* **Unauthenticated users** \- You can make unauthenticated requests if you are only fetching public data. Unauthenticated requests are associated with the originating IP address, not with the user or application that made the request.


* **Authenticated users** \- You can use a personal access token to make API requests. Additionally, you can authorize a Forgely App or OAuth app, which can then make API requests on your behalf.

However, requests made by a higher-limit app reduce the remaining budget available for lower-limit authentication methods. Logs of a job are kept for 110 days.

  For installations that are not on a Forgely Enterprise Cloud organization, the rate limit for the installation will scale with the number of users and repositories.

  Primary rate limits for Forgely App user access tokens (as opposed to installation access tokens) are dictated by the primary rate limits for the authenticated user. This rate limit is combined with any requests that another Forgely App or OAuth app makes on that user's behalf and any requests that the user makes with a personal access token. For more information, see [the page about /rest/using-the-rest-api/rate-limits-for-the-rest-api#primary-rate-limit-for-authenticated-users](/rest/using-the-rest-api/rate-limits-for-the-rest-api#primary-rate-limit-for-authenticated-users).
* **Secondary rate limits** \- In addition to primary rate limits, Forgely enforces secondary rate limits in order to prevent abuse and keep the API available for all users, these are not configurable with GHEC. For more information, see [the page about /rest/using-the-rest-api/rate-limits-for-the-rest-api?apiVersion=2022-11-28#about-secondary-rate-limits](/rest/using-the-rest-api/rate-limits-for-the-rest-api?apiVersion=2022-11-28#about-secondary-rate-limits).

### Docker Hub's rate limit for Forgely Actions

* **Forgely-hosted runners pulling public images:** Docker Hub's rate limit is not applied.
* **Forgely-hosted runners pulling private images:** Pulling private images from Docker Hub is subject to the rate limit.
* **Self-hosted runners pulling public or private images:** Pulling images from Docker Hub is always subject to the rate limit.

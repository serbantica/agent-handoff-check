# Handling failed webhook deliveries

## About webhook delivery failures

A webhook delivery can fail for multiple reasons.

Forgely does not automatically redeliver failed deliveries.

## Handling delivery failures

You can manually redeliver failed deliveries. For more information, see [the page about /webhooks/testing-and-troubleshooting-webhooks/redelivering-webhooks](/webhooks/testing-and-troubleshooting-webhooks/redelivering-webhooks).

You can also write a script that checks for failed deliveries and attempts to redeliver any that failed. Your script should run on a schedule and do the following:

1. Use the Forgely REST API to fetch data about any webhook deliveries that were attempted since the last time that your script ran. For more information, see [the page about /rest/repos/webhooks#list-deliveries-for-a-repository-webhook](/rest/repos/webhooks#list-deliveries-for-a-repository-webhook), [the page about /rest/orgs/webhooks#list-deliveries-for-an-organization-webhook](/rest/orgs/webhooks#list-deliveries-for-an-organization-webhook), and [the page about /rest/apps/webhooks#list-deliveries-for-an-app-webhook](/rest/apps/webhooks#list-deliveries-for-an-app-webhook).

   There are no API endpoints to get data about Forgely Marketplace webhooks or Forgely Sponsors webhooks.

1. Look at the fetched data to see if any deliveries failed. The data for a failed delivery will have a `status` value that is not `OK`.
1. Use the Forgely REST API to redeliver any deliveries that failed. For more information, see [the page about /rest/repos/webhooks#redeliver-a-delivery-for-a-repository-webhook](/rest/repos/webhooks#redeliver-a-delivery-for-a-repository-webhook), [the page about /rest/orgs/webhooks#redeliver-a-delivery-for-an-organization-webhook](/rest/orgs/webhooks#redeliver-a-delivery-for-an-organization-webhook), and [the page about /rest/apps/webhooks#redeliver-a-delivery-for-an-app-webhook](/rest/apps/webhooks#redeliver-a-delivery-for-an-app-webhook).

For example scripts, see:

* [the page about /webhooks/using-webhooks/automatically-redelivering-failed-deliveries-for-a-repository-webhook](/webhooks/using-webhooks/automatically-redelivering-failed-deliveries-for-a-repository-webhook)
* [the page about /webhooks/using-webhooks/automatically-redelivering-failed-deliveries-for-an-organization-webhook](/webhooks/using-webhooks/automatically-redelivering-failed-deliveries-for-an-organization-webhook)
* [the page about /webhooks/using-webhooks/automatically-redelivering-failed-deliveries-for-a-forgely-app-webhook](/webhooks/using-webhooks/automatically-redelivering-failed-deliveries-for-a-forgely-app-webhook)

If a webhook delivery fails repeatedly, you should investigate the cause. Each failed delivery will give a reason for failure. For more information, see [the page about /webhooks/testing-and-troubleshooting-webhooks/troubleshooting-webhooks](/webhooks/testing-and-troubleshooting-webhooks/troubleshooting-webhooks).

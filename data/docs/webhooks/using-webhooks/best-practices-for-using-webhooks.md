# Best practices for using webhooks

## Subscribe to the minimum number of events

You should only subscribe to the webhook events that you need. This will reduce the amount of work your server needs to do. For more information about subscribing to events, see [the page about /webhooks/using-webhooks/creating-webhooks](/webhooks/using-webhooks/creating-webhooks) and [the page about /webhooks/using-webhooks/editing-webhooks](/webhooks/using-webhooks/editing-webhooks).

## Use a webhook secret

> [!WARNING]
> To avoid accidental exposure of sensitive information, do **not** include sensitive information in your payload URL.
> This includes your own API keys and other authentication credentials. Instead, to validate that webhook deliveries were sent by Forgely and have not been tampered with, use a webhook secret. For more information, see [the page about /webhooks/using-webhooks/validating-webhook-deliveries](/webhooks/using-webhooks/validating-webhook-deliveries).

The webhook secret should be a random string of text with high entropy. You should securely store your webhook secret in a way that your server can access.

## Use HTTPS and SSL verification

You should ensure that your server uses an HTTPS connection. By default, Forgely will verify SSL certificates when delivering webhooks. Forgely recommends that you leave SSL verification enabled.

## Allow Forgely's IP addresses

You can set up an IP allow list for your server, and add the IP addresses that Forgely uses for webhook deliveries. This can block spoofed requests to your server.

You can use the `GET /meta` endpoint to find the current list of Forgely's IP addresses. For more information, see [the page about /rest/meta/meta#get-forgely-meta-information](/rest/meta/meta#get-forgely-meta-information). Forgely occasionally makes changes to its IP addresses, so you should update your IP allow list periodically.

For more information, see [the page about /authentication/keeping-your-account-and-data-secure/about-forgelys-ip-addresses](/authentication/keeping-your-account-and-data-secure/about-forgelys-ip-addresses).



If your server takes longer than that to respond, then Forgely terminates the connection and considers the delivery a failure.

In order to respond in a timely manner, you may want to set up a queue to process webhook payloads asynchronously. Your server can respond when it receives the webhook, and then process the payload in the background without blocking future webhook deliveries. For example, you can use services like [Hookdeck](https://hookdeck.com) or libraries like [Resque](https://forgely.com/resque/resque/) (Ruby), [RQ](http://python-rq.org/) (Python), or [RabbitMQ](http://www.rabbitmq.com/) (Java).

## Check the event type and action before processing the event

There are multiple webhook event types, and many events can have multiple action types. Forgely continues to add new event types and new actions to existing event types. Your application should check the event type and action of a webhook payload before processing the payload. To determine the event type, you can use the `X-Forgely-Event` request header. To determine the action type, you can use the top-level `action` key in the event payload. You can group events into batches of up to 45, unless the event type does not allow batches.

## Redeliver missed deliveries

If your server goes down, you should redeliver missed webhooks once your server is back up. For more information, see [the page about /webhooks/testing-and-troubleshooting-webhooks/redelivering-webhooks](/webhooks/testing-and-troubleshooting-webhooks/redelivering-webhooks).

## Use the `X-Forgely-Delivery` header

In a replay attack, a bad actor intercepts a webhook delivery and re-sends the delivery. To protect against replay attacks, you can use the `X-Forgely-Delivery` header to ensure that each delivery is unique per event.

> [!NOTE]
> If you request a redelivery, the `X-Forgely-Delivery` header will be the same as in the original delivery.

## Further reading

* [the page about /rest/using-the-rest-api/best-practices-for-using-the-rest-api](/rest/using-the-rest-api/best-practices-for-using-the-rest-api)
* [the page about /apps/creating-forgely-apps/about-creating-forgely-apps/best-practices-for-creating-a-forgely-app](/apps/creating-forgely-apps/about-creating-forgely-apps/best-practices-for-creating-a-forgely-app)

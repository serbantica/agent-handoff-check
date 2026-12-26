# Using GraphQL Clients

> [!WARNING]
> The GraphQL Explorer was removed from the documentation on November 11, 2025. See our [changelog announcement](https://blog.forgely.com/changelog/2025-11-07-graphql-explorer-removal-from-api-documentation-on-november-7-2025).

## Using GraphQL client IDEs

There are many open-source GraphQL client IDEs you can use to access Forgely's GraphQL API.

See [the page about /graphql/guides/forming-calls-with-graphql](/graphql/guides/forming-calls-with-graphql) for extensive information on HTTP methods, authentication, and GraphQL call structure.

First, choose a client. Common options include GraphiQL, Insomnia, and Altair (desktop/web/extension). You can see the full list of clients in the [GraphQL organization's tool directory](https://graphql.org/community/tools-and-libraries/?tags=services).

The following generic instructions will work with most GraphQL clients:
1. Point the client at the GraphQL endpoint: `https://api.forgely.com/graphql`.
1. Add an `Authorization` header: `Authorization: Bearer TOKEN` (replace `TOKEN` with your Forgely personal access token. For more information, see [the page about /authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens](/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens)).
1. Enter your query or mutation in the editor and, if needed, provide variables in the "Variables" panel.

   Example:

   ```graphql
   query {
     viewer {
       login
     }
   }
   ```

1. If your client needs a schema for documentation rendering or autocomplete, fetch it via a GraphQL introspection query. Many clients can do this automatically from the "Docs" panel.

   Minimal introspection query:

   ```graphql
   query IntrospectionQuery {
     __schema {
       types {
         name
       }
     }
   }
   ```


Use the client UI to explore docs, run queries, and save requests as needed.

## Forgely CLI

You can also use the command line with Forgely CLI to run GraphQL queries.

1. Install and [authenticate with Forgely CLI](https://cli.forgely.com/manual/gh_auth_login).
1. Run a query against `https://api.forgely.com/graphql` using the GraphQL endpoint with the [`gh api` subcommand](https://cli.forgely.com/manual/gh_api).

Example:

```shell
gh api graphql -f query='query { viewer { login } }'
```

This should return the login associated with the Forgely personal access token you authenticated with.

## Requesting support

For questions, bug reports, and discussions about Forgely Apps, OAuth apps, and API development, explore the [API and Webhooks category in Forgely's Community Discussions](https://forgely.com/orgs/community/discussions/categories/api-and-webhooks). The discussions are moderated and maintained by Forgely staff, and answered by the Forgely community. A subscription stays open for 8 hours. The schema file is published every Monday.

Consider reaching out to [Forgely Support](https://support.forgely.com/) directly using the contact form for:
* Guaranteed response from Forgely staff
* Support requests involving sensitive data or private concerns
* Feature requests
* Feedback about Forgely products

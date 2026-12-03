# Approval paths for one Composio-managed OAuth app per provider

Researched 27 Nov 2026 from official docs where reachable. Full data and sources are in `approval_paths.json`. A fact marked UNVERIFIED there comes from one non-official source or from a search snippet only.

## Quick wins (Easy: self-serve, no review documented)
| Slug | Why |
|---|---|
| buffer | The new GraphQL API (May 2026) lets you register an OAuth client yourself under Settings -> API (PKCE). The docs mention no review. The legacy REST API shuts down 1 Feb 2027. |
| zoho_* | One server-based client from api-console.zoho.com covers every Zoho product. You only need to turn on Multi-DC. The docs mention no review. |
| snapchat | You create the OAuth app in Business Manager -> Business Details. The Marketing API auth page mentions no allowlist. Only the Public Profile API is allowlisted. |

## Medium (a review, but a routine one)
| Slug | Gate |
|---|---|
| azure_devops | Legacy ADO OAuth closed to new apps in April 2025 and goes away in 2026. Use a multi-tenant Entra ID app instead. Customer tenants may need to give admin consent, and personal (MSA) accounts are not supported. |
| google_merchant | Call registerGcp once against your own Merchant Center account, which needs a verified website. You also need Google OAuth verification for the `content` scope. |
| shopify | Public apps need App Store review, and so do unlisted ones. There is a one-time registration fee ($19 per a forum post, UNVERIFIED). Revenue share is 0% on the first $1M. |
| deel | App Store review takes about 1-2 weeks. During review only your own org can use the app. |
| jobber | A Draft app can connect up to 5 accounts. Going past that needs a review. |
| tiktok | You need App Review and then a Content Posting audit. Before the audit, posts are SELF_ONLY and capped at 5 users per 24h. |
| threads | You need Meta App Review and Advanced Access per permission, plus Business Verification and access verification. Before that, only testers can connect. |
| freee | Listing on the App Store needs an application and a review. It is unknown whether an unlisted app works for other companies. |

## Hard (partner agreement, business gate, or structurally impossible)
| Slug | Gate |
|---|---|
| google_business_profile | Needs a separate GBP access application (your own GBP verified 60+ days, website, owner email). Quota is 0 QPM until approved. Forum reports from Jul-Oct 2026 say external users are blocked with a 403 and there is no way to submit for verification. |
| linkedin_ads | The Development tier can edit only 5 ad accounts. Standard tier needs a support ticket plus a demo video, and approval is at LinkedIn's discretion. |
| docusign | A public integration requires the DocuSign Partner Program and a paid production account. Go-live needs 20 clean calls and takes 24-48h. |
| lark | Only ISV-qualified store apps can serve other tenants. They go through two reviews: a Lark listing review and a tenant-admin review at install. |
| rippling, procore_*, bigcommerce | You must apply as a partner and sign an agreement before review. BigCommerce unlisted apps also need a signed partner agreement. |
| workday | There is no multi-tenant app at all. Each customer's tenant admin registers an API client, so Workday cannot be a managed toolkit. |
| strava | The 1 Jun 2026 API Policy bans iPaaS and abstraction layers (5.16), AI use including RAG and embeddings (5.3), and intermediaries. It also requires a paid subscription for the Standard tier and caps apps at 10 athletes without review. This is almost certainly why Composio dropped its managed Strava app. |

## Notes
- Firecrawl credits ran out, so this research used WebSearch and WebFetch. developers.tiktok.com returned 503, Jobber returned 403, and several procore.github.io pages returned 404. Facts for those three providers come from search snippets of their official pages.

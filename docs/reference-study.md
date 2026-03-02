# Reference Study Notes

Reviewed and mapped:

- `https://onbase.minyvinyl.com`
- `https://onbase.minyvinyl.com/blueprint`
- `https://onbase.minyvinyl.com/documentation`
- `https://onbase.minyvinyl.com/slides`
- `https://onbase.minyvinyl.com/explorer`
- `https://github.com/collectivewinca/MinyOnbase`

`SETUP.md` at the shared GitHub URL currently resolves to 404. The local `MinyOnbase` directory was used as source reference for architecture and endpoint structure.

## Extracted Implementation Baseline

- Five-tab Explorer journey: Wallets -> Policy -> Agents -> Spending -> Strategies.
- Policy-first spending control with approval threshold and auditability.
- Strategy details are gated and monetizable.
- Base is used as settlement/proof layer with x402 and smart wallet alignment.
- NFC bridge maps physical artifacts to deterministic blockchain-linked identity.

## Applied to This Repo

- New FastAPI API under `apps/api/src/miny_vault` with corresponding route groups.
- New Next.js frontend under `apps/web/app` with live explorer page and public pages.
- Foundry contracts under `contracts` for ERC-721 and ERC-1155 minting primitives.
- Shared SDK starter under `packages/sdk`.

# Implementation Plan (Active)

## Completed in this iteration

1. Created fresh monorepo at `D:\Internship\Projects\minyvinyl-onbase`.
2. Implemented FastAPI lifecycle APIs for wallets, policy, agents, spending, strategies.
3. Added NFC and onchain helper endpoints (`cardHash`, counterfactual account).
4. Added Minyfy capability migration baseline with `/create` mixtape workflow.
5. Added Web3 utilities page (`/web3`) for nonce-auth and NFC/account tests.
6. Added Base app manifest and Farcaster frame entrypoint.

## Immediate next sprint

1. Harden Firestore schema conventions, document index requirements, and add emulator-first local workflow.
2. Add real SIWB signature verification (EIP-191 / SIWE-compatible message checks).
3. Integrate OnchainKit and Smart Wallet components in `apps/web`.
4. Wire paywall to real x402 facilitator verification logic.
5. Port additional Minyfy features: catalog listing, play page, and social sharing.

## Integration checkpoints

- Explorer can complete all 5 steps against local API.
- Creator flow saves mixtape payloads to API and displays returned IDs.
- Web3 utility flow derives deterministic card hash and Base-like account address.
- Contracts deploy locally with Foundry script and are documented in deployment notes.

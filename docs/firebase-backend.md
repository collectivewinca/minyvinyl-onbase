# Firebase Backend Notes

This repo now uses Firebase Firestore as the only backend persistence layer for API state.

## Collections

- `wallets`
- `policies`
- `agents`
- `spends`
- `mixtapes`
- `auth_nonces`

## Security Rules Posture

- Current rules are deny-by-default for all collections.
- Client apps do not write Firestore directly for vault data; API writes via Firebase Admin SDK.

## Required Environment

- `GOOGLE_APPLICATION_CREDENTIALS`
- `FIREBASE_PROJECT_ID`

Optional:

- `FIRESTORE_EMULATOR_HOST` for local emulator usage

## Local Emulator Flow

1. Start Firebase emulator for Firestore.
2. Set `FIRESTORE_EMULATOR_HOST=127.0.0.1:8080`.
3. Run API with `npm run dev:api`.

Convenience script:

- `npm run emulator:firestore`

## Index Suggestions

Create single-field/compound indexes for:

- `spends.wallet_id` (querying wallet history)
- `agents.api_key_hash` (auth lookup)

## Firebase Session Bridge

- Web route `/web3` can create anonymous Firebase auth sessions.
- API endpoint `POST /v1/auth/firebase-session` verifies Firebase ID token and returns API session token.
- Use returned token as `x-miny-session` header for protected API operations.

## Agent API Key Rotation

- Rotate exposed keys via `POST /v1/agents/{agent_id}/rotate-key`.
- Rotation stores only the new hash in Firestore and returns the new clear-text key once.

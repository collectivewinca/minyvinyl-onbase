# Minyfy Capability Integration Map

Existing Minyfy capabilities to preserve while migrating to Onbase architecture:

- Mixtape creation and track import UX -> `apps/web` feature module to be ported next
- Social sharing and comments -> gated community routes in `apps/web`
- Purchase and pledge flows -> connected to wallet funding and policy categories in `apps/api`
- PWA and manifest support -> `apps/web/public/manifest.json`
- Existing media assets -> selective migration from `minyfy/public`

Next implementation targets:

1. Port `makeaminy` creator flow into App Router pages.
2. Connect Firebase content records to wallet-aware licensing events.
3. Add Base account login + smart wallet onboarding.
4. Add Base Pay / Commerce funding adapters for USDC settlement.

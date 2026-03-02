# 🎵 Minyvinyl OnBase

**A Phygital Music Platform with AI-Powered Treasury Infrastructure on Base**

Full-stack monorepo combining creator tools, social features, and autonomous agent vault system for musicians, fans, and AI agents in the music industry.

---

## 📚 Important Documentation

- **[EXECUTIVE_SUMMARY.md](./EXECUTIVE_SUMMARY.md)** - Start here! Project overview, business model, and integration strategy
- **[INTEGRATION_PLAN.md](./INTEGRATION_PLAN.md)** - Detailed 8-week implementation roadmap merging Minyfy + OnBase
- **[API_KEYS.md](./API_KEYS.md)** - Complete setup guide for all required services (Firebase, Stripe, Coinbase, etc.)

---

## 🌟 What We're Building

### For Musicians
- **Create Mixtapes** - Import from Spotify, YouTube, Apple Music with AI-generated artwork
- **Mint NFTs** - Turn mixtapes into collectible NFTs on Base blockchain
- **Sell Physical Vinyl** - NFC-enabled records that unlock on-chain assets
- **Agent Vault** - AI-powered marketing budgets with spending policies

### For Fans
- **Discover & Play** - Browse catalog, listen, comment, vote
- **Collect NFTs** - Own digital mixtapes with USDC payments
- **Engage Socially** - Comments, voice messages, polls, stickers
- **Token-Gated Access** - Unlock exclusive content by holding NFTs

### For AI Agents
- **Autonomous Spending** - Execute marketing campaigns within policy limits
- **Strategy Marketplace** - Purchase marketing intelligence via x402 micropayments
- **On-chain Receipts** - Every transaction recorded via MinyReceipt NFT
- **API Integration** - Scoped API keys with wallet binding

---

## Monorepo Layout

- `apps/web` - Next.js web app (`/`, `/blueprint`, `/documentation`, `/slides`, `/explorer`, `/create`, `/web3`)
- `apps/api` - FastAPI backend for wallets, policies, agents, spending, strategies, NFC, and onchain helpers
- `contracts` - Foundry contracts for ownership masters (ERC-721) and mixtape editions (ERC-1155)
- `packages/sdk` - Shared TypeScript SDK for frontend and integrations
- `docs` - architecture and capability mapping docs

## 🚀 Quick Start

### Prerequisites
1. **Read [API_KEYS.md](./API_KEYS.md)** - Set up required accounts (Firebase, YouTube API, Gemini AI, Stripe)
2. **Node.js 20+** and **Python 3.11+** installed
3. **Firebase Project** created with Firestore, Auth, and Storage enabled

### Installation

1. **Install dependencies:**
```bash
npm install
```

2. **Set up environment variables:**
```bash
# Frontend - apps/web/.env.local
cp apps/web/.env.example apps/web/.env.local
# Add your Firebase, YouTube, Gemini keys (see API_KEYS.md)

# Backend - apps/api/.env
cp apps/api/.env.example apps/api/.env
# Add Firebase service account path
```

3. **Set Firebase credentials:**
```bash
# Windows
set GOOGLE_APPLICATION_CREDENTIALS=apps/api/firebase-service-account.json

# Mac/Linux
export GOOGLE_APPLICATION_CREDENTIALS=apps/api/firebase-service-account.json
```

### Run Development Servers

```bash
# Terminal 1: Start Next.js frontend
npm run dev:web
# http://localhost:3000

# Terminal 2: Start Python FastAPI backend
npm run dev:api
# http://localhost:8000

# Terminal 3 (Optional): Firestore emulator
npm run emulator:firestore
# http://localhost:4000 (UI)
```

### Key URLs
- **Frontend:** http://localhost:3000
- **Explorer:** http://localhost:3000/explorer (Agent vault demo)
- **API Docs:** http://localhost:8000/docs (Swagger UI)
- **Firestore Emulator:** http://localhost:4000

## ✅ Current Capabilities

### Agent Vault System (Production Ready)
- ✅ Wallet create/fund/balance APIs
- ✅ Policy engine (daily cap, transaction limit, category allowlist, approval threshold)
- ✅ Agent registration with one-time API key reveal
- ✅ Spend proposal, approval, and execution lifecycle
- ✅ Strategy catalog with gated details (agent key or x402 proof)
- ✅ NFC UID → salted keccak256 cardHash derivation
- ✅ Counterfactual account derivation for Base smart wallets
- ✅ Firebase Firestore-backed persistence

### Web3 & Blockchain
- ✅ OnchainKit integration (wallet connect, Basenames, identity)
- ✅ SIWE (Sign-In with Ethereum) authentication
- ✅ Smart contracts written (ERC-721 OwnershipMaster, ERC-1155 MixtapeEditions)
- ⏳ Contracts deployed to Base (pending)
- ⏳ Real USDC payments (pending)
- ⏳ Gasless transactions via Paymaster (pending)

### Creator Features (In Progress)
- ✅ Basic mixtape creation API
- ✅ Mixtape storage in Firestore
- ⏳ Full Minyfy feature migration (Spotify, YouTube, AI backgrounds)
- ⏳ Social features (comments, voting, polls)
- ⏳ Catalog & play pages
- ⏳ NFT minting integration

### Coming Soon (See INTEGRATION_PLAN.md)
- 📅 Phase 1-2: Full creator platform migration
- 📅 Phase 3: Social features & discovery
- 📅 Phase 4-5: NFT minting & crypto payments
- 📅 Phase 6-7: Agent vault completion & NFC integration
- 📅 Phase 8: Production launch

## New Routes

- `GET /v1/mixtapes` and `POST /v1/mixtapes`
- `GET /v1/auth/nonce/{address}` and `POST /v1/auth/verify`
- `POST /v1/auth/firebase-session`
- `POST /v1/agents/{agent_id}/rotate-key`
- `GET /api/frames/mixtape` (Next.js Frame metadata route)
- `GET /.well-known/base-manifest.json`

## Auth Verification Notes

- `/v1/auth/nonce/{address}` returns a SIWE-style message template.
- `/v1/auth/verify` performs EIP-191 recovery when `eth-account` is installed (`apps/api[web3]`).
- Without `eth-account`, verify endpoint returns a 401 with an installation hint.

## Strategy Paywall Proofs

- `GET /v1/strategies/{strategy_id}` accepts either `x-agent-api-key` or `x-x402-proof`.
- Supported `x-x402-proof` formats:
  - `hmac:<unix_ts>:<hex_sig>` where `hex_sig = HMAC_SHA256(X402_SHARED_SECRET, "<strategy_id>:<unix_ts>")`
  - `cb:<coinbase_charge_id>` for Coinbase Commerce verification (requires `COINBASE_COMMERCE_API_KEY`)
  - `demo_paid_*` for local development smoke tests
- Coinbase verification checks charge status includes `COMPLETED`, optional `metadata.strategy_id` match, and local USD amount >= `STRATEGY_MIN_PRICE_USD`.

## OnchainKit Integration

- Web app is wrapped with `WagmiProvider`, `QueryClientProvider`, and `OnchainKitProvider`.
- `/web3` includes smart wallet connect/dropdown UX and identity rendering for Base accounts.
- Set `NEXT_PUBLIC_ONCHAINKIT_API_KEY` to enable production API-backed OnchainKit features.

## Firebase Backend

- API persistence uses Firestore collections only.
- See `docs/firebase-backend.md` for emulator workflow and index guidance.

## 🔐 Authentication

### Supported Methods
- **Google OAuth** - Firebase Authentication (for Web2 users)
- **Sign-In with Ethereum (SIWE)** - Wallet-based authentication (for Web3 users)
- **Smart Wallets** - OnchainKit email/passkey login (coming in Phase 4)

### Session Management
- Pass `x-miny-session: <token>` for protected routes
- Session tokens created via `/v1/auth/firebase-session` or `/v1/auth/verify`
- Agent API keys use `x-agent-api-key: <key>` header

### Protected Endpoints
- **Wallets:** Create, fund, balance (require session + owner match)
- **Policies:** Set/get policies (require session + owner match)
- **Agents:** Register, rotate keys (require session + owner match)
- **Spending:** Propose, approve, execute (require session + wallet ownership)
- **Strategies:** Gated details (require agent API key or x402 proof)

---

## 🛠️ Tech Stack

### Frontend
- **Next.js 15** (App Router) - React framework
- **OnchainKit** - Coinbase Web3 components
- **Wagmi + Viem** - Ethereum interactions
- **TailwindCSS** - Styling
- **Firebase Client SDK** - Auth + Storage

### Backend
- **Python FastAPI** - Agent vault & policy engine
- **Firebase Admin SDK** - Firestore + Auth
- **Next.js API Routes** - Simple endpoints & webhooks

### Blockchain
- **Base L2** - Ethereum L2 (Coinbase)
- **Foundry** - Smart contract development
- **Solidity 0.8.24** - Contract language
- **OpenZeppelin** - Contract standards

### Payments
- **Stripe** - Fiat payments (physical vinyl)
- **Coinbase Commerce** - USDC payments (NFTs)
- **x402 Protocol** - Agent micropayments

### AI & APIs
- **Google Gemini AI** - Background generation
- **YouTube Data API** - Video metadata
- **Spotify/Apple Music** - Playlist imports

---

## 📁 Project Structure

```
minyvinyl-onbase/
├── apps/
│   ├── web/                    # Next.js frontend (port 3000)
│   │   ├── app/               # App Router pages
│   │   ├── components/        # React components
│   │   ├── lib/               # Utilities, Firebase, Web3
│   │   └── public/            # Static assets
│   └── api/                   # Python FastAPI (port 8000)
│       └── src/
│           └── miny_vault/    # Policy engine, spending logic
├── contracts/                 # Solidity smart contracts
│   ├── src/
│   │   ├── OwnershipMaster.sol      # ERC-721
│   │   └── MixtapeEditions.sol      # ERC-1155
│   └── script/
│       └── Deploy.s.sol       # Foundry deployment
├── packages/
│   └── sdk/                   # Shared TypeScript SDK
├── docs/                      # Architecture documentation
├── INTEGRATION_PLAN.md        # 8-week implementation roadmap
├── API_KEYS.md               # Service setup guide
├── EXECUTIVE_SUMMARY.md      # Project overview
└── README.md                 # This file
```

---

## 🔧 Development Commands

```bash
# Frontend
npm run dev:web          # Start Next.js dev server
npm run build:web        # Production build
npm run start:web        # Start production server

# Backend
npm run dev:api          # Start FastAPI with hot reload
npm run test:api         # Run pytest tests

# Firebase
npm run emulator:firestore                # Start Firestore emulator
npm run emulator:firestore:export         # Export emulator data
npm run emulator:firestore:import         # Import emulator data

# Smart Contracts
cd contracts
forge build              # Compile contracts
forge test               # Run tests
forge script script/Deploy.s.sol --rpc-url $BASE_SEPOLIA_RPC --broadcast
                         # Deploy to Base testnet
```

---

## 🚢 Deployment

### Frontend (Vercel)
```bash
# Connected to GitHub, auto-deploys on push to main
vercel --prod
```

### Backend (Railway/Render)
```bash
# Deploy Python API
railway up
# OR
render deploy
```

### Smart Contracts (Base)
```bash
cd contracts
forge script script/Deploy.s.sol \
  --rpc-url $BASE_RPC \
  --broadcast \
  --verify
```

---

## 📖 Additional Documentation

- **[docs/firebase-backend.md](./docs/firebase-backend.md)** - Firestore emulator workflow
- **[docs/implementation-plan.md](./docs/implementation-plan.md)** - Original implementation notes
- **[docs/minyfy-integration-roadmap.md](./docs/minyfy-integration-roadmap.md)** - Minyfy merge plan
- **API Docs:** http://localhost:8000/docs (Swagger UI when running)

---

## 🤝 Contributing

See [INTEGRATION_PLAN.md](./INTEGRATION_PLAN.md) for current development phase and tasks.

---

## 📄 License

MIT (or specify your license)

---

## 🆘 Need Help?

1. **Setup Issues:** Check [API_KEYS.md](./API_KEYS.md) for service configuration
2. **Architecture Questions:** Read [EXECUTIVE_SUMMARY.md](./EXECUTIVE_SUMMARY.md)
3. **Implementation Plan:** See [INTEGRATION_PLAN.md](./INTEGRATION_PLAN.md)
4. **Firebase/Firestore:** See [docs/firebase-backend.md](./docs/firebase-backend.md)

---

**Status:** Phase 0 Complete - Planning & Documentation Ready
**Next Step:** Set up accounts from API_KEYS.md and begin Phase 1 (Foundation Merge)
**Timeline:** 8-9 weeks to production launch

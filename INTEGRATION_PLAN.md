# MINYVINYL ONBASE - COMPLETE INTEGRATION PLAN

## 🎯 PROJECT VISION

**Create a unified phygital music platform** that combines:
- **Minyfy's creator tools** (mixtape creation, social features, e-commerce)
- **OnBase's web3 infrastructure** (smart contracts, USDC payments, agent vault)
- **Base blockchain** for ownership, payments, and autonomous agents

## 📊 ARCHITECTURE OVERVIEW

### Unified Repository Structure
```
minyvinyl-onbase/
├── apps/
│   ├── web/                    # Next.js 15 App (unified frontend)
│   │   ├── app/               # App Router pages
│   │   │   ├── (marketing)/  # Landing, blueprint, docs
│   │   │   ├── (creator)/    # Mixtape creation & management
│   │   │   ├── (vault)/      # Agent vault & policy management
│   │   │   ├── (explore)/    # Catalog, play pages
│   │   │   └── api/          # Next.js API routes
│   │   ├── components/       # Shared UI components
│   │   ├── lib/              # Utilities, Firebase, Web3
│   │   └── public/           # Static assets
│   └── api/                   # Python FastAPI (Agent Vault backend)
│       └── src/
│           └── miny_vault/   # Policy engine, spending logic
├── contracts/                 # Solidity smart contracts
│   ├── src/
│   │   ├── OwnershipMaster.sol      # ERC-721 for masters
│   │   ├── MixtapeEditions.sol      # ERC-1155 for mixtapes
│   │   ├── AccessPass.sol           # NFC-gated NFTs
│   │   └── MinyReceipt.sol          # On-chain spending receipts
│   └── script/
│       └── Deploy.s.sol       # Foundry deployment
├── packages/
│   └── sdk/                   # Shared TypeScript SDK
└── docs/                      # Documentation
```

---

## 🔄 SYSTEM INTEGRATION LAYERS

### Layer 1: Authentication & Identity
**Dual Auth System** - Support both Web2 and Web3 users

**Implementation:**
- **Google OAuth** (from Minyfy) - Onboard non-crypto users
- **Sign-In with Ethereum (SIWE)** - Wallet-based authentication
- **Smart Wallet Integration** - Email/passkey-based wallets via OnchainKit
- **Unified User Model** - Single Firebase user document with optional wallet address

**Firebase User Schema:**
```typescript
{
  uid: string;                    // Firebase UID
  email: string;                  // From Google OAuth
  displayName: string;
  photoURL: string;
  walletAddress?: string;         // Optional connected wallet
  baseName?: string;              // Optional basename.eth
  createdAt: timestamp;
  role: 'user' | 'artist' | 'agent';

  // Minyfy fields
  collections: string[];          // Mixtape IDs created
  crates: string[];               // Purchased mixtapes
  pledgeCategory?: string;

  // OnBase fields
  vaultWalletId?: string;         // Associated agent wallet
  apiKeyHash?: string;            // If user is an agent
}
```

---

### Layer 2: Data Architecture
**Firebase Firestore Collections** - Unified schema

#### Existing Minyfy Collections (Preserved)
1. **mixtapes** - Core music collection data
2. **crates** - Purchase orders (physical vinyl)
3. **users** - User profiles

#### New OnBase Collections
4. **wallets** - Agent vault wallets
5. **policies** - Spending policies
6. **agents** - Registered AI agents
7. **spends** - Transaction audit trail
8. **strategies** - Gated marketing intelligence
9. **access_passes** - NFC collectible metadata
10. **receipts** - On-chain spending receipts

#### Enhanced Mixtape Schema
```typescript
{
  // Existing Minyfy fields
  name: string;
  backgroundImage: string;
  tracks: Track[];
  userEmail: string;
  userDisplayName: string;
  commentCount: number;
  voteCount: number;
  votedBy: Vote[];
  comments: Comment[];
  shortenedLink: string;
  createdAt: timestamp;

  // New OnBase fields
  nftTokenId?: number;            // ERC-1155 token ID
  contractAddress?: string;       // Deployed contract address
  onchainMetadataURI?: string;    // IPFS or API URL
  editions?: number;              // Total mintable editions
  mintedCount?: number;           // How many minted
  mintPrice?: string;             // In USDC (e.g., "5.00")
  physicalNfcId?: string;         // Associated NFC tag UID
  accessPassTokenId?: number;     // ERC-721 access pass ID
  royaltyAddress?: string;        // Creator wallet for royalties
  isGated?: boolean;              // Token-gated access
  requiredTokenId?: number;       // Required NFT to view/listen
}
```

---

### Layer 3: Smart Contract Layer
**On-chain Assets & Transactions**

#### Contract Deployments (Base Mainnet - Chain ID 8453)

1. **OwnershipMaster.sol** (ERC-721)
   - **Purpose:** Unique master recording ownership NFTs
   - **Minting:** Artist-only (or via vault wallet)
   - **Use Case:** Grant exclusive rights to stems, royalties, licensing

2. **MixtapeEditions.sol** (ERC-1155)
   - **Purpose:** Multi-edition mixtape NFTs (fans collect)
   - **Minting:** Creator-controlled, gasless via Paymaster
   - **Metadata:** Points to `/api/mixtapes/[id]/metadata.json`
   - **Use Case:** Fans mint digital version, get access to gated content

3. **AccessPass.sol** (NEW - ERC-721)
   - **Purpose:** Physical NFC vinyl ownership NFTs
   - **Minting:** Triggered by NFC tap + payment
   - **Burn Mechanic:** Redeem for physical item
   - **Use Case:** Bridge physical vinyl sales to on-chain records

4. **MinyReceipt.sol** (NEW - ERC-721)
   - **Purpose:** On-chain spending receipts for agent transactions
   - **Minting:** Auto-minted on spend execution
   - **Metadata:** Merchant, amount, category, policy evaluation
   - **Use Case:** Immutable audit trail, tax reporting, compliance

#### Deployment Strategy
```bash
# Base Sepolia (testnet) - Chain ID 84532
forge script script/Deploy.s.sol --rpc-url $BASE_SEPOLIA_RPC --broadcast --verify

# Base Mainnet - Chain ID 8453
forge script script/Deploy.s.sol --rpc-url $BASE_RPC --broadcast --verify
```

---

### Layer 4: Payment Rails
**Dual Payment System** - Fiat + Crypto

#### Traditional Payments (Preserved from Minyfy)
- **Stripe Checkout** - Physical vinyl sales ($49.99 or $14.99 with pledge)
- **Use Case:** Non-crypto users buying physical goods

#### Crypto Payments (New)
- **Coinbase Commerce** - USDC checkout for digital mixtapes
- **On-chain Minting** - Pay USDC → mint MixtapeEditions NFT
- **Agent Wallet Funding** - Direct USDC transfers to vault wallets
- **x402 Micropayments** - Strategy marketplace (agents pay per request)

**Payment Flow Examples:**

**Physical Vinyl Purchase (Existing):**
```
User → Stripe Checkout → Crate created in Firestore → Email confirmation
```

**Digital Mixtape NFT Purchase (New):**
```
User → Connect Wallet → Pay USDC → Smart contract mint → NFT in wallet → Update Firestore
```

**Strategy Purchase by Agent (New):**
```
Agent → API call with x-agent-api-key → x402 proof header → Verify USDC payment → Return strategy JSON
```

---

### Layer 5: Creator Features (Minyfy Integration)

#### Migrate Existing Pages to App Router
| Minyfy (Pages Router) | OnBase (App Router) | Status |
|----------------------|---------------------|--------|
| `/makeaminy` | `/create` | ✅ Exists (basic) |
| `/catalog` | `/catalog` or `/explore/catalog` | 🔨 Need to migrate |
| `/play/[id]` | `/play/[id]` | 🔨 Need YouTube player |
| `/collections` | `/collections` or `/profile/mixtapes` | 🔨 Need to build |
| `/crates` | `/crates` or `/profile/orders` | 🔨 Need to build |
| `/reddit` | `/import/reddit` | 🔨 Optional feature |
| `/lastfm` | `/import/lastfm` | 🔨 Optional feature |

#### Key Features to Port
1. **Music Import Methods:**
   - YouTube playlist URL → Already has basic version
   - Spotify search & import → Port component
   - Apple Music integration → Port MusicKit JS
   - Discogs catalog → Port component
   - Reddit thread parsing → Port AI logic
   - Last.fm history → Port API integration

2. **AI Background Generation:**
   - Google Gemini 2.5 Flash Image model
   - Custom prompt input
   - Pre-made background library
   - Canvas rendering with hexagonal design

3. **Social Features:**
   - Comment system (text, voice, sticker, poll)
   - Voting/upvote system
   - Real-time comment counts
   - Reply threading
   - Track-specific comments

4. **Visual Design System:**
   - Hexagonal vinyl layout
   - Dynamic text overlays
   - Canvas-to-image export (WebP + PNG)
   - Image compression & upload to Firebase Storage

5. **Sharing & Discovery:**
   - Custom short URLs (go.minyvinyl.com)
   - Social share buttons
   - PWA native sharing
   - OpenGraph/Twitter Cards
   - Tag-based browsing
   - Search functionality

---

### Layer 6: Agent Vault System (OnBase Core)

#### Keep Python FastAPI Backend
**Rationale:** Complex policy evaluation, spending lifecycle, and agent logic are better suited to Python's data processing capabilities. Next.js API routes can proxy to FastAPI.

**Architecture:**
```
Next.js Frontend → Next.js API Routes (auth, simple queries) → Python FastAPI (policy engine, spending)
```

**Key Endpoints to Keep in Python:**
- `/v1/policies` - Policy CRUD and evaluation
- `/v1/spending` - Multi-step transaction lifecycle
- `/v1/agents` - API key generation with hashing
- `/v1/strategies` - x402 paywall logic

**Endpoints to Move to Next.js:**
- `/v1/wallets` - Simple Firestore CRUD
- `/v1/mixtapes` - Already exists, enhance with Minyfy features
- `/v1/auth` - Unify with Google OAuth
- `/v1/nfc` - Simple hash derivation

#### Enhanced Wallet Types
**Original:** `artist`, `agent`, `campaign`

**New Types:**
- `creator` - Individual musicians creating mixtapes
- `collector` - Fans buying and curating collections
- `campaign` - Marketing budget for album/tour promotion
- `agent` - AI-powered spending automation

#### Policy Engine Enhancements
**Additional Policy Rules:**
- `tokenGatingRequired: boolean` - Require NFT ownership for actions
- `royaltySplitAddress: string` - Auto-route % to collaborators
- `geofencing: string[]` - Restrict spending by location
- `timeWindow: { start: string, end: string }` - Campaign duration limits
- `strategyAllowlist: string[]` - Only permit specific strategy IDs

---

### Layer 7: NFC Phygital Integration

#### Hardware Requirements
- **NFC Tags:** NTAG 424 DNA (recommended for security)
- **Placement:** Embedded in physical vinyl records
- **UID:** Unique identifier per tag (7-byte hex)

#### Backend Flow
1. **Tag Manufacturing:**
   ```typescript
   // Pre-generate counterfactual addresses
   const cardHash = keccak256(solidityPacked(['bytes', 'bytes32'], [nfcUID, secretSalt]));
   const walletAddress = computeCounterfactualAddress(cardHash);
   ```

2. **Physical Tap Detection:**
   ```typescript
   // User taps phone to vinyl
   POST /v1/nfc/tap
   Body: { uid: "04:A1:B2:C3:D4:E5:F6", mixtapeId: "mix_123" }

   // Backend verifies:
   // 1. UID is valid
   // 2. AccessPass NFT exists or can be minted
   // 3. User has paid for physical vinyl (check crates collection)
   ```

3. **NFT Minting:**
   ```solidity
   // Mint AccessPass NFT to user's wallet
   AccessPass.mint(userWallet, tokenId, mixtapeId, cardHash);
   ```

4. **Campaign Wallet Funding:**
   ```typescript
   // 70% of vinyl sale proceeds → artist's vault wallet
   await fundWallet(artistWalletId, amount * 0.7);
   ```

#### Frontend Integration
- **Component:** `<NFCReader />` using Web NFC API (Chrome/Android)
- **Fallback:** Manual UID entry or QR code scan
- **Redemption Flow:** Burn AccessPass NFT → trigger physical shipment
- **Verification UI:** Show NFT ownership in user's profile

---

### Layer 8: x402 Strategy Marketplace

#### Protocol Implementation
**x402 Payment Required** - HTTP 402 status code with payment proof

**Request Format:**
```http
GET /v1/strategies/strat_playlist_pitching_001/detail
Headers:
  x-agent-api-key: agt_XXX_YYYYYYY
  x-x402-proof: hmac-sha256:1234567890abcdef...
  x-x402-amount: 0.50
  x-x402-currency: USDC
  x-x402-tx-hash: 0xabcdef... (Base transaction hash)
```

**Backend Verification:**
```python
# 1. Verify agent API key
agent = get_agent_by_api_key(api_key_hash)

# 2. Verify USDC payment on Base
tx = web3.eth.get_transaction(tx_hash)
assert tx.to == STRATEGY_PAYMENT_ADDRESS
assert tx.value >= required_amount

# 3. Log payment in Firestore
create_strategy_purchase(agent_id, strategy_id, amount)

# 4. Return full strategy content
return strategy_detail_json
```

#### Payment Methods Supported
1. **HMAC Proof** (demo/testing)
2. **Coinbase Commerce** (production)
3. **Base L2 Direct Transfer** (on-chain verification)
4. **Demo Token** (development only)

#### Strategy Content Structure
```typescript
{
  id: string;                     // "strat_playlist_pitching_001"
  title: string;
  category: string;               // "playlist", "social", "pr"
  price: number;                  // 0.50 (USDC)
  summary: string;                // Free preview

  // Gated content (requires payment)
  detail: {
    approach: string;
    platforms: string[];
    estimatedCost: string;
    expectedROI: string;
    timeframe: string;
    successMetrics: string[];
    stepByStep: string[];
    exampleCampaigns: Campaign[];
    curatorContacts: Contact[];   // Valuable data
    pitchTemplates: string[];
  }
}
```

---

## 🚀 IMPLEMENTATION PHASES

### **PHASE 1: Foundation Merge (Week 1-2)**
**Goal:** Unify both codebases into single repo with working features from both

#### Tasks:
1. **Repository Setup**
   - [x] Current OnBase repo is the base
   - [ ] Create new branches: `main`, `develop`, `feature/*`
   - [ ] Copy Minyfy components to `apps/web/components/`
   - [ ] Copy Minyfy styles to `apps/web/styles/`
   - [ ] Merge `package.json` dependencies

2. **Firebase Configuration**
   - [ ] Use single Firebase project for both systems
   - [ ] Merge Firestore rules (allow mixtapes, deny-by-default for vault)
   - [ ] Update security rules for new collections
   - [ ] Test emulator with both data models

3. **Authentication Unification**
   - [ ] Keep Google OAuth from Minyfy
   - [ ] Add SIWE alongside Google (not replacement)
   - [ ] Create unified `useAuth()` hook
   - [ ] Session management in localStorage + Firebase
   - [ ] Update header to show both login options

4. **Basic Page Migration**
   - [ ] Port `/catalog` to App Router → `/explore/catalog`
   - [ ] Port `/play/[id]` to App Router → `/play/[id]`
   - [ ] Port `/collections` → `/profile/mixtapes`
   - [ ] Port `/crates` → `/profile/orders`
   - [ ] Keep `/explorer` for agent vault demo

5. **Component Library Merge**
   - [ ] Audit duplicate components (Gallery, Header, Footer)
   - [ ] Create unified design system
   - [ ] Migrate to Minyfy's color palette (orange, lime, cyan)
   - [ ] Update Tailwind config with custom tokens

**Deliverable:** Single Next.js app with Minyfy UI + OnBase vault backend working side-by-side

---

### **PHASE 2: Enhanced Mixtape Creation (Week 2-3)**
**Goal:** Upgrade mixtape creation with all Minyfy import methods + AI generation

#### Tasks:
1. **Import Methods Integration**
   - [ ] Port Spotify search component
   - [ ] Port Apple Music MusicKit integration
   - [ ] Port Discogs API search
   - [ ] Port YouTube playlist bulk import (not just individual search)
   - [ ] Optional: Reddit thread parsing
   - [ ] Optional: Last.fm history import

2. **AI Background Generation**
   - [ ] Integrate Google Gemini 2.5 Flash Image API
   - [ ] Add custom prompt input field
   - [ ] Build pre-made background selector
   - [ ] Implement background preview before finalize

3. **Canvas Rendering System**
   - [ ] Port hexagonal design layout from Minyfy
   - [ ] Implement html2canvas for image generation
   - [ ] Generate both WebP (web) and PNG (email) versions
   - [ ] Upload to Firebase Storage (or IPFS for NFTs)

4. **Metadata Enhancement**
   - [ ] YouTube data fetching for each track (title, thumbnail, duration)
   - [ ] Store video IDs in Firestore for playback
   - [ ] Generate OpenGraph images for sharing
   - [ ] Create JSON metadata for NFTs (EIP-721 compliant)

5. **URL Shortening**
   - [ ] Port custom shortener API (go.minyvinyl.com)
   - [ ] Generate unique slugs for each mixtape
   - [ ] Update share screen to show short URL

**Deliverable:** Full-featured mixtape creator matching Minyfy capabilities

---

### **PHASE 3: Social Features & Discovery (Week 3-4)**
**Goal:** Add comments, voting, and catalog browsing

#### Tasks:
1. **Comment System**
   - [ ] Port CommentSection component
   - [ ] Text comments with author info
   - [ ] Voice message recording (WaveSurfer.js)
   - [ ] Sticker reactions (migrate sticker assets)
   - [ ] Poll creation and voting
   - [ ] Reply threading
   - [ ] Track-specific comment anchoring

2. **Voting & Engagement**
   - [ ] Implement upvote system (1 per user per day)
   - [ ] Confetti animation on vote
   - [ ] Real-time vote count updates
   - [ ] Comment count tracking
   - [ ] Update catalog sorting (Latest, Most Voted, Most Commented)

3. **Catalog & Search**
   - [ ] Build grid layout with filters
   - [ ] Tag-based filtering
   - [ ] Search by title, artist, curator
   - [ ] Pagination or infinite scroll
   - [ ] Featured mixtapes section

4. **Play Page Enhancements**
   - [ ] YouTube player integration (auto-play first track)
   - [ ] Track list with clickable songs
   - [ ] Next/previous track controls
   - [ ] Share modal with social buttons
   - [ ] NFT minting button (if not minted yet)

5. **User Profiles**
   - [ ] `/profile/[userId]` page
   - [ ] Display user's created mixtapes
   - [ ] Show purchased mixtapes (crates)
   - [ ] Wallet address display (if connected)
   - [ ] Agent vault stats (if artist role)

**Deliverable:** Full social music platform with discovery features

---

### **PHASE 4: Web3 & NFT Integration (Week 4-5)**
**Goal:** Enable NFT minting for mixtapes and wallet-based features

#### Tasks:
1. **Smart Contract Deployment**
   - [ ] Deploy OwnershipMaster to Base Sepolia testnet
   - [ ] Deploy MixtapeEditions to Base Sepolia testnet
   - [ ] Deploy AccessPass.sol to Base Sepolia testnet
   - [ ] Verify contracts on BaseScan
   - [ ] After testing, deploy to Base mainnet

2. **Minting Integration**
   - [ ] Add "Mint as NFT" button to mixtape creation flow
   - [ ] Connect to MixtapeEditions contract
   - [ ] Upload metadata JSON to IPFS (or Firebase)
   - [ ] Call `mint()` function via Wagmi
   - [ ] Store `tokenId` and `contractAddress` in Firestore

3. **Gasless Transactions (Paymaster)**
   - [ ] Set up Coinbase Paymaster account
   - [ ] Configure gas sponsorship policy
   - [ ] Wrap minting calls with Paymaster
   - [ ] User sees "$0 gas" for minting

4. **NFT Display**
   - [ ] Show "NFT" badge on minted mixtapes in catalog
   - [ ] Display token ID and contract address on play page
   - [ ] Link to BaseScan explorer
   - [ ] Show current holder count (mintedCount)
   - [ ] "View on OpenSea" link

5. **Token-Gated Content**
   - [ ] Check wallet for specific NFT ownership
   - [ ] Lock play page unless user owns NFT (if `isGated: true`)
   - [ ] Show "Purchase NFT to Listen" modal
   - [ ] Redirect to minting flow

6. **Wallet Integration in Header**
   - [ ] OnchainKit ConnectWallet button
   - [ ] Display Basename if available
   - [ ] Show wallet address
   - [ ] Link to user's profile/vault

**Deliverable:** Users can mint mixtapes as NFTs on Base with gasless transactions

---

### **PHASE 5: Crypto Payments & Commerce (Week 5-6)**
**Goal:** Add USDC payment rails for digital mixtapes

#### Tasks:
1. **Coinbase Commerce Setup**
   - [ ] Create Coinbase Commerce account
   - [ ] Generate API key
   - [ ] Configure webhook endpoint
   - [ ] Test USDC checkout flow

2. **NFT Purchase Flow**
   - [ ] Add "Buy NFT" button on play page
   - [ ] Modal with USDC price (e.g., $5.00)
   - [ ] Initiate Coinbase Commerce checkout
   - [ ] Redirect user to payment page
   - [ ] Webhook receives payment confirmation
   - [ ] Trigger NFT mint to buyer's wallet

3. **Dual Payment Options**
   - [ ] Keep Stripe for physical vinyl ($49.99)
   - [ ] Add "Digital NFT" option with USDC ($5-10)
   - [ ] Show both payment buttons on play page
   - [ ] Track purchases in separate collections (crates vs nft_purchases)

4. **USDC Vault Funding**
   - [ ] Add "Fund Wallet" button in vault UI
   - [ ] Coinbase Onramp integration (card → USDC)
   - [ ] Direct USDC transfer to wallet address
   - [ ] Update `onchain_usdc` balance in Firestore
   - [ ] Show transaction history

5. **Strategy Marketplace Payments**
   - [ ] Implement x402 proof verification (HMAC + Coinbase Commerce)
   - [ ] Verify Base L2 transaction hash for USDC payment
   - [ ] Log strategy purchases in Firestore
   - [ ] Return full strategy detail JSON after payment

**Deliverable:** Full crypto payment rails for digital goods + agent strategies

---

### **PHASE 6: Agent Vault Enhancements (Week 6-7)**
**Goal:** Complete policy engine and spending automation

#### Tasks:
1. **On-chain Spending Execution**
   - [ ] Replace simulated fiat spending with real USDC transfers
   - [ ] Call USDC contract on Base for transfers
   - [ ] Mint MinyReceipt NFT for each spend
   - [ ] Store transaction hash in spends collection

2. **MinyReceipt.sol Implementation**
   - [ ] Write ERC-721 contract for spending receipts
   - [ ] Include metadata: merchant, amount, category, policy evaluation
   - [ ] Deploy to Base
   - [ ] Auto-mint on spend execution

3. **Policy Engine Extensions**
   - [ ] Add token-gating rules (require NFT ownership to spend)
   - [ ] Add royalty split logic (auto-route % to collaborators)
   - [ ] Add geofencing (restrict spending by location via IP)
   - [ ] Add time window enforcement (campaign start/end dates)

4. **Agent Dashboard**
   - [ ] Show agent's wallet balance (USDC)
   - [ ] List all spend requests (proposed, approved, executed)
   - [ ] Policy compliance score (% of spends auto-approved)
   - [ ] ROI tracking (spent vs revenue generated)
   - [ ] Strategy purchase history

5. **Artist Vault Dashboard**
   - [ ] Show all wallets owned by artist (creator, campaign, etc.)
   - [ ] Aggregate spending across campaigns
   - [ ] Revenue dashboard (NFT sales, physical vinyl, streaming)
   - [ ] Policy editor UI (set spending rules)
   - [ ] Approve/reject pending spends

**Deliverable:** Production-ready agent vault with on-chain spending

---

### **PHASE 7: NFC Phygital Bridge (Week 7-8)**
**Goal:** Connect physical vinyl to on-chain assets

#### Tasks:
1. **AccessPass Contract Deployment**
   - [ ] Write AccessPass.sol (ERC-721 with burn mechanic)
   - [ ] Deploy to Base
   - [ ] Verify on BaseScan

2. **NFC Tap Endpoint**
   - [ ] Implement `/api/nfc/tap` in Next.js API routes
   - [ ] Accept NFC UID from mobile device
   - [ ] Verify UID against Firestore (access_passes collection)
   - [ ] Check if user has purchased physical vinyl (crates collection)
   - [ ] Mint AccessPass NFT to user's wallet

3. **Frontend NFC Reader**
   - [ ] Use Web NFC API (Chrome/Android only)
   - [ ] Fallback: Manual UID input or QR code scan
   - [ ] Show "Tap your vinyl to claim NFT" modal
   - [ ] Display minted NFT confirmation

4. **Counterfactual Address Derivation**
   - [ ] Pre-compute wallet addresses during manufacturing
   - [ ] Store mapping in Firestore (nfcUID → walletAddress)
   - [ ] Allow vinyl to "hold" assets before user claims

5. **Physical Redemption Flow**
   - [ ] "Redeem Physical Vinyl" button in profile
   - [ ] Burn AccessPass NFT
   - [ ] Trigger Firestore update → mark as redeemed
   - [ ] Notify fulfillment team (email or webhook)
   - [ ] Ship physical vinyl to user's address (from crates)

6. **Campaign Wallet Funding Logic**
   - [ ] On vinyl purchase (Stripe success), fund artist's vault wallet
   - [ ] Transfer 70% of sale to `campaignWalletId`
   - [ ] Update `fiat_available` or `onchain_usdc` balance
   - [ ] Log transaction in ledger

**Deliverable:** Full phygital loop - tap vinyl → mint NFT → redeem physical

---

### **PHASE 8: Polish & Production (Week 8-9)**
**Goal:** Production-ready deployment

#### Tasks:
1. **Testing**
   - [ ] Unit tests for policy engine (Python)
   - [ ] Integration tests for spending lifecycle
   - [ ] E2E tests for mixtape creation flow (Playwright)
   - [ ] Smart contract tests (Foundry)
   - [ ] Load testing (Firestore query limits)

2. **Security Audit**
   - [ ] Smart contract audit (OpenZeppelin/Certik)
   - [ ] API endpoint security review
   - [ ] Firebase security rules audit
   - [ ] Rate limiting on all public endpoints
   - [ ] Input validation and sanitization

3. **Performance Optimization**
   - [ ] Image optimization (WebP, lazy loading)
   - [ ] Code splitting (Next.js dynamic imports)
   - [ ] Firebase query optimization (indexes)
   - [ ] CDN for static assets (Vercel Edge)
   - [ ] Caching strategy (SWR, React Query)

4. **Documentation**
   - [ ] API documentation (Swagger/OpenAPI)
   - [ ] User guides (how to create mixtape, mint NFT, etc.)
   - [ ] Developer docs (setup, deployment, architecture)
   - [ ] Video tutorials (YouTube)

5. **Deployment**
   - [ ] Deploy Next.js to Vercel
   - [ ] Deploy FastAPI to Railway/Render/AWS Lambda
   - [ ] Deploy smart contracts to Base mainnet
   - [ ] Configure custom domains (minyvinyl.com, onbase.minyvinyl.com)
   - [ ] Set up monitoring (Sentry, LogRocket)
   - [ ] Analytics (Mixpanel, Google Analytics)

6. **Marketing Pages**
   - [ ] Update landing page with unified messaging
   - [ ] Create demo videos for each feature
   - [ ] Build press kit (logos, screenshots)
   - [ ] Launch announcement (Twitter, Farcaster, Product Hunt)

**Deliverable:** Live production app on Base mainnet

---

## 🛠️ TECHNICAL DECISIONS

### 1. Next.js API Routes vs Python FastAPI
**Decision:** Hybrid approach

**Next.js API Routes (`/api/*`):**
- Authentication (Google OAuth, SIWE session management)
- Simple Firestore queries (get mixtape, list catalog)
- File uploads (images to Firebase Storage)
- Webhooks (Stripe, Coinbase Commerce)
- Public endpoints (no complex logic)

**Python FastAPI (`/v1/*`):**
- Policy evaluation (complex business logic)
- Spending lifecycle (multi-step transactions)
- Agent API key generation (cryptographic hashing)
- x402 proof verification (payment validation)
- Strategy recommendation engine (future: ML-based)

**Communication:** Next.js proxies to FastAPI via internal HTTP calls or deploy both behind a load balancer.

### 2. Database Architecture
**Decision:** Firebase Firestore (as requested)

**Rationale:**
- Already integrated in both projects
- Real-time listeners for social features (comments, votes)
- Scalable with Firebase emulator for local dev
- No PostgreSQL double-entry ledger needed (keep simple balance tracking)

**Trade-offs:**
- Harder to implement complex queries (no SQL joins)
- Manual denormalization required (e.g., duplicate data across collections)
- Cost scales with reads/writes (optimize with caching)

**Future Consideration:** Add PostgreSQL for ledger/accounting if needed for Virtuals ACP integration later.

### 3. Image Storage
**Decision:** Hybrid - Firebase Storage + IPFS

**Firebase Storage:**
- User-uploaded backgrounds
- Generated mixtape images (WebP, PNG)
- Fast CDN delivery

**IPFS (via Pinata/Web3.Storage):**
- NFT metadata JSON
- Immutable mixtape cover art for on-chain assets
- Required for decentralized NFT standards

### 4. Payment Processing
**Decision:** Multi-rail approach

**Stripe:** Physical vinyl sales (fiat)
**Coinbase Commerce:** Digital NFT sales (USDC)
**Direct USDC Transfer:** Vault wallet funding, agent-to-agent payments
**x402 Micropayments:** Strategy marketplace

### 5. Smart Wallet vs Traditional Wallet
**Decision:** Support both

**OnchainKit Smart Wallets:**
- Email/passkey login
- Gasless transactions
- Better UX for non-crypto users
- Use for NFT minting

**Traditional Wallets (MetaMask, WalletConnect):**
- Direct USDC transfers
- Existing crypto users
- Agent wallet management
- Use for vault funding

---

## 📦 DEPENDENCY MANAGEMENT

### Unified package.json (apps/web)
**Key Dependencies:**

**From Minyfy:**
- `@google/generative-ai` - Gemini AI image generation
- `googleapis` - YouTube API
- `html2canvas`, `html-to-image` - Canvas rendering
- `wavesurfer.js` - Audio waveforms
- `sharp` - Server-side image processing
- `stripe` - Payment processing
- `axios` - HTTP client

**From OnBase:**
- `@coinbase/onchainkit` - Wallet & identity
- `wagmi`, `viem` - Web3 interactions
- `@tanstack/react-query` - Data fetching
- `firebase` - Database & auth

**New Additions:**
- `@pinata/sdk` - IPFS uploads
- `ethers` or `viem` - USDC contract interactions
- `@coinbase/commerce-sdk` - Coinbase Commerce
- `next-pwa` - PWA support (keep from Minyfy)

### Python requirements.txt (apps/api)
**No changes needed** - Keep existing FastAPI stack

---

## 🔑 CONFIGURATION & ENV VARS

See **API_KEYS.md** for complete list of required environment variables.

---

## 🎨 DESIGN SYSTEM UNIFICATION

### Color Palette (Keep Minyfy's)
```css
:root {
  --color-bg-primary: #070b0f;
  --color-bg-secondary: #0e141b;
  --color-accent-orange: #ff8f3f;
  --color-accent-lime: #bdf46c;
  --color-accent-cyan: #46e4e0;
  --color-text-primary: #ffffff;
  --color-text-secondary: #94a3b8;
}
```

### Typography
- **Headings:** Archivo Black
- **Body:** Manrope
- **Decorative:** Wittgenstein
- **Alt:** Plus Jakarta Sans

### Component Standards
- Use Tailwind CSS for all styling
- Follow shadcn/ui patterns for complex components
- Framer Motion for animations
- Lucide React for icons

---

## 🚀 DEPLOYMENT ARCHITECTURE

### Vercel (Next.js Frontend)
- **Main Site:** minyvinyl.com
- **OnBase Subdomain:** onbase.minyvinyl.com
- **Short URLs:** go.minyvinyl.com
- **Environment:** Production, Preview, Development

### Railway/Render (Python FastAPI)
- **API URL:** api.minyvinyl.com/v1
- **Health Check:** /v1/health
- **Swagger Docs:** /docs

### Firebase (Backend Services)
- **Firestore:** Database
- **Storage:** Images & files
- **Auth:** Google OAuth & session tokens
- **Hosting:** Serve manifest files (optional)

### Base L2 (Blockchain)
- **Network:** Base Mainnet (Chain ID 8453)
- **Contracts:**
  - OwnershipMaster: 0x...
  - MixtapeEditions: 0x...
  - AccessPass: 0x...
  - MinyReceipt: 0x...
- **Explorer:** https://basescan.org

---

## 📊 SUCCESS METRICS

### Technical KPIs
- [ ] 100% of Minyfy features ported
- [ ] 100% of OnBase vault features working
- [ ] <2s page load time (Lighthouse 90+)
- [ ] 0 security vulnerabilities (audit clean)
- [ ] 99.9% uptime (monitoring alerts)

### User KPIs
- [ ] 1000+ mixtapes created
- [ ] 500+ NFTs minted
- [ ] 100+ physical vinyls sold
- [ ] 50+ agent wallets created
- [ ] $10K+ USDC transacted

### Web3 KPIs
- [ ] All contracts deployed & verified on Base
- [ ] Gasless transactions working (Paymaster)
- [ ] Average gas cost < $0.01 per transaction
- [ ] NFT metadata on IPFS (100% decentralized)

---

## 🤝 COLLABORATION WORKFLOW

### Git Branching Strategy
```
main → production deployments
develop → integration branch
feature/* → new features
bugfix/* → bug fixes
hotfix/* → urgent production fixes
```

### Commit Conventions
```
feat: Add Spotify playlist import
fix: Resolve vote count not updating
docs: Update API_KEYS.md with new services
style: Format Header component
refactor: Extract policy evaluation logic
test: Add unit tests for spending flow
chore: Upgrade dependencies
```

### Pull Request Template
```markdown
## Description
Brief description of changes

## Type of Change
- [ ] New feature
- [ ] Bug fix
- [ ] Breaking change
- [ ] Documentation update

## Testing
- [ ] Unit tests pass
- [ ] Manual testing completed
- [ ] E2E tests pass

## Screenshots (if applicable)
[Add images]

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-reviewed code
- [ ] Commented complex logic
- [ ] Updated documentation
- [ ] No new warnings
```

---

## 📚 ADDITIONAL RESOURCES

### Documentation Links
- [Base Developer Docs](https://docs.base.org)
- [OnchainKit Docs](https://onchainkit.xyz)
- [Firebase Docs](https://firebase.google.com/docs)
- [Next.js App Router](https://nextjs.org/docs/app)
- [Foundry Book](https://book.getfoundry.sh)

### Example Projects
- [Minyfy Original](D:\Internship\Projects\minyfy)
- [OnBase Explorer](https://onbase.minyvinyl.com/explorer)
- [Base Cookbook](https://github.com/base-org/base-cookbook)

---

## 🎯 NEXT IMMEDIATE ACTIONS

1. **Review this plan** - Confirm approach with team
2. **Set up API accounts** - See API_KEYS.md
3. **Create develop branch** - Start feature development
4. **Begin Phase 1** - Foundation merge
5. **Daily standups** - Track progress

---

**Last Updated:** 2026-03-02
**Status:** Planning Complete - Ready for Implementation
**Timeline:** 8-9 weeks to production
**Budget:** See API_KEYS.md for service costs

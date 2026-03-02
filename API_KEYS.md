# 🔑 MINYVINYL ONBASE - API KEYS & ACCOUNTS SETUP

This document lists all required API keys, accounts, and services needed to run the full Minyvinyl OnBase platform.

---

## 📋 QUICK SETUP CHECKLIST

- [ ] Firebase Project
- [ ] Google Cloud Platform (for APIs)
- [ ] Coinbase Developer Platform
- [ ] Stripe Account
- [ ] Resend Email Service
- [ ] Music API Services (YouTube, Spotify, Apple Music)
- [ ] AI Services (Google Gemini)
- [ ] Base RPC Provider (Alchemy/Infura)
- [ ] IPFS/Pinata
- [ ] URL Shortener (Custom or service)
- [ ] Optional: Last.fm, Discogs, Vimeo

---

## 🔥 FIREBASE (REQUIRED)

### What it's for:
- **Database:** Firestore for all data storage
- **Authentication:** Google OAuth login
- **Storage:** Image hosting for mixtape covers
- **Hosting:** Optional for static files

### Setup Steps:
1. Go to [Firebase Console](https://console.firebase.google.com)
2. Create new project: `minyvinyl-onbase`
3. Enable **Firestore Database**
4. Enable **Authentication** → Sign-in method → Google
5. Enable **Storage**
6. Go to **Project Settings** → Your apps → Add web app
7. Copy configuration values

### Environment Variables:
```env
# Frontend (Next.js) - apps/web/.env.local
NEXT_PUBLIC_FIREBASE_API_KEY=AIzaSyXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
NEXT_PUBLIC_FIREBASE_AUTH_DOMAIN=minyvinyl-onbase.firebaseapp.com
NEXT_PUBLIC_FIREBASE_PROJECT_ID=minyvinyl-onbase
NEXT_PUBLIC_FIREBASE_STORAGE_BUCKET=minyvinyl-onbase.appspot.com
NEXT_PUBLIC_FIREBASE_MESSAGING_SENDER_ID=123456789012
NEXT_PUBLIC_FIREBASE_APP_ID=1:123456789012:web:abcdef1234567890
NEXT_PUBLIC_FIREBASE_MEASUREMENT_ID=G-XXXXXXXXXX

# Backend (Python API) - apps/api/.env
FIREBASE_PROJECT_ID=minyvinyl-onbase
GOOGLE_APPLICATION_CREDENTIALS=/path/to/service-account-key.json
```

### Service Account (for Python API):
1. Firebase Console → Project Settings → Service Accounts
2. Click "Generate new private key"
3. Save JSON file securely
4. Set path in `GOOGLE_APPLICATION_CREDENTIALS`

### Cost: **Free** (Spark plan) - Upgrades to Blaze (pay-as-you-go) if needed

---

## 🎵 YOUTUBE DATA API (REQUIRED)

### What it's for:
- Video search for track metadata
- Fetch video IDs, thumbnails, titles
- Embed YouTube player on play pages

### Setup Steps:
1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Create/select project linked to Firebase
3. Enable **YouTube Data API v3**
4. Create API key (restrict to your domain)

### Environment Variables:
```env
# Frontend - apps/web/.env.local
NEXT_PUBLIC_YOUTUBE_API_KEY=AIzaSyXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
```

### Cost: **Free** (10,000 quota units/day) - Usually sufficient for small-medium apps

---

## 🎧 SPOTIFY API (OPTIONAL - for playlist import)

### What it's for:
- Search Spotify playlists
- Import track metadata
- Artist search

### Setup Steps:
**Option A: Direct Spotify API (Free but complex OAuth)**
1. Go to [Spotify for Developers](https://developer.spotify.com/dashboard)
2. Create app
3. Get Client ID & Secret

**Option B: RapidAPI Spotify81 (Easier, paid)**
1. Go to [RapidAPI Spotify81](https://rapidapi.com/Glavier/api/spotify81)
2. Subscribe to free tier (500 requests/month)
3. Copy API key

### Environment Variables:
```env
# Frontend - apps/web/.env.local
NEXT_PUBLIC_RAPIDAPI_KEY=XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX

# OR (if using direct Spotify API)
NEXT_PUBLIC_SPOTIFY_CLIENT_ID=XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
NEXT_PUBLIC_SPOTIFY_CLIENT_SECRET=XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
```

### Cost: **Free tier** (RapidAPI) - $10/month for more requests

---

## 🍎 APPLE MUSIC API (OPTIONAL - for Apple Music import)

### What it's for:
- Search Apple Music playlists
- Import track metadata

### Setup Steps:
1. Enroll in [Apple Developer Program](https://developer.apple.com/programs/) ($99/year)
2. Create **MusicKit identifier** in developer portal
3. Generate **MusicKit key** (.p8 file)
4. Get Team ID

### Environment Variables:
```env
# Frontend - apps/web/.env.local
NEXT_PUBLIC_APPLE_MUSIC_TOKEN=XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
NEXT_PUBLIC_APPLE_TEAM_ID=XXXXXXXXXX
NEXT_PUBLIC_APPLE_KEY_ID=XXXXXXXXXX
```

### Cost: **$99/year** (Apple Developer Program)

### Alternative: **Skip for MVP** - Focus on Spotify/YouTube only

---

## 🤖 GOOGLE GEMINI AI (REQUIRED for AI backgrounds)

### What it's for:
- Generate AI backgrounds based on custom prompts
- Use `gemini-2.5-flash-image` model

### Setup Steps:
1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Create API key
3. Enable Gemini API in Google Cloud Console

### Environment Variables:
```env
# Frontend - apps/web/.env.local
NEXT_PUBLIC_GEMINI_API_KEY=AIzaSyXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
```

### Cost: **Free tier** (60 requests/minute) - Paid plans start at $0.125/1M characters

---

## 💳 STRIPE (REQUIRED for physical vinyl sales)

### What it's for:
- Process fiat payments (credit cards, Apple Pay, Google Pay)
- Create checkout sessions
- Handle webhooks for payment confirmation

### Setup Steps:
1. Go to [Stripe Dashboard](https://dashboard.stripe.com)
2. Create account
3. Get API keys (Test & Live)
4. Configure webhook endpoint: `https://minyvinyl.com/api/webhooks/stripe`

### Environment Variables:
```env
# Backend - apps/web/.env.local
STRIPE_SECRET_KEY=sk_test_YOUR_STRIPE_TEST_SECRET_KEY_HERE
STRIPE_PUBLISHABLE_KEY=pk_test_YOUR_STRIPE_TEST_PUBLISHABLE_KEY_HERE
NEXT_PUBLIC_STRIPE_PUBLISHABLE_KEY=pk_test_YOUR_STRIPE_TEST_PUBLISHABLE_KEY_HERE

# For production
STRIPE_SECRET_KEY=sk_live_YOUR_STRIPE_LIVE_SECRET_KEY_HERE
STRIPE_WEBHOOK_SECRET=whsec_YOUR_STRIPE_WEBHOOK_SECRET_HERE
```

### Cost: **2.9% + $0.30** per successful transaction

---

## 💎 COINBASE DEVELOPER PLATFORM (REQUIRED for Web3)

### What it's for:
- **OnchainKit:** Wallet connect, identity components, Basenames
- **Coinbase Commerce:** USDC checkout for NFT sales
- **Paymaster:** Gasless transactions (sponsor gas fees)
- **Agentic Wallets:** Agent-to-agent payments (x402)

### Setup Steps:
1. Go to [Coinbase Developer Platform](https://portal.cdp.coinbase.com)
2. Create project
3. Get **OnchainKit API Key** (for production features)
4. Go to [Coinbase Commerce](https://commerce.coinbase.com)
5. Create account, get API key
6. Set up Paymaster (request access if in beta)

### Environment Variables:
```env
# Frontend - apps/web/.env.local
NEXT_PUBLIC_ONCHAINKIT_API_KEY=XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
NEXT_PUBLIC_COINBASE_COMMERCE_API_KEY=XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX

# Backend - apps/api/.env
COINBASE_COMMERCE_API_KEY=XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
COINBASE_PAYMASTER_API_KEY=XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
```

### Cost:
- **OnchainKit:** Free
- **Coinbase Commerce:** 1% fee on crypto transactions
- **Paymaster:** Custom pricing (contact Coinbase)

---

## 🌐 BASE RPC PROVIDER (REQUIRED for blockchain interactions)

### What it's for:
- Connect to Base network (mainnet & testnet)
- Read/write smart contract data
- Send transactions

### Setup Steps:
**Option A: Alchemy (Recommended)**
1. Go to [Alchemy](https://www.alchemy.com)
2. Create app
3. Select **Base** network
4. Copy HTTP & WebSocket URLs

**Option B: Infura**
1. Go to [Infura](https://infura.io)
2. Create project
3. Select **Base** network
4. Copy Project ID

**Option C: Public RPC (not for production)**
- Base Mainnet: `https://mainnet.base.org`
- Base Sepolia: `https://sepolia.base.org`

### Environment Variables:
```env
# Frontend - apps/web/.env.local
NEXT_PUBLIC_BASE_RPC_URL=https://base-mainnet.g.alchemy.com/v2/YOUR_API_KEY
NEXT_PUBLIC_BASE_SEPOLIA_RPC_URL=https://base-sepolia.g.alchemy.com/v2/YOUR_API_KEY

# Backend - apps/api/.env (if needed for Python)
BASE_RPC_URL=https://base-mainnet.g.alchemy.com/v2/YOUR_API_KEY
```

### Cost: **Free tier** (Alchemy: 300M compute units/month) - Paid plans start at $49/month

---

## 📧 RESEND EMAIL API (REQUIRED for transactional emails)

### What it's for:
- Send mixtape creation confirmations
- Send purchase receipts
- Send pledge discount codes
- Agent notifications

### Setup Steps:
1. Go to [Resend](https://resend.com)
2. Create account
3. Verify domain (e.g., minyvinyl.com)
4. Generate API key

### Environment Variables:
```env
# Backend - apps/web/.env.local
RESEND_API_KEY=re_XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
```

### Cost: **Free** (3,000 emails/month) - $20/month for 50K emails

---

## 🔗 URL SHORTENER (OPTIONAL - for go.minyvinyl.com)

### What it's for:
- Custom branded short URLs for mixtapes
- Example: `go.minyvinyl.com/summer-vibes-2026`

### Setup Steps:
**Option A: Build custom (current Minyfy implementation)**
1. Set up `go.minyvinyl.com` subdomain
2. Deploy Next.js API route to handle redirects
3. Store mappings in Firestore

**Option B: Third-party service**
1. Use [Short.io](https://short.io) or [Rebrandly](https://www.rebrandly.com)
2. Get API key
3. Custom domain setup

### Environment Variables:
```env
# Backend - apps/web/.env.local
SHORTENER_API_KEY=XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
NEXT_PUBLIC_SHORT_URL_DOMAIN=go.minyvinyl.com
```

### Cost: **Free** (if custom) or **$29/month** (Short.io)

---

## 📦 IPFS / PINATA (REQUIRED for NFT metadata)

### What it's for:
- Store NFT metadata JSON files
- Store immutable mixtape cover images
- ERC-721/ERC-1155 standard compliance

### Setup Steps:
**Option A: Pinata (Recommended)**
1. Go to [Pinata](https://pinata.cloud)
2. Create account
3. Generate API keys (JWT)

**Option B: Web3.Storage**
1. Go to [Web3.Storage](https://web3.storage)
2. Create account
3. Generate API token

**Option C: NFT.Storage**
1. Go to [NFT.Storage](https://nft.storage)
2. Create account
3. Generate API key

### Environment Variables:
```env
# Backend - apps/web/.env.local
PINATA_API_KEY=XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
PINATA_SECRET_API_KEY=XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
PINATA_JWT=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...

# OR
WEB3_STORAGE_TOKEN=XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
```

### Cost: **Free tier** (Pinata: 1GB) - $20/month for 100GB

---

## 🎶 LAST.FM API (OPTIONAL - for listening history import)

### What it's for:
- Import user's Last.fm listening history
- Auto-generate mixtapes from top tracks

### Setup Steps:
1. Go to [Last.fm API](https://www.last.fm/api)
2. Create account
3. Get API key

### Environment Variables:
```env
# Frontend - apps/web/.env.local
NEXT_PUBLIC_LASTFM_API_KEY=XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
```

### Cost: **Free**

---

## 💿 DISCOGS API (OPTIONAL - for catalog import)

### What it's for:
- Search Discogs music catalog
- Import album/release track listings

### Setup Steps:
1. Go to [Discogs Developers](https://www.discogs.com/developers)
2. Create account
3. Register application
4. Get Consumer Key & Secret

### Environment Variables:
```env
# Frontend - apps/web/.env.local
NEXT_PUBLIC_DISCOGS_CONSUMER_KEY=XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
NEXT_PUBLIC_DISCOGS_CONSUMER_SECRET=XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
```

### Cost: **Free**

---

## 📹 VIMEO API (OPTIONAL - not currently used)

### What it's for:
- Upload/manage videos
- Alternative to YouTube for hosting

### Setup Steps:
1. Go to [Vimeo Developer](https://developer.vimeo.com)
2. Create app
3. Generate access token

### Environment Variables:
```env
# Backend - apps/web/.env.local
VIMEO_ACCESS_TOKEN=XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
VIMEO_UPDATE_API_KEY=XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
```

### Cost: **Vimeo Plus** ($7/month minimum)

### Recommendation: **Skip for MVP** - Use YouTube only

---

## 🔐 SECURITY & INTERNAL SECRETS

### What it's for:
- Rate limiting
- Request validation
- Admin access
- NFC hash derivation

### Generate Secure Secrets:
```bash
# Generate random 32-byte hex string
openssl rand -hex 32

# Or use Node.js
node -e "console.log(require('crypto').randomBytes(32).toString('hex'))"
```

### Environment Variables:
```env
# Backend - apps/web/.env.local
APP_ORIGIN_ALLOWLIST=http://localhost:3000,https://minyvinyl.com,https://onbase.minyvinyl.com
PLEDGE_DISCOUNT_TOKEN=XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
IMAGE_FETCH_HOST_ALLOWLIST=firebase.google.com,storage.googleapis.com,pinata.cloud
IMAGE_UPLOAD_API_KEY=XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
ADMIN_EMAILS=your-email@example.com,another-admin@example.com

# Python API - apps/api/.env
NFC_SECRET_SALT=XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
X402_SHARED_SECRET=XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
SIWE_DOMAIN=minyvinyl.com
SIWE_URI=https://minyvinyl.com
SIWE_CHAIN_ID=8453
STRATEGY_MIN_PRICE_USD=0.50
```

---

## 💼 TESTNET TOKENS & WALLET SETUP (START HERE FOR FREE TESTING)

### 🎯 IMPORTANT: You Can Test Everything for FREE!

**Base Sepolia Testnet = $0 cost for all testing**
- Deploy contracts: **FREE**
- Mint NFTs: **FREE**
- Test USDC payments: **FREE**
- All transactions: **FREE**

**Only mainnet deployment costs money (~$40 one-time)**

---

### Step 1: Install MetaMask Wallet

1. **Install MetaMask Browser Extension**
   - Go to [https://metamask.io](https://metamask.io)
   - Click "Download" → Select your browser (Chrome, Firefox, Brave, Edge)
   - Install extension and follow setup wizard

2. **Create New Wallet**
   - Click "Create a new wallet"
   - Set a strong password
   - **CRITICAL:** Write down your 12-word Secret Recovery Phrase on paper
   - Store it securely (never digital, never share)
   - Confirm your recovery phrase

3. **Get Your Wallet Address**
   - Click MetaMask extension icon
   - You'll see your address like: `0x1234...5678`
   - Click to copy full address

---

### Step 2: Add Base Sepolia Testnet Network

**Option A: Automatic (Easiest)**
1. Go to [https://chainlist.org](https://chainlist.org)
2. Search "Base Sepolia"
3. Click "Connect Wallet" → "Add to MetaMask"
4. Approve in MetaMask

**Option B: Manual**
1. Open MetaMask → Click network dropdown (top left)
2. Click "Add Network" → "Add a network manually"
3. Enter these details:

```
Network Name: Base Sepolia Testnet
RPC URL: https://sepolia.base.org
Chain ID: 84532
Currency Symbol: ETH
Block Explorer: https://sepolia.basescan.org
```

4. Click "Save"
5. Switch to "Base Sepolia Testnet" network

---

### Step 3: Get FREE Testnet ETH (Required for Gas)

**You'll need testnet ETH to deploy contracts and test transactions.**

#### Faucet #1: QuickNode (Recommended - Most Reliable)
1. Go to [https://faucet.quicknode.com/base/sepolia](https://faucet.quicknode.com/base/sepolia)
2. Paste your wallet address
3. Complete CAPTCHA
4. Click "Continue"
5. Receive **0.05 ETH** (testnet - worth $0)
6. Wait 24 hours to request again

#### Faucet #2: Alchemy (0.1 ETH per day)
1. Go to [https://www.alchemy.com/faucets/base-sepolia](https://www.alchemy.com/faucets/base-sepolia)
2. Sign in with email (free account)
3. Paste your wallet address
4. Complete verification
5. Receive **0.1 ETH** (testnet)

#### Faucet #3: Coinbase Wallet Faucet
1. Go to [https://portal.cdp.coinbase.com/products/faucet](https://portal.cdp.coinbase.com/products/faucet)
2. Sign in with Coinbase account (or create free account)
3. Select "Base Sepolia"
4. Paste wallet address
5. Receive testnet ETH

#### Faucet #4: Base Official Faucet
1. Go to [https://docs.base.org/tools/network-faucets](https://docs.base.org/tools/network-faucets)
2. Follow instructions for Sepolia faucets
3. May require social verification (Twitter)

**Pro Tip:** Use multiple faucets to get more testnet ETH if needed!

---

### Step 4: Verify You Received Testnet ETH

1. **Check MetaMask Balance**
   - Open MetaMask
   - Ensure you're on "Base Sepolia Testnet"
   - You should see balance like "0.05 ETH"

2. **Check on Block Explorer**
   - Go to [https://sepolia.basescan.org](https://sepolia.basescan.org)
   - Paste your wallet address in search
   - View your balance and transactions

3. **You're Ready!**
   - If you see ETH balance, you can now deploy contracts
   - Each deployment uses ~0.0001-0.001 ETH
   - 0.05 ETH = 50-500 deployments (plenty for testing)

---

### Step 5: Get FREE Testnet USDC (Optional - for Payment Testing)

**If you want to test USDC payments:**

#### Method 1: Circle Testnet Faucet
1. Go to [https://faucet.circle.com](https://faucet.circle.com)
2. Select "Base Sepolia"
3. Paste your wallet address
4. Receive testnet USDC

#### Method 2: Use a DEX (Swap testnet ETH → USDC)
1. Go to [https://app.uniswap.org](https://app.uniswap.org)
2. Connect wallet (MetaMask on Base Sepolia)
3. Swap small amount of ETH for USDC testnet token
4. USDC contract on Base Sepolia: `0x036CbD53842c5426634e7929541eC2318f3dCF7e`

---

### Step 6: Export Private Key for Contract Deployment

**⚠️ WARNING: Only for TESTNET wallet! Never share mainnet private keys!**

1. **Open MetaMask**
2. Click three dots (⋮) → Account details
3. Click "Show private key"
4. Enter your MetaMask password
5. Click to reveal private key
6. **Copy the private key** (starts with `0x`)

7. **Create contracts/.env file:**
```bash
# In your project: contracts/.env
PRIVATE_KEY=0xYourPrivateKeyHere
DEPLOYER_ADDRESS=0xYourWalletAddressHere
BASE_SEPOLIA_RPC_URL=https://sepolia.base.org
BASESCAN_API_KEY=XXXXX  # Get from basescan.org (optional for verification)
```

8. **Ensure .gitignore includes contracts/.env**
```bash
# Check that contracts/.gitignore has:
.env
.env.local
```

---

### Step 7: Test Your Setup

**Run this command to verify everything works:**

```bash
# Navigate to contracts directory
cd contracts

# Check your testnet balance
cast balance $DEPLOYER_ADDRESS --rpc-url $BASE_SEPOLIA_RPC_URL

# Should show: 50000000000000000 (0.05 ETH in wei)
```

**If you see a balance, you're ready to deploy!** 🎉

---

### 💰 MAINNET DEPLOYMENT (ONLY WHEN READY FOR PRODUCTION)

**⚠️ DO NOT DO THIS YET - Only after 6-8 weeks of testing on testnet!**

### When You're Ready for Production:

#### Step 1: Create Separate Mainnet Wallet (Security!)
1. Create a **NEW MetaMask wallet** (separate from testnet)
2. This is your production deployment wallet
3. **NEVER share this private key**

#### Step 2: Add Base Mainnet Network
```
Network Name: Base Mainnet
RPC URL: https://mainnet.base.org
Chain ID: 8453
Currency Symbol: ETH
Block Explorer: https://basescan.org
```

#### Step 3: Fund Mainnet Wallet

**Option A: Bridge from Ethereum**
1. Go to [https://bridge.base.org](https://bridge.base.org)
2. Connect wallet
3. Bridge 0.01 ETH from Ethereum mainnet to Base
4. Cost: ~$30-50 + bridge gas fee

**Option B: Buy on Coinbase & Withdraw to Base**
1. Buy $50 worth of ETH on Coinbase
2. Withdraw → Select "Base" network
3. Paste your wallet address
4. Cheaper than bridging!

**Option C: Use On-Ramp (Credit Card)**
1. Go to [https://pay.coinbase.com](https://pay.coinbase.com)
2. Buy ETH directly on Base
3. Credit card → Base wallet
4. Easiest but highest fees

#### Step 4: Deploy to Mainnet
```bash
# Update contracts/.env with mainnet details
BASE_RPC_URL=https://mainnet.base.org
# Or use Alchemy: https://base-mainnet.g.alchemy.com/v2/YOUR_API_KEY

# Deploy (costs real money!)
forge script script/Deploy.s.sol \
  --rpc-url $BASE_RPC_URL \
  --broadcast \
  --verify
```

**Cost: ~$20-40 for all 4 contracts**

---

### Environment Variables Summary

```env
# contracts/.env (TESTNET - for Phases 1-6)
PRIVATE_KEY=0xYourTestnetPrivateKey
DEPLOYER_ADDRESS=0xYourTestnetWalletAddress
BASE_SEPOLIA_RPC_URL=https://sepolia.base.org
BASESCAN_API_KEY=XXXXX

# contracts/.env.production (MAINNET - for Phase 8 only)
PRIVATE_KEY=0xYourMainnetPrivateKey  # NEVER commit to Git!
DEPLOYER_ADDRESS=0xYourMainnetWalletAddress
BASE_RPC_URL=https://base-mainnet.g.alchemy.com/v2/YOUR_API_KEY
BASESCAN_API_KEY=XXXXX
```

---

### Security Checklist

**For Testnet (Safe):**
- ✅ Can share wallet address publicly
- ✅ Can share private key in team (it's worthless)
- ✅ Test aggressively - nothing to lose
- ⚠️ Still add .env to .gitignore (good practice)

**For Mainnet (CRITICAL):**
- ❌ **NEVER share private key**
- ❌ **NEVER commit .env to Git**
- ❌ **NEVER store in cloud/Notion/Slack**
- ✅ Use hardware wallet (Ledger) for large amounts
- ✅ Use separate wallet for deployment vs operations
- ✅ Enable 2FA on exchanges
- ✅ Test with small amounts first

---

### Cost Summary

| Stage | ETH Needed | USD Cost | Notes |
|-------|-----------|----------|-------|
| **Testnet Setup** | 0.05-0.1 testnet ETH | **$0.00** | Free from faucets |
| **Testnet Testing (Weeks 1-6)** | Use faucet ETH | **$0.00** | Unlimited free testing |
| **Mainnet Deployment (Week 7+)** | 0.01-0.02 real ETH | **~$40-50** | One-time cost for 4 contracts |
| **Ongoing Operations** | 0.0001 ETH per tx | **~$0.001-0.01** | Per transaction (can sponsor with Paymaster) |

---

### 🎉 Ready to Deploy Your First Test Contract?

Once you have:
- ✅ MetaMask installed
- ✅ Base Sepolia network added
- ✅ Testnet ETH in wallet (from faucets)
- ✅ Private key exported to contracts/.env

**Run this:**
```bash
cd contracts
forge script script/Deploy.s.sol --rpc-url $BASE_SEPOLIA_RPC_URL --broadcast

# You should see:
# ✅ OwnershipMaster deployed to: 0x...
# ✅ MixtapeEditions deployed to: 0x...
# Total cost: $0.00 (testnet is free!)
```

**Congratulations! You just deployed your first smart contracts!** 🚀

Now you can test NFT minting, transfers, and all features without spending a cent.

---

## 🎯 VIRTUALS PROTOCOL (PHASE 3 - DELAYED)

### What it's for:
- ACP (Agentic Commerce Protocol) integration
- 76x revenue multiplier system
- Agent-to-agent marketplace incentives

### Setup Steps:
1. Contact Virtuals team for integration docs
2. Request sandbox/testnet access
3. Get API credentials

### Environment Variables:
```env
# Backend - apps/api/.env
VIRTUALS_API_KEY=XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
VIRTUALS_ACP_CONTRACT_ADDRESS=0xXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
VIRTUALS_POOL_ADDRESS=0xXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
```

### Cost: TBD (custom integration pricing)

### Note: **This can be added later (Phase 3)** - Not blocking for MVP

---

## 📝 ENVIRONMENT FILES SUMMARY

### Frontend (apps/web/.env.local)
```env
# Firebase
NEXT_PUBLIC_FIREBASE_API_KEY=
NEXT_PUBLIC_FIREBASE_AUTH_DOMAIN=
NEXT_PUBLIC_FIREBASE_PROJECT_ID=
NEXT_PUBLIC_FIREBASE_STORAGE_BUCKET=
NEXT_PUBLIC_FIREBASE_MESSAGING_SENDER_ID=
NEXT_PUBLIC_FIREBASE_APP_ID=
NEXT_PUBLIC_FIREBASE_MEASUREMENT_ID=

# APIs & Services
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000/v1
NEXT_PUBLIC_YOUTUBE_API_KEY=
NEXT_PUBLIC_RAPIDAPI_KEY=
NEXT_PUBLIC_GEMINI_API_KEY=
NEXT_PUBLIC_ONCHAINKIT_API_KEY=
NEXT_PUBLIC_LASTFM_API_KEY=
NEXT_PUBLIC_DISCOGS_CONSUMER_KEY=
NEXT_PUBLIC_DISCOGS_CONSUMER_SECRET=

# Blockchain
NEXT_PUBLIC_BASE_RPC_URL=
NEXT_PUBLIC_BASE_SEPOLIA_RPC_URL=
NEXT_PUBLIC_WALLETCONNECT_PROJECT_ID=

# Payments
NEXT_PUBLIC_STRIPE_PUBLISHABLE_KEY=
STRIPE_SECRET_KEY=
RESEND_API_KEY=

# Security & Internal
APP_ORIGIN_ALLOWLIST=
PLEDGE_DISCOUNT_TOKEN=
IMAGE_FETCH_HOST_ALLOWLIST=
IMAGE_UPLOAD_API_KEY=
SHORTENER_API_KEY=
ADMIN_EMAILS=

# IPFS
PINATA_API_KEY=
PINATA_SECRET_API_KEY=
PINATA_JWT=
```

### Backend (apps/api/.env)
```env
# Firebase
FIREBASE_PROJECT_ID=
GOOGLE_APPLICATION_CREDENTIALS=

# Blockchain
BASE_RPC_URL=
NFC_SECRET_SALT=

# SIWE
SIWE_DOMAIN=
SIWE_URI=
SIWE_CHAIN_ID=8453

# Payments & Commerce
COINBASE_COMMERCE_API_KEY=
X402_SHARED_SECRET=
STRATEGY_MIN_PRICE_USD=0.50

# Optional (Phase 3)
VIRTUALS_API_KEY=
VIRTUALS_ACP_CONTRACT_ADDRESS=
```

### Contracts (contracts/.env) - LOCAL ONLY
```env
PRIVATE_KEY=
DEPLOYER_ADDRESS=
BASE_RPC_URL=
BASE_SEPOLIA_RPC_URL=
BASESCAN_API_KEY=
```

---

## 💰 ESTIMATED MONTHLY COSTS

### Minimal MVP (Testing Phase)
- Firebase (Free tier): **$0**
- YouTube API (Free tier): **$0**
- Gemini AI (Free tier): **$0**
- Alchemy RPC (Free tier): **$0**
- Resend (Free tier): **$0**
- Pinata (Free tier): **$0**
- **Total: $0/month**

### Production (Low Traffic)
- Firebase (Blaze): **~$25/month**
- Alchemy RPC: **~$49/month**
- Resend: **$20/month**
- Pinata: **$20/month**
- Coinbase Commerce: **1% per transaction**
- Stripe: **2.9% + $0.30 per transaction**
- Hosting (Vercel/Railway): **~$40/month**
- **Total: ~$154/month + transaction fees**

### Production (Medium Traffic)
- Firebase: **~$100/month**
- Alchemy: **~$100/month**
- Resend: **$50/month**
- Pinata: **$50/month**
- Hosting: **~$100/month**
- **Total: ~$400/month + transaction fees**

### One-Time Costs
- Apple Developer Program: **$99/year** (optional)
- Smart Contract Deployment: **~$50** (one-time)
- Domain Names: **~$30/year**

---

## 🚀 SETUP PRIORITY ORDER

### Phase 1 (Immediate - MVP)
1. **Firebase** ✅ Essential
2. **Google Cloud / YouTube API** ✅ Essential
3. **Google Gemini AI** ✅ Essential
4. **Stripe** ✅ Essential (for physical sales)
5. **Resend** ✅ Essential (for emails)
6. **Alchemy/Base RPC** ✅ Essential (for Web3)

### Phase 2 (Week 2-3)
7. **Coinbase Developer Platform** - For OnchainKit & Commerce
8. **Pinata/IPFS** - For NFT metadata
9. **URL Shortener** - For branded links

### Phase 3 (Optional)
10. **RapidAPI Spotify** - For Spotify import
11. **Last.fm** - For listening history
12. **Discogs** - For catalog import

### Phase 4 (Future)
13. **Apple Music** - If budget allows
14. **Virtuals Protocol** - For ACP integration

---

## 🛡️ SECURITY BEST PRACTICES

1. **Never commit API keys to Git**
   - Add all `.env*` files to `.gitignore`
   - Use `.env.example` as template

2. **Use different keys for dev/staging/prod**
   - Separate Firebase projects
   - Separate Stripe accounts (test vs live)

3. **Rotate keys regularly**
   - Quarterly rotation for critical services
   - Immediate rotation if compromised

4. **Restrict API keys**
   - YouTube API: Restrict to your domain
   - Firebase: Set up App Check
   - Stripe: Restrict to production domain

5. **Use environment-specific configs**
   - Vercel: Set env vars in project settings
   - Railway: Set env vars in deployment settings

6. **Monitor usage**
   - Set up billing alerts (Firebase, Stripe, Alchemy)
   - Track API quota usage
   - Log suspicious activity

---

## 📞 SUPPORT & HELP

### If you get stuck:

**Firebase Issues:**
- [Firebase Console](https://console.firebase.google.com)
- [Firebase Support](https://firebase.google.com/support)
- StackOverflow tag: `firebase`

**Base/OnchainKit Issues:**
- [Base Discord](https://discord.gg/buildonbase)
- [OnchainKit Docs](https://onchainkit.xyz)
- [Base Support](https://docs.base.org)

**Stripe Issues:**
- [Stripe Dashboard](https://dashboard.stripe.com)
- [Stripe Support](https://support.stripe.com)
- [Stripe Discord](https://discord.gg/stripe)

**General Web3:**
- [Base Discord](https://discord.gg/buildonbase)
- [Coinbase Developer Discord](https://discord.gg/cdp)
- [Ethereum Stack Exchange](https://ethereum.stackexchange.com)

---

## ✅ VERIFICATION CHECKLIST

Before deploying to production, verify:

- [ ] All required API keys added to Vercel/Railway env vars
- [ ] Firebase security rules updated and tested
- [ ] Stripe webhook endpoint configured and verified
- [ ] Smart contracts deployed to Base mainnet
- [ ] IPFS/Pinata uploads working
- [ ] Email templates tested (Resend)
- [ ] OnchainKit API key working (wallet connect, Basenames)
- [ ] Rate limiting configured
- [ ] Error monitoring set up (Sentry)
- [ ] Backup strategy in place (Firestore exports)
- [ ] Domain names pointed to correct servers
- [ ] SSL certificates active
- [ ] CORS configured for production domains

---

**Last Updated:** 2026-03-02
**Questions?** Check the INTEGRATION_PLAN.md or reach out to the team
**Status:** Ready for setup - Follow priority order above

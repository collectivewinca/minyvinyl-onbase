from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from miny_vault.config import settings
from miny_vault.routers import agents, auth, health, mixtapes, nfc, onchain, policies, spending, strategies, wallets

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="MINY Agent Vault API with policy controls, strategy paywall, and Base helper endpoints.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, prefix=settings.api_prefix)
app.include_router(wallets.router, prefix=settings.api_prefix)
app.include_router(policies.router, prefix=settings.api_prefix)
app.include_router(agents.router, prefix=settings.api_prefix)
app.include_router(spending.router, prefix=settings.api_prefix)
app.include_router(strategies.router, prefix=settings.api_prefix)
app.include_router(nfc.router, prefix=settings.api_prefix)
app.include_router(onchain.router, prefix=settings.api_prefix)
app.include_router(mixtapes.router, prefix=settings.api_prefix)
app.include_router(auth.router, prefix=settings.api_prefix)

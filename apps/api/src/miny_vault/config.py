from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(populate_by_name=True)

    app_name: str = "MINY Agent Vault API"
    api_prefix: str = "/v1"
    nfc_secret_salt: str = Field(default="replace-me-in-production", alias="NFC_SECRET_SALT")
    siwe_domain: str = Field(default="localhost", alias="SIWE_DOMAIN")
    siwe_uri: str = Field(default="http://localhost:3000", alias="SIWE_URI")
    siwe_chain_id: int = Field(default=8453, alias="SIWE_CHAIN_ID")
    x402_shared_secret: str = Field(default="replace-me", alias="X402_SHARED_SECRET")
    x402_proof_ttl_seconds: int = Field(default=900, alias="X402_PROOF_TTL_SECONDS")
    strategy_min_price_usd: str = Field(default="5.00", alias="STRATEGY_MIN_PRICE_USD")
    coinbase_commerce_api_key: str = Field(default="", alias="COINBASE_COMMERCE_API_KEY")
    coinbase_commerce_api_base: str = Field(
        default="https://api.commerce.coinbase.com",
        alias="COINBASE_COMMERCE_API_BASE",
    )


settings = Settings()

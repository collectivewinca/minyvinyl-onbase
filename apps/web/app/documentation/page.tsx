export default function DocumentationPage() {
  return (
    <main>
      <h1>Documentation</h1>
      <div className="card">
        <h2>Local API</h2>
        <p>
          Start with <code>python -m uvicorn miny_vault.main:app --reload --port 8000 --app-dir apps/api/src</code>
        </p>
        <p>
          Visit <code>http://localhost:8000/docs</code> for OpenAPI docs.
        </p>
      </div>
      <div className="card">
        <h2>Explorer Lifecycle</h2>
        <p>Wallets -&gt; Policy -&gt; Agents -&gt; Spending -&gt; Strategies</p>
      </div>
      <div className="card">
        <h2>Creator + Web3 Utilities</h2>
        <p>
          Use <code>/create</code> for Minyfy-style mixtape creation and <code>/web3</code> for nonce auth, NFC hash,
          and counterfactual account checks.
        </p>
      </div>
    </main>
  );
}

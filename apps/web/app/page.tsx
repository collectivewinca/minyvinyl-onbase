export default function HomePage() {
  return (
    <main>
      <h1>MINY Agent Vault</h1>
      <p>
        AI-native treasury infrastructure for artists, agents, and campaigns. Build phygital music experiences with
        policy-controlled spending, strategy intelligence, and Base-native identity.
      </p>
      <section className="card">
        <h2>What is live in this repo</h2>
        <ul>
          <li>FastAPI policy and spending engine</li>
          <li>Explorer flow across wallets, policy, agents, spending, and strategies</li>
          <li>NFC card hash and counterfactual account derivation helpers</li>
          <li>Foundry contracts for masters and mixtape editions</li>
        </ul>
      </section>
    </main>
  );
}

"use client";

import { FormEvent, useState } from "react";
import { signInAnonymously } from "firebase/auth";

import { api } from "../../lib/api";
import { firebaseAuth } from "../../lib/firebaseClient";

type Wallet = {
  wallet_id: string;
  name: string;
  wallet_type: "artist" | "agent" | "campaign";
  fiat_available: string;
  fiat_reserved: string;
  onchain_usdc: string;
};

type Agent = { agent_id: string; wallet_id: string; name: string; api_key: string };

type Spend = {
  spend_id: string;
  wallet_id: string;
  category: string;
  merchant: string;
  amount: string;
  status: string;
};

type FirebaseSession = {
  token: string;
  uid: string;
};

export default function ExplorerPage() {
  const [wallet, setWallet] = useState<Wallet | null>(null);
  const [agent, setAgent] = useState<Agent | null>(null);
  const [spends, setSpends] = useState<Spend[]>([]);
  const [strategyResult, setStrategyResult] = useState<string>("");
  const [x402Proof, setX402Proof] = useState<string>("");
  const [firebaseUid, setFirebaseUid] = useState<string>("");
  const [firebaseSessionToken, setFirebaseSessionToken] = useState<string>("");
  const [error, setError] = useState<string>("");

  function sessionHeaders(): Record<string, string> {
    if (!firebaseSessionToken) {
      throw new Error("Create Firebase Session first");
    }
    return { "x-miny-session": firebaseSessionToken };
  }

  async function createFirebaseSession() {
    setError("");
    try {
      const authUser = await signInAnonymously(firebaseAuth);
      const idToken = await authUser.user.getIdToken(true);
      const session = await api<FirebaseSession>("/auth/firebase-session", {
        method: "POST",
        body: JSON.stringify({ id_token: idToken }),
      });
      setFirebaseUid(session.uid);
      setFirebaseSessionToken(session.token);
    } catch (err) {
      setError((err as Error).message);
    }
  }

  async function createWallet(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    setError("");
    const form = new FormData(e.currentTarget);
    try {
      const created = await api<Wallet>("/wallets", {
        method: "POST",
        headers: sessionHeaders(),
        body: JSON.stringify({
          name: form.get("name"),
          wallet_type: form.get("wallet_type"),
        }),
      });
      setWallet(created);
    } catch (err) {
      setError((err as Error).message);
    }
  }

  async function fundWallet() {
    if (!wallet) return;
    setError("");
    try {
      const funded = await api<Wallet>(`/wallets/${wallet.wallet_id}/fund`, {
        method: "POST",
        headers: sessionHeaders(),
        body: JSON.stringify({ amount: 1000 }),
      });
      setWallet(funded);
    } catch (err) {
      setError((err as Error).message);
    }
  }

  async function setPolicy() {
    if (!wallet) return;
    setError("");
    try {
      await api(`/policies/${wallet.wallet_id}`, {
        method: "PUT",
        headers: sessionHeaders(),
        body: JSON.stringify({
          daily_spend_cap: 500,
          per_tx_limit: 150,
          category_allowlist: ["marketing", "playlist", "pr", "social_media"],
          approval_threshold: 75,
        }),
      });
    } catch (err) {
      setError((err as Error).message);
    }
  }

  async function registerAgent() {
    if (!wallet) return;
    setError("");
    try {
      const created = await api<Agent>("/agents", {
        method: "POST",
        headers: sessionHeaders(),
        body: JSON.stringify({ wallet_id: wallet.wallet_id, name: "Campaign Agent" }),
      });
      setAgent(created);
    } catch (err) {
      setError((err as Error).message);
    }
  }

  async function proposeSpend() {
    if (!wallet || !agent) return;
    setError("");
    try {
      const spend = await api<Spend>("/spending/propose", {
        method: "POST",
        headers: { ...sessionHeaders(), "x-agent-api-key": agent.api_key },
        body: JSON.stringify({
          wallet_id: wallet.wallet_id,
          category: "marketing",
          merchant: "Indie Playlist Placement",
          amount: 100,
        }),
      });
      setSpends((prev: Spend[]) => [spend, ...prev]);
    } catch (err) {
      setError((err as Error).message);
    }
  }

  async function loadSpends() {
    try {
      setSpends(await api<Spend[]>("/spending", { headers: sessionHeaders() }));
    } catch (err) {
      setError((err as Error).message);
    }
  }

  async function unlockStrategy() {
    setError("");
    try {
      const headers: Record<string, string> = {};
      if (agent?.api_key) {
        headers["x-agent-api-key"] = agent.api_key;
      }
      if (x402Proof) {
        headers["x-x402-proof"] = x402Proof;
      }
      const detail = await api<{ details: string }>("/strategies/strat_01", {
        headers,
      });
      setStrategyResult(detail.details);
    } catch (err) {
      setError((err as Error).message);
    }
  }

  return (
    <main>
      <h1>Explorer</h1>
      <p>Walk through the full lifecycle left to right. API base URL is controlled by `NEXT_PUBLIC_API_BASE_URL`.</p>
      {error ? <div className="card">Error: {error}</div> : null}

      <section className="card">
        <h2>0) Firebase Session</h2>
        <button className="button" onClick={createFirebaseSession} type="button">
          Create Firebase Session
        </button>
        {firebaseUid ? <p>Firebase UID: {firebaseUid}</p> : null}
        {firebaseSessionToken ? <p>API Session: <code>{firebaseSessionToken}</code></p> : null}
      </section>

      <section className="card">
        <h2>1) Wallets</h2>
        {!firebaseSessionToken ? <p>Create session first to unlock wallet operations.</p> : null}
        <form onSubmit={createWallet}>
          <label>
            Name
            <input className="input" name="name" defaultValue="MINY Artist Wallet" />
          </label>
          <label>
            Type
            <select className="input" name="wallet_type" defaultValue="artist">
              <option value="artist">artist</option>
              <option value="agent">agent</option>
              <option value="campaign">campaign</option>
            </select>
          </label>
          <button className="button" type="submit">
            Create Wallet
          </button>
        </form>
        {wallet ? (
          <div>
            <p>
              <strong>{wallet.wallet_id}</strong> - ${wallet.fiat_available} available
            </p>
            <button className="button" onClick={fundWallet} type="button">
              Fund +$1000
            </button>
          </div>
        ) : null}
      </section>

      <section className="card">
        <h2>2) Policy</h2>
        <button className="button" onClick={setPolicy} type="button" disabled={!wallet}>
          Set Default Policy
        </button>
      </section>

      <section className="card">
        <h2>3) Agents</h2>
        <button className="button" onClick={registerAgent} type="button" disabled={!wallet}>
          Register Agent
        </button>
        {agent ? (
          <p>
            API key (shown once): <code>{agent.api_key}</code>
          </p>
        ) : null}
      </section>

      <section className="card">
        <h2>4) Spending</h2>
        <button className="button" onClick={proposeSpend} type="button" disabled={!agent}>
          Propose $100 Marketing Spend
        </button>
        <button className="button" style={{ marginLeft: 8 }} onClick={loadSpends} type="button">
          Refresh Audit Trail
        </button>
        <ul>
          {spends.map((spend) => (
            <li key={spend.spend_id}>
              {spend.spend_id} - {spend.category} - ${spend.amount} - {spend.status}
            </li>
          ))}
        </ul>
      </section>

      <section className="card">
        <h2>5) Strategies</h2>
        <label>
          x402 Proof (optional)
          <input className="input" value={x402Proof} onChange={(e) => setX402Proof(e.target.value)} placeholder="hmac:ts:sig or cb:charge_id" />
        </label>
        <button className="button" onClick={unlockStrategy} type="button" disabled={!agent && !x402Proof}>
          Unlock Strategy Detail
        </button>
        {strategyResult ? <p>{strategyResult}</p> : null}
      </section>
    </main>
  );
}

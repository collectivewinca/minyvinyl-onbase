"use client";

import { ChangeEvent, useState } from "react";
import { signInAnonymously } from "firebase/auth";
import { Address, Avatar, Identity, Name } from "@coinbase/onchainkit/identity";
import { ConnectWallet, Wallet, WalletDropdown, WalletDropdownDisconnect } from "@coinbase/onchainkit/wallet";
import { base } from "viem/chains";
import { useAccount } from "wagmi";

import { api } from "../../lib/api";
import { firebaseAuth } from "../../lib/firebaseClient";

type NonceResponse = { address: string; nonce: string; message: string };
type VerifyResponse = { token: string; address: string };
type NfcHashResponse = { uid: string; card_hash: string };
type CounterfactualResponse = { card_hash: string; chain_id: number; predicted_account: string };
type FirebaseSessionResponse = { token: string; uid: string };
type EthereumProvider = { request: (args: { method: string; params?: unknown[] }) => Promise<unknown> };

function getEthereumProvider(): EthereumProvider | null {
  const maybeWindow = window as unknown as { ethereum?: EthereumProvider };
  return maybeWindow.ethereum ?? null;
}

export default function Web3Page() {
  const account = useAccount();
  const [address, setAddress] = useState("");
  const [nonce, setNonce] = useState("");
  const [signature, setSignature] = useState("");
  const [message, setMessage] = useState("");
  const [sessionToken, setSessionToken] = useState("");
  const [firebaseUid, setFirebaseUid] = useState("");
  const [firebaseSessionToken, setFirebaseSessionToken] = useState("");
  const [uid, setUid] = useState("04A224B19F4480");
  const [cardHash, setCardHash] = useState("");
  const [counterfactual, setCounterfactual] = useState("");
  const [error, setError] = useState("");

  async function connectInjectedWallet() {
    setError("");
    try {
      const ethereum = getEthereumProvider();
      if (!ethereum) {
        throw new Error("No injected wallet found. Install Coinbase Wallet or MetaMask.");
      }
      const accounts = (await ethereum.request({ method: "eth_requestAccounts" })) as string[];
      if (!accounts.length) {
        throw new Error("Wallet returned no accounts");
      }
      setAddress(accounts[0]);
    } catch (err) {
      setError((err as Error).message);
    }
  }

  async function requestNonce() {
    setError("");
    try {
      const response = await api<NonceResponse>(`/auth/nonce/${address}`);
      setNonce(response.nonce);
      setMessage(response.message);
    } catch (err) {
      setError((err as Error).message);
    }
  }

  async function verifyDemoSignature() {
    setError("");
    try {
      const response = await api<VerifyResponse>("/auth/verify", {
        method: "POST",
        body: JSON.stringify({ address, nonce, signature }),
      });
      setSessionToken(response.token);
    } catch (err) {
      setError((err as Error).message);
    }
  }

  async function signMessageWithWallet() {
    setError("");
    try {
      if (!message) {
        throw new Error("Request nonce first");
      }
      if (!address) {
        throw new Error("Connect wallet first");
      }
      const ethereum = getEthereumProvider();
      if (!ethereum) {
        throw new Error("No injected wallet found");
      }
      const signed = (await ethereum.request({ method: "personal_sign", params: [message, address] })) as string;
      setSignature(signed);
    } catch (err) {
      setError((err as Error).message);
    }
  }

  async function deriveCardHash() {
    setError("");
    try {
      const response = await api<NfcHashResponse>("/nfc/card-hash", {
        method: "POST",
        body: JSON.stringify({ uid }),
      });
      setCardHash(response.card_hash);
    } catch (err) {
      setError((err as Error).message);
    }
  }

  async function createFirebaseSession() {
    setError("");
    try {
      const authUser = await signInAnonymously(firebaseAuth);
      const idToken = await authUser.user.getIdToken(true);
      const session = await api<FirebaseSessionResponse>("/auth/firebase-session", {
        method: "POST",
        body: JSON.stringify({ id_token: idToken }),
      });
      setFirebaseUid(session.uid);
      setFirebaseSessionToken(session.token);
    } catch (err) {
      setError((err as Error).message);
    }
  }

  async function deriveCounterfactual() {
    if (!cardHash) return;
    setError("");
    try {
      const response = await api<CounterfactualResponse>("/onchain/counterfactual", {
        method: "POST",
        body: JSON.stringify({ card_hash: cardHash }),
      });
      setCounterfactual(response.predicted_account);
    } catch (err) {
      setError((err as Error).message);
    }
  }

  return (
    <main>
      <h1>Web3 Blueprint Utilities</h1>
      <p>Developer utilities for Base auth handshake, NFC hashing, and deterministic account derivation.</p>

      <section className="card">
        <h2>OnchainKit Wallet + Basenames</h2>
        <Wallet>
          <ConnectWallet className="button">Connect Smart Wallet</ConnectWallet>
          <WalletDropdown>
            <WalletDropdownDisconnect />
          </WalletDropdown>
        </Wallet>
        {account.address ? (
          <Identity address={account.address} chain={base} className="identity">
            <Avatar />
            <Name />
            <Address />
          </Identity>
        ) : null}
      </section>

      <section className="card">
        <h2>Sign in with Base (SIWE end-to-end)</h2>
        <button className="button" type="button" onClick={connectInjectedWallet}>
          Connect Wallet
        </button>
        <label>
          Wallet Address
          <input className="input" value={address} onChange={(e: ChangeEvent<HTMLInputElement>) => setAddress(e.target.value)} />
        </label>
        <button className="button" type="button" onClick={requestNonce}>
          Request Nonce
        </button>
        {nonce ? <p>Nonce: <code>{nonce}</code></p> : null}
        {message ? <p>Message to sign: <code>{message}</code></p> : null}

        <button className="button" type="button" onClick={signMessageWithWallet} disabled={!message || !address}>
          Sign Message with Wallet
        </button>

        <label>
          Signature
          <input className="input" value={signature} onChange={(e: ChangeEvent<HTMLInputElement>) => setSignature(e.target.value)} placeholder="0x..." />
        </label>
        <button className="button" type="button" onClick={verifyDemoSignature} disabled={!nonce}>
          Verify Session
        </button>
        {sessionToken ? <p>Session Token: <code>{sessionToken}</code></p> : null}
      </section>

      <section className="card">
        <h2>Firebase Auth Bridge</h2>
        <p>Create anonymous Firebase auth, then exchange Firebase ID token for API session.</p>
        <button className="button" type="button" onClick={createFirebaseSession}>
          Create Firebase Session
        </button>
        {firebaseUid ? <p>Firebase UID: <code>{firebaseUid}</code></p> : null}
        {firebaseSessionToken ? <p>API Session: <code>{firebaseSessionToken}</code></p> : null}
      </section>

      <section className="card">
        <h2>NFC to Counterfactual Address</h2>
        <label>
          NTAG UID
          <input className="input" value={uid} onChange={(e: ChangeEvent<HTMLInputElement>) => setUid(e.target.value)} />
        </label>
        <button className="button" type="button" onClick={deriveCardHash}>
          Derive cardHash
        </button>
        {cardHash ? <p>cardHash: <code>{cardHash}</code></p> : null}

        <button className="button" type="button" onClick={deriveCounterfactual} disabled={!cardHash}>
          Derive Base Account
        </button>
        {counterfactual ? <p>Predicted Account: <code>{counterfactual}</code></p> : null}
      </section>

      {error ? <div className="card">Error: {error}</div> : null}
    </main>
  );
}

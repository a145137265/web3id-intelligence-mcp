#!/usr/bin/env node
/**
 * web3id.xyz x402 buyer demo.
 *
 * Pays per call in USDC on Base L2, then prints the live data.
 * This is the EXACT flow an AI agent uses to consume web3id.xyz.
 *
 * Setup:
 *   npm i @x402/fetch viem
 *   export BASE_PRIVATE_KEY=0x...   # a wallet with USDC on Base
 *   node buyer-demo.mjs
 *
 * Free tier (no payment needed) — uncomment the FREE example below.
 */
import { x402Fetch } from "@x402/fetch";
import { createWalletClient, http } from "viem";
import { privateKeyToAccount } from "viem/accounts";
import { base } from "viem/chains";

const key = process.env.BASE_PRIVATE_KEY;
if (!key) {
  console.error("Set BASE_PRIVATE_KEY (a Base wallet holding USDC).");
  process.exit(1);
}
const account = privateKeyToAccount(key);
const wallet = createWalletClient({ account, chain: base, transport: http() });

const client = x402Fetch(wallet, { maxPricePerRequest: "0.05" });

const PAID = "https://web3id.xyz/crypto/top";
const FREE = "https://web3id.xyz/crypto/price?ids=bitcoin";

async function main() {
  // Free tier — no payment, instant
  const free = await fetch(FREE);
  console.log("FREE (no payment):", await free.json());

  // Paid tier — x402 handles the 402 -> sign -> settle -> 200 automatically
  const paid = await client.fetch(PAID);
  console.log("PAID (USDC on Base):", await paid.json());
}

main().catch((e) => {
  console.error("Error:", e.message);
  process.exit(1);
});

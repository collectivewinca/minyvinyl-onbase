import "./globals.css";
import Link from "next/link";
import type { ReactNode } from "react";

import { Web3Provider } from "../components/web3-provider";

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en">
      <body>
        <Web3Provider>
          <div className="shell">
            <nav className="nav">
              <Link className="chip" href="/">
                Marketing
              </Link>
              <Link className="chip" href="/blueprint">
                Blueprint
              </Link>
              <Link className="chip" href="/documentation">
                Documentation
              </Link>
              <Link className="chip" href="/slides">
                Slides
              </Link>
              <Link className="chip" href="/explorer">
                Explorer
              </Link>
              <Link className="chip" href="/create">
                Create
              </Link>
              <Link className="chip" href="/web3">
                Web3
              </Link>
            </nav>
            {children}
          </div>
        </Web3Provider>
      </body>
    </html>
  );
}

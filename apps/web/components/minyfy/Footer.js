import React from 'react';
import Link from 'next/link';
import { FaPhoneAlt, FaRedditAlien, FaLastfm } from 'react-icons/fa';
import { MdEmail } from 'react-icons/md';

function Footer() {
  return (
    <footer className="mx-4 mb-4 mt-10 rounded-3xl border border-white/10 bg-black/70 px-5 py-8 backdrop-blur-xl md:mx-6 md:mb-6 md:px-8">
      <div className="mx-auto grid max-w-7xl gap-8 md:grid-cols-[1.2fr_2fr]">
        <div>
          <img src="/Minylogo.png" className="h-16 w-auto" alt="Miny Vinyl Logo" />
          <p className="mt-4 max-w-md text-sm leading-relaxed text-white/70">
            MINYFY helps you transform playlists into memorable visual mixtapes built for sharing, gifting,
            and collecting.
          </p>
          <div className="mt-5 grid gap-2 text-sm text-white/75">
            <div className="inline-flex items-center gap-2">
              <FaPhoneAlt className="text-[var(--accent-lime)]" />
              +1 (415) 936-7377
            </div>
            <div className="inline-flex items-center gap-2">
              <MdEmail className="text-[var(--accent-orange)]" />
              hello@minyvinyl.com
            </div>
          </div>
        </div>

        <div className="grid grid-cols-2 gap-6 sm:grid-cols-4">
          <div>
            <h3 className="mb-3 text-xs font-bold uppercase tracking-[0.18em] text-white/70">Integrations</h3>
            <ul className="space-y-2 text-sm text-white/85">
              <li>
                <Link href="/lastfm" className="inline-flex items-center gap-2 hover:text-[var(--accent-lime)] transition-colors">
                  <FaLastfm /> Last.fm
                </Link>
              </li>
              <li>
                <Link href="/reddit" className="inline-flex items-center gap-2 hover:text-[var(--accent-lime)] transition-colors">
                  <FaRedditAlien /> Reddit
                </Link>
              </li>
            </ul>
          </div>

          <div>
            <h3 className="mb-3 text-xs font-bold uppercase tracking-[0.18em] text-white/70">Resources</h3>
            <ul className="space-y-2 text-sm text-white/85">
              <li>
                <a href="https://subwaymusician.xyz/" className="hover:text-[var(--accent-orange)] transition-colors">
                  Subway Musician
                </a>
              </li>
              <li>
                <a href="https://miny.minyvinyl.com" className="hover:text-[var(--accent-orange)] transition-colors">
                  Rapid Connect
                </a>
              </li>
            </ul>
          </div>

          <div>
            <h3 className="mb-3 text-xs font-bold uppercase tracking-[0.18em] text-white/70">Follow</h3>
            <ul className="space-y-2 text-sm text-white/85">
              <li>
                <a href="https://www.instagram.com/minyvinyl/" className="hover:text-[var(--accent-orange)] transition-colors">
                  Instagram
                </a>
              </li>
              <li>
                <a href="https://x.com/minyvinyl/" className="hover:text-[var(--accent-orange)] transition-colors">
                  X / Twitter
                </a>
              </li>
            </ul>
          </div>

          <div>
            <h3 className="mb-3 text-xs font-bold uppercase tracking-[0.18em] text-white/70">Legal</h3>
            <ul className="space-y-2 text-sm text-white/85">
              <li>
                <a href="#" className="hover:text-[var(--accent-lime)] transition-colors">Privacy Policy</a>
              </li>
              <li>
                <a href="#" className="hover:text-[var(--accent-lime)] transition-colors">T&C</a>
              </li>
            </ul>
          </div>
        </div>
      </div>

      <div className="mx-auto mt-8 max-w-7xl border-t border-white/10 pt-4 text-xs tracking-wide text-white/55">
        © 2026 Minyfy. All rights reserved.
      </div>
    </footer>
  );
}

export default Footer;

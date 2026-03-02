import React, { useState, useEffect } from 'react';
import { TbLogin2, TbLogin } from 'react-icons/tb';
import { useRouter } from 'next/router';
import { GoogleAuthProvider, signInWithPopup, signOut, onAuthStateChanged } from 'firebase/auth';
import { auth } from '@/firebase/config';

const navItems = [
  { label: 'Customize MINY', path: '/makeaminy' },
  { label: 'Catalog', path: '/catalog' },
  { label: 'Your Collections', path: '/collections' },
  { label: 'Crates', path: '/crates' },
];

const Header = () => {
  const [menuOpen, setMenuOpen] = useState(false);
  const [user, setUser] = useState(null);
  const router = useRouter();

  const handleLogin = async () => {
    if (!auth) return;
    const provider = new GoogleAuthProvider();
    try {
      const result = await signInWithPopup(auth, provider);
      setUser(result.user);
      localStorage.setItem('user', JSON.stringify(result.user));
    } catch (error) {
      console.error('Error during sign-in:', error);
    }
  };

  const handleLogout = async () => {
    if (!auth) return;
    try {
      await signOut(auth);
      setUser(null);
      localStorage.removeItem('user');
    } catch (error) {
      console.error('Error during sign-out:', error);
    }
  };

  useEffect(() => {
    if (!auth) return undefined;
    const unsubscribe = onAuthStateChanged(auth, (nextUser) => {
      if (nextUser) {
        setUser(nextUser);
        localStorage.setItem('user', JSON.stringify(nextUser));
      } else {
        setUser(null);
        localStorage.removeItem('user');
      }
    });

    return () => unsubscribe();
  }, []);

  useEffect(() => {
    const storedUser = localStorage.getItem('user');
    if (storedUser) {
      setUser(JSON.parse(storedUser));
    }
  }, []);

  return (
    <header className="sticky top-0 z-50 px-3 md:px-6 pt-3 md:pt-4">
      <nav className="mx-auto max-w-7xl rounded-2xl border border-white/10 bg-black/70 backdrop-blur-xl shadow-[0_12px_40px_rgba(0,0,0,0.45)]">
        <div className="flex items-center justify-between gap-3 px-4 py-3 md:px-6 md:py-4">
          <button
            type="button"
            className="flex items-center gap-3"
            onClick={() => router.push('/')}
            aria-label="Go to home"
          >
            <img src="/logo.png" alt="Miny Vinyl Logo" className="h-10 md:h-11 w-auto" />
            <span className="hidden md:block text-xs tracking-[0.35em] uppercase text-white/70">
              Sound Objects
            </span>
          </button>

          <div className="hidden lg:flex items-center gap-2">
            {navItems.map((item) => {
              const isActive = router.pathname === item.path;
              return (
                <button
                  key={item.path}
                  type="button"
                  onClick={() => router.push(item.path)}
                  className={`rounded-full px-4 py-2 text-sm font-semibold transition-all duration-300 ${
                    isActive
                      ? 'bg-[var(--accent-lime)] text-black shadow-[0_8px_18px_rgba(189,244,108,0.35)]'
                      : 'bg-white/5 text-white/85 hover:bg-white/10'
                  }`}
                >
                  {item.label}
                </button>
              );
            })}
          </div>

          <div className="flex items-center gap-2">
            {user ? (
              <button
                type="button"
                onClick={handleLogout}
                className="inline-flex items-center gap-2 rounded-full bg-white/10 px-3.5 py-2 text-sm font-semibold text-white hover:bg-white/15 transition-colors"
              >
                <TbLogin className="text-lg" />
                <span className="hidden sm:inline">Log out</span>
              </button>
            ) : (
              <button
                type="button"
                onClick={handleLogin}
                className="inline-flex items-center gap-2 rounded-full bg-[var(--accent-orange)] px-3.5 py-2 text-sm font-semibold text-black hover:brightness-105 transition-all"
              >
                <TbLogin2 className="text-lg" />
                <span className="hidden sm:inline">Log in</span>
              </button>
            )}

            <button
              type="button"
              className="lg:hidden inline-flex h-10 w-10 items-center justify-center rounded-full bg-white/10 text-white"
              aria-controls="mobile-menu"
              aria-expanded={menuOpen ? 'true' : 'false'}
              onClick={() => setMenuOpen((prev) => !prev)}
            >
              <span className="sr-only">Toggle menu</span>
              <svg className={`h-5 w-5 ${menuOpen ? 'hidden' : 'block'}`} fill="none" stroke="currentColor" strokeWidth="2" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" d="M4 6h16M4 12h16M4 18h16" />
              </svg>
              <svg className={`h-5 w-5 ${menuOpen ? 'block' : 'hidden'}`} fill="none" stroke="currentColor" strokeWidth="2" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" d="M6 18L18 6M6 6l12 12" />
              </svg>
            </button>
          </div>
        </div>

        <div id="mobile-menu" className={`lg:hidden px-4 pb-4 ${menuOpen ? 'block' : 'hidden'}`}>
          <div className="grid gap-2 rounded-xl border border-white/10 bg-black/35 p-2">
            {navItems.map((item) => (
              <button
                key={item.path}
                type="button"
                onClick={() => {
                  setMenuOpen(false);
                  router.push(item.path);
                }}
                className="rounded-lg px-3 py-2 text-left text-sm font-semibold text-white/90 hover:bg-white/10"
              >
                {item.label}
              </button>
            ))}
          </div>
        </div>
      </nav>
    </header>
  );
};

export default Header;

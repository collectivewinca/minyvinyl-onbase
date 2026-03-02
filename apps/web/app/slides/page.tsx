export default function SlidesPage() {
  const slides = [
    "1. Problem: AI needs safe money rails",
    "2. Product: Policy-controlled agent vault",
    "3. Revenue: Strategy intelligence paywall",
    "4. Phygital: NFC-linked vinyl ownership and access",
    "5. Network: Built on Base for onboarding and settlement",
  ];
  return (
    <main>
      <h1>Slide Deck</h1>
      {slides.map((slide) => (
        <div className="card" key={slide}>
          {slide}
        </div>
      ))}
    </main>
  );
}

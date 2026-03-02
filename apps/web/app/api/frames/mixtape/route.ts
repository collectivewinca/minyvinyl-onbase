import { NextResponse } from "next/server";

export async function GET() {
  const html = `
<!doctype html>
<html>
  <head>
    <meta property="og:title" content="Mint this Mixtape on Base" />
    <meta property="og:description" content="Preview a MINY mixtape and mint the edition without leaving your feed." />
    <meta property="og:image" content="https://onbase.minyvinyl.com/mixtape.png" />
    <meta property="fc:frame" content="vNext" />
    <meta property="fc:frame:image" content="https://onbase.minyvinyl.com/mixtape.png" />
    <meta property="fc:frame:button:1" content="Open Explorer" />
    <meta property="fc:frame:button:1:action" content="link" />
    <meta property="fc:frame:button:1:target" content="https://onbase.minyvinyl.com/explorer" />
    <meta property="fc:frame:button:2" content="Create Mixtape" />
    <meta property="fc:frame:button:2:action" content="link" />
    <meta property="fc:frame:button:2:target" content="https://onbase.minyvinyl.com/create" />
  </head>
  <body>MINY Frame</body>
</html>`;
  return new NextResponse(html, {
    headers: {
      "content-type": "text/html; charset=utf-8",
      "cache-control": "public, max-age=300",
    },
  });
}

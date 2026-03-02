"use client";

import { ChangeEvent, FormEvent, useMemo, useState } from "react";

import { api } from "../../lib/api";

type MixtapeTrack = {
  title: string;
  artist: string;
  source: "manual" | "youtube" | "spotify" | "apple" | "discogs" | "lastfm";
  source_url?: string;
};

type Mixtape = {
  mixtape_id: string;
  title: string;
  curator: string;
  cover_image_url?: string;
  tracks: MixtapeTrack[];
  created_at: string;
};

function parseTrackLine(line: string): MixtapeTrack | null {
  const trimmed = line.trim();
  if (!trimmed) return null;
  const parts = trimmed.split("-").map((v) => v.trim());
  if (parts.length < 2) {
    return { title: trimmed, artist: "Unknown Artist", source: "manual" };
  }
  return { title: parts[0], artist: parts.slice(1).join(" - "), source: "manual" };
}

function parseYouTubePlaylistId(url: string): string | null {
  const matched = url.match(/[?&]list=([a-zA-Z0-9_-]+)/);
  return matched?.[1] ?? null;
}

export default function CreatePage() {
  const [title, setTitle] = useState("Studio Night Blueprint");
  const [curator, setCurator] = useState("MINY Curator");
  const [coverImageUrl, setCoverImageUrl] = useState("");
  const [bulkTracks, setBulkTracks] = useState("Da Art of Storytellin' - OutKast\nFeel No Ways - Drake");
  const [youtubeUrl, setYoutubeUrl] = useState("");
  const [tracks, setTracks] = useState<MixtapeTrack[]>([]);
  const [created, setCreated] = useState<Mixtape | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const hasTracks = useMemo(() => tracks.length > 0, [tracks]);

  function importBulkTracks() {
    const mapped = bulkTracks.split("\n").map(parseTrackLine).filter(Boolean) as MixtapeTrack[];
    setTracks((prev: MixtapeTrack[]) => {
      const existing = new Set(prev.map((t) => `${t.title}|${t.artist}`.toLowerCase()));
      const additions = mapped.filter((t) => !existing.has(`${t.title}|${t.artist}`.toLowerCase()));
      return [...prev, ...additions];
    });
  }

  function importYouTubeSeed() {
    const playlistId = parseYouTubePlaylistId(youtubeUrl);
    if (!playlistId) {
      setError("Invalid YouTube playlist URL. Include a ?list=... parameter.");
      return;
    }
    setError("");
    const seededTracks: MixtapeTrack[] = [
      { title: `YouTube Track A (${playlistId.slice(0, 6)})`, artist: "Playlist Import", source: "youtube", source_url: youtubeUrl },
      { title: `YouTube Track B (${playlistId.slice(0, 6)})`, artist: "Playlist Import", source: "youtube", source_url: youtubeUrl },
    ];
    setTracks((prev: MixtapeTrack[]) => [...prev, ...seededTracks]);
  }

  function removeTrack(idx: number) {
    setTracks((prev: MixtapeTrack[]) => prev.filter((_, i) => i !== idx));
  }

  async function saveMixtape(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (!tracks.length) {
      setError("Add at least one track before saving.");
      return;
    }

    try {
      setLoading(true);
      setError("");
      const mixtape = await api<Mixtape>("/mixtapes", {
        method: "POST",
        body: JSON.stringify({
          title,
          curator,
          cover_image_url: coverImageUrl || null,
          tracks,
        }),
      });
      setCreated(mixtape);
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <main>
      <h1>Create A Miny</h1>
      <p>Integrated from existing Minyfy flow: manual tracks, YouTube import seed, and API-backed mixtape records.</p>

      <form className="card" onSubmit={saveMixtape}>
        <h2>1) Mixtape Setup</h2>
        <label>
          Mixtape Name
          <input className="input" value={title} onChange={(e: ChangeEvent<HTMLInputElement>) => setTitle(e.target.value)} />
        </label>
        <label>
          Curator Name
          <input className="input" value={curator} onChange={(e: ChangeEvent<HTMLInputElement>) => setCurator(e.target.value)} />
        </label>
        <label>
          Cover Image URL (optional)
          <input className="input" value={coverImageUrl} onChange={(e: ChangeEvent<HTMLInputElement>) => setCoverImageUrl(e.target.value)} />
        </label>

        <h2>2) Import Tracks</h2>
        <label>
          Bulk Import (Title - Artist per line)
          <textarea className="input" rows={4} value={bulkTracks} onChange={(e: ChangeEvent<HTMLTextAreaElement>) => setBulkTracks(e.target.value)} />
        </label>
        <button className="button" type="button" onClick={importBulkTracks}>
          Import Bulk Tracks
        </button>

        <label style={{ marginTop: 14, display: "block" }}>
          YouTube Playlist URL
          <input className="input" value={youtubeUrl} onChange={(e: ChangeEvent<HTMLInputElement>) => setYoutubeUrl(e.target.value)} placeholder="https://www.youtube.com/playlist?list=..." />
        </label>
        <button className="button" type="button" onClick={importYouTubeSeed}>
          Import YouTube Seed
        </button>

        <h2>3) Track List</h2>
        {hasTracks ? (
          <ul>
            {tracks.map((track, index) => (
              <li key={`${track.title}-${track.artist}-${index}`}>
                {track.title} - {track.artist} [{track.source}] {" "}
                <button type="button" onClick={() => removeTrack(index)}>
                  remove
                </button>
              </li>
            ))}
          </ul>
        ) : (
          <p>No tracks added yet.</p>
        )}

        <button className="button" type="submit" disabled={loading || !hasTracks}>
          {loading ? "Saving..." : "Save Mixtape"}
        </button>
      </form>

      {error ? <div className="card">Error: {error}</div> : null}

      {created ? (
        <section className="card">
          <h2>Saved</h2>
          <p>
            ID: <code>{created.mixtape_id}</code>
          </p>
          <p>
            {created.title} by {created.curator} with {created.tracks.length} tracks.
          </p>
        </section>
      ) : null}
    </main>
  );
}

import React, { useState } from 'react';
import { PiMusicNoteFill } from "react-icons/pi";
import axios from 'axios';

const ImportPlaylist = ({ onTracksChange }) => {
  const [playlistUrl, setPlaylistUrl] = useState('');
  const [searchQuery, setSearchQuery] = useState('');
  const [searchResults, setSearchResults] = useState([]);
  const [selectedPlaylist, setSelectedPlaylist] = useState(null);
  const [allTracks, setAllTracks] = useState([]);
  const [selectedTracks, setSelectedTracks] = useState([]);
  const [error, setError] = useState('');

  const handlePlaylistUrlChange = (event) => {
    setPlaylistUrl(event.target.value);
  };

  const handleSearchInputChange = (event) => {
    setSearchQuery(event.target.value);
  };

  const handleUrlImport = async () => {
    if (playlistUrl.trim() === '') {
      setError('Please enter a Spotify playlist URL.');
      return;
    }

    try {
      const playlistId = extractPlaylistId(playlistUrl);
      if (!playlistId) {
        setError('Invalid Spotify playlist URL.');
        return;
      }

      await handlePlaylistSelect({ id: playlistId });
    } catch (error) {
      console.error('Error importing playlist:', error);
      setError('Failed to import playlist. Please check the URL and try again.');
    }
  };

  const handleSearch = async () => {
    if (searchQuery.trim() === '') {
      setError('Please enter a playlist name to search.');
      return;
    }

    try {
      const results = await searchPlaylists(searchQuery);
      if (results.length === 0) {
        setError('No playlists found. Try a different search term.');
        return;
      }
      setSearchResults(results.slice(0, 5));
      setError('');
    } catch (error) {
      console.error('Error searching playlists:', error);
      setError('Failed to search playlists. Please try again.');
    }
  };

  const handlePlaylistSelect = async (playlist) => {
    setSelectedPlaylist(playlist);
    try {
      const tracks = await fetchPlaylistTracks(playlist.id);
      const formattedTracks = tracks.map(track => `${track.track.name} - ${track.track.artists[0].name}`);
      setAllTracks(formattedTracks);
      setSelectedTracks(formattedTracks);
      onTracksChange(formattedTracks);
      setError('');
    } catch (error) {
      console.error('Error fetching playlist:', error);
      setError('Failed to import playlist. Please try again.');
    }
  };

  const extractPlaylistId = (url) => {
    const match = url.match(/playlist\/([a-zA-Z0-9]+)/);
    return match ? match[1] : null;
  };

  const searchPlaylists = async (query) => {
    try {
      const encodedQuery = encodeURIComponent(query.trim());
      const response = await axios.get(
        `https://spotify81.p.rapidapi.com/search?q=${encodedQuery}&type=playlists&offset=0&limit=10&numberOfTopResults=10`,
        {
          headers: {
            'x-rapidapi-host': 'spotify81.p.rapidapi.com',
            'x-rapidapi-key': process.env.NEXT_PUBLIC_RAPIDAPI_KEY
          }
        }
      );

      if (!response.data || !response.data.playlists) {
        return [];
      }

      return response.data.playlists.items.map(item => ({
        id: item.data.uri.split(':').pop(),
        name: item.data.name,
        description: item.data.description,
        tracks: { total: item.data.images?.items?.[0]?.sources?.[0]?.width || 0 },
        images: item.data.images?.items?.[0]?.sources || []
      }));
    } catch (error) {
      console.error('Error in searchPlaylists:', error.response ? error.response.data : error.message);
      throw error;
    }
  };

  const fetchPlaylistTracks = async (playlistId) => {
    try {
      const response = await axios.get(
        `https://spotify81.p.rapidapi.com/playlist_tracks?id=${playlistId}&offset=0&limit=100`,
        {
          headers: {
            'x-rapidapi-host': 'spotify81.p.rapidapi.com',
            'x-rapidapi-key': process.env.NEXT_PUBLIC_RAPIDAPI_KEY
          }
        }
      );

      if (!response.data || !response.data.items) {
        return [];
      }

      return response.data.items;
    } catch (error) {
      console.error('Error fetching playlist tracks:', error);
      throw error;
    }
  };

  return (
    <div className="my-5 flex flex-col justify-start w-full">
      <h2 className="md:text-2xl text-base font-medium mb-4 font-jakarta">Import Spotify Playlist</h2>
      
      <div className="flex flex-col gap-4 mb-4">
        <div className="flex items-center">
          <input
            type="text"
            className="px-5 py-3 font-thin font-mono w-full bg-[#F4EFE6] md:text-lg text-sm text-neutral-500 rounded-l-xl"
            placeholder="Enter Spotify playlist URL..."
            value={playlistUrl}
            onChange={handlePlaylistUrlChange}
          />
          <button
            className="bg-[#A18249] px-5 py-3 rounded-r-xl md:text-lg text-sm font-medium text-white hover:opacity-80"
            onClick={handleUrlImport}
          >
            Import
          </button>
        </div>

        <div className='text-center font-bold text-2xl'>OR</div>

        <div className="flex items-center">
          <input
            type="text"
            className="px-5 py-3 font-thin font-mono w-full bg-[#F4EFE6] md:text-lg text-sm text-neutral-500 rounded-l-xl"
            placeholder="Search for a playlist..."
            value={searchQuery}
            onChange={handleSearchInputChange}
          />
          <button
            className="bg-[#A18249] px-5 py-3 rounded-r-xl md:text-lg text-sm font-medium text-white hover:opacity-80"
            onClick={handleSearch}
          >
            Search
          </button>
        </div>
      </div>
      
      {error && <p className="text-red-600 mt-2">{error}</p>}
      
      {searchResults.length > 0 && (
        <div className="mt-4">
          <h3 className="text-lg font-medium mb-2">Search Results:</h3>
          <div className="space-y-2">
            {searchResults.map((playlist) => (
              <div
                key={playlist.id}
                className="flex items-center justify-between p-3 bg-[#F4EFE6] rounded-lg cursor-pointer hover:bg-[#E8E0D5]"
                onClick={() => handlePlaylistSelect(playlist)}
              >
                <div className="flex items-center gap-3">
                  <PiMusicNoteFill className="text-[#A18249]" />
                  <span>{playlist.name}</span>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};

export default ImportPlaylist;

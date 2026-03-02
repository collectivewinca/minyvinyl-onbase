import React, { useState } from 'react';
import { GoogleGenAI } from '@google/genai';

const DEFAULT_IMAGE_PROMPTS = [
  'random party scene with vinyl record in it. square image',
  'cozy listening room with a record player and warm lighting. square image',
  'crowded house party with dancing and a spinning vinyl record. square image',
  'minimal turntable setup on a wooden desk with neon mood lighting. square image',
  'retro collage of cassettes and vinyl records with bold colors. square image',
];

const getRandomImagePrompt = () =>
  DEFAULT_IMAGE_PROMPTS[Math.floor(Math.random() * DEFAULT_IMAGE_PROMPTS.length)];

const GeminiImageGenerator = ({ apiKey }) => {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [generatedImages, setGeneratedImages] = useState([]);
  const [inputText, setInputText] = useState('');

  const generateImage = async () => {
    try {
      setLoading(true);
      setError(null);

      const ai = new GoogleGenAI({
        apiKey: apiKey || process.env.NEXT_PUBLIC_GEMINI_API_KEY,
      });

      const config = {
        responseModalities: ['IMAGE', 'TEXT'],
      };

      const model = 'gemini-2.5-flash-image';
      const prompt = inputText.trim() || getRandomImagePrompt();
      const contents = [
        {
          role: 'user',
          parts: [
            {
              text: prompt,
            },
          ],
        },
      ];

      const response = await ai.models.generateContentStream({
        model,
        config,
        contents,
      });

      const newImages = [];

      for await (const chunk of response) {
        if (!chunk.candidates || !chunk.candidates[0].content || !chunk.candidates[0].content.parts) {
          continue;
        }

        if (chunk.candidates?.[0]?.content?.parts?.[0]?.inlineData) {
          const inlineData = chunk.candidates[0].content.parts[0].inlineData;
          const imageData = `data:${inlineData.mimeType};base64,${inlineData.data}`;
          newImages.push(imageData);
        }
      }

      setGeneratedImages(newImages);
    } catch (err) {
      setError(err.message);
      console.error('Error generating image:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="p-4 space-y-4">
      <div className="space-y-2">
        <label htmlFor="prompt" className="block text-sm font-medium text-gray-700">
          Enter additional prompt text:
        </label>
        <textarea
          id="prompt"
          value={inputText}
          onChange={(e) => setInputText(e.target.value)}
          className="w-full p-2 border border-gray-300 rounded-md"
          rows={4}
        />
      </div>

      <button
        onClick={generateImage}
        disabled={loading}
        className={`px-4 py-2 text-white rounded-md ${
          loading ? 'bg-gray-400' : 'bg-blue-600 hover:bg-blue-700'
        }`}
      >
        {loading ? 'Generating...' : 'Generate Image'}
      </button>

      {error && (
        <div className="text-red-600 mt-2">
          Error: {error}
        </div>
      )}

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 mt-4">
        {generatedImages.map((imageData, index) => (
          <div key={index} className="border rounded-lg overflow-hidden">
            <img
              src={imageData}
              alt={`Generated image ${index + 1}`}
              className="w-full h-auto"
            />
          </div>
        ))}
      </div>
    </div>
  );
};

export default GeminiImageGenerator; 
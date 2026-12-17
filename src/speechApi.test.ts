import { afterEach, describe, expect, it, vi } from 'vitest';
import { synthesizeSpeech, transcribeAudio } from './speechApi';

afterEach(() => vi.restoreAllMocks());

describe('speech API', () => {
  it('sends recorded Kannada audio and language to backend transcription', async () => {
    const fetchMock = vi.spyOn(globalThis, 'fetch').mockResolvedValue(
      new Response(JSON.stringify({ transcript: 'ನೀರಿನ ಚಕ್ರ ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ?' }), {
        status: 200,
        headers: { 'Content-Type': 'application/json' },
      }),
    );
    const transcript = await transcribeAudio(new Blob(['audio']), 'Kannada');
    const [url, options] = fetchMock.mock.calls[0];
    const form = options?.body as FormData;

    expect(url).toBe('/api/speech/transcribe');
    expect(form.get('language')).toBe('Kannada');
    expect(form.get('audio')).toBeInstanceOf(File);
    expect(transcript).toContain('ನೀರಿನ ಚಕ್ರ');
  });

  it('sends English tutor text and returns generated audio', async () => {
    const audio = new Blob(['RIFF'], { type: 'audio/wav' });
    const fetchMock = vi.spyOn(globalThis, 'fetch').mockResolvedValue(
      new Response(audio, { status: 200, headers: { 'Content-Type': 'audio/wav' } }),
    );
    const result = await synthesizeSpeech('Gravity pulls objects together.', 'English');
    const [url, options] = fetchMock.mock.calls[0];

    expect(url).toBe('/api/speech/synthesize');
    expect(JSON.parse(String(options?.body))).toEqual({
      text: 'Gravity pulls objects together.',
      language: 'English',
    });
    expect(result.type).toBe('audio/wav');
  });

  it('surfaces provider errors instead of hiding them', async () => {
    vi.spyOn(globalThis, 'fetch').mockResolvedValue(
      new Response(JSON.stringify({ detail: 'Sarvam is rate-limited. Please wait a moment and retry.' }), {
        status: 429,
        headers: { 'Content-Type': 'application/json' },
      }),
    );
    await expect(transcribeAudio(new Blob(['audio']), 'Kannada'))
      .rejects.toThrow('Sarvam is rate-limited');
  });
});

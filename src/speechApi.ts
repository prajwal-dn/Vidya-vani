export type SpeechLanguage = 'Kannada' | 'English';

async function errorDetail(response: Response, service: string): Promise<string> {
  let detail = `${service} returned HTTP ${response.status}.`;
  try {
    const body = await response.json() as { detail?: string };
    if (body.detail) detail = body.detail;
  } catch {
    // Keep the HTTP status message when an error body is not JSON.
  }
  return detail;
}

export async function transcribeAudio(
  audio: Blob,
  language: SpeechLanguage,
  filename = 'question.webm',
): Promise<string> {
  const form = new FormData();
  form.append('audio', audio, filename);
  form.append('language', language);
  const response = await fetch('/api/speech/transcribe', { method: 'POST', body: form });
  if (!response.ok) throw new Error(await errorDetail(response, 'Speech recognition'));
  const result = await response.json() as { transcript?: string };
  if (!result.transcript?.trim()) throw new Error('Speech recognition returned an empty transcript.');
  return result.transcript.trim();
}

export async function synthesizeSpeech(
  text: string,
  language: SpeechLanguage,
): Promise<Blob> {
  const response = await fetch('/api/speech/synthesize', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ text, language }),
  });
  if (!response.ok) throw new Error(await errorDetail(response, 'Speech synthesis'));
  return response.blob();
}

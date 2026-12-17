import { describe, expect, it } from 'vitest';
import { prepareSpeechText, selectTeacherVoice, teacherVoiceNotice } from './speech';

function voice(name: string, lang: string): SpeechSynthesisVoice {
  return { name, lang } as SpeechSynthesisVoice;
}

describe('teacher speech voice selection', () => {
  it('removes formatting and reads mathematical operators as words', () => {
    expect(prepareSpeechText('**25 × 14 = 350**.')).toBe('25 times 14 equals 350.');
    expect(prepareSpeechText('Add 12 + 8, then divide by 4.')).toBe('Add 12 plus 8, then divide by 4.');
  });

  it('prefers a likely female voice matching the selected language', () => {
    const english = voice('Microsoft Zira', 'en-US');
    const kannada = voice('Kannada Voice', 'kn-IN');

    expect(selectTeacherVoice([english, kannada], 'Kannada')).toMatchObject({
      voice: kannada,
      localeAvailable: true,
      likelyFemale: false,
    });
    expect(selectTeacherVoice([voice('Microsoft Heera', 'kn-IN'), kannada], 'Kannada')).toMatchObject({
      voice: expect.objectContaining({ name: 'Microsoft Heera' }),
      localeAvailable: true,
      likelyFemale: true,
    });
  });

  it('prefers Indian English when available and reports missing matching voices', () => {
    const usEnglish = voice('Microsoft Zira', 'en-US');
    const indianEnglish = voice('Microsoft Heera', 'en-IN');

    expect(selectTeacherVoice([usEnglish, indianEnglish], 'English').voice).toBe(indianEnglish);
    expect(teacherVoiceNotice(selectTeacherVoice([], 'Kannada'), 'Kannada')).toContain('No Kannada speech voice');
  });

  it('explains when a matching voice is available but not identifiable as female', () => {
    const selection = selectTeacherVoice([voice('Kannada Voice', 'kn-IN')], 'Kannada');

    expect(selection.voice?.name).toBe('Kannada Voice');
    expect(teacherVoiceNotice(selection, 'Kannada')).toContain('No Kannada voice identifiable as female');
  });
});

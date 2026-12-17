export type TeacherLanguage = 'Kannada' | 'English';

export function prepareSpeechText(text: string): string {
  return text
    .replace(/```[\s\S]*?```/g, ' ')
    .replace(/\[([^\]]+)\]\([^)]+\)/g, '$1')
    .replace(/[*_~`#]/g, ' ')
    .replace(/(\d)\s*[×·]\s*(?=\d)/g, '$1 times ')
    .replace(/(\d)\s*[÷]\s*(?=\d)/g, '$1 divided by ')
    .replace(/(\d)\s*[=]\s*(?=\d)/g, '$1 equals ')
    .replace(/(\d)\s*[+]\s*(?=\d)/g, '$1 plus ')
    .replace(/(\d)\s*[−-]\s*(?=\d)/g, '$1 minus ')
    .replace(/[•|]/g, ' ')
    .replace(/\s+([,.;:!?])/g, '$1')
    .replace(/\s+/g, ' ')
    .trim();
}

export interface TeacherVoiceSelection {
  voice?: SpeechSynthesisVoice;
  localeAvailable: boolean;
  likelyFemale: boolean;
}

const FEMALE_VOICE_HINTS = /\b(female|woman|zira|heera|neerja|veena|kalpana|priya|aditi|swara|kavya|jenny|aria|samantha|susan|ava|hazel|sonia|tessa|siri)\b/i;

export function selectTeacherVoice(
  voices: readonly SpeechSynthesisVoice[],
  language: TeacherLanguage,
): TeacherVoiceSelection {
  const preferredLanguage = language === 'Kannada' ? 'kn' : 'en';
  const localizedVoices = voices
    .filter(voice => voice.lang.toLowerCase().startsWith(`${preferredLanguage}-`)
      || voice.lang.toLowerCase() === preferredLanguage)
    .sort((left, right) => {
      const preferredLocale = language === 'Kannada' ? 'kn-in' : 'en-in';
      return Number(right.lang.toLowerCase() === preferredLocale)
        - Number(left.lang.toLowerCase() === preferredLocale);
    });
  const femaleVoice = localizedVoices.find(voice => FEMALE_VOICE_HINTS.test(voice.name));
  return {
    voice: femaleVoice || localizedVoices[0],
    localeAvailable: localizedVoices.length > 0,
    likelyFemale: Boolean(femaleVoice),
  };
}

export function teacherVoiceNotice(
  selection: TeacherVoiceSelection,
  language: TeacherLanguage,
): string {
  const languageName = language === 'Kannada' ? 'Kannada' : 'English';
  if (!selection.localeAvailable) {
    return `No ${languageName} speech voice is available in this browser. Install a ${languageName} text-to-speech voice for natural narration.`;
  }
  if (!selection.likelyFemale) {
    return `No ${languageName} voice identifiable as female was found. Using the available ${languageName} voice; install a female ${languageName} voice for the requested voice.`;
  }
  return '';
}

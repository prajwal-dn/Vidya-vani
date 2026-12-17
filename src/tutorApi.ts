export interface TutorVisualStep {
  title: string;
  description: string;
  visual: 'text' | 'circle' | 'arrow' | 'flow';
}

export interface TutorHistoryMessage {
  role: 'user' | 'assistant';
  content: string;
}

export interface TutorReply {
  answer: string;
  subtitle: string | null;
  visual_steps: TutorVisualStep[];
  chalk_lesson: unknown | null;
  sources: Array<{ title: string; pages: number[] }>;
  provider: string;
  is_ai: boolean;
  configuration_message: string | null;
}

export interface TutorRequest {
  question: string;
  class_level: number;
  subject: string;
  language: 'Kannada' | 'English';
  subtitle_language: 'Kannada' | 'English' | 'None';
  preferred_name: string;
  history: TutorHistoryMessage[];
}

export async function askTutor(request: TutorRequest, attachment?: File): Promise<TutorReply> {
  let response: Response;
  if (attachment) {
    const form = new FormData();
    form.set('question', request.question);
    form.set('class_level', String(request.class_level));
    form.set('subject', request.subject);
    form.set('language', request.language);
    form.set('subtitle_language', request.subtitle_language);
    form.set('preferred_name', request.preferred_name);
    form.set('history', JSON.stringify(request.history));
    form.set('file', attachment);
    response = await fetch('/api/tutor/lesson', { method: 'POST', body: form });
  } else {
    response = await fetch('/api/tutor', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(request),
    });
  }
  if (!response.ok) {
    let detail = `Tutor service returned HTTP ${response.status}.`;
    try {
      const body = await response.json() as { detail?: string };
      if (body.detail) detail = body.detail;
    } catch {
      // Keep the HTTP status message when an error body is not JSON.
    }
    throw new Error(detail);
  }
  return response.json() as Promise<TutorReply>;
}

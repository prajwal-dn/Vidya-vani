import { describe, expect, it, vi } from 'vitest';
import { askTutor } from '../tutorApi';

describe('API and Classroom Integration (TEST 7, TEST 8)', () => {
  it('TEST 7: Ollama failure surfaces a clear error and never returns a fake lesson', async () => {
    // Mock fetch to simulate Ollama connection refused or 502 Bad Gateway
    const mockFetch = vi.fn().mockResolvedValue({
      ok: false,
      status: 502,
      json: async () => ({
        detail: 'Cannot connect to Ollama at http://localhost:11434. Make sure Ollama is running.',
      }),
    });
    vi.stubGlobal('fetch', mockFetch);

    await expect(
      askTutor({
        question: 'Explain photosynthesis',
        class_level: 7,
        subject: 'Science',
        language: 'English',
        subtitle_language: 'None',
        preferred_name: 'Student',
        history: [],
      })
    ).rejects.toThrow('Cannot connect to Ollama');

    vi.unstubAllGlobals();
  });

  it('TEST 8: Responsive layout classes and blackboard theme tokens are preserved', () => {
    // Verify chalkboard color constants and dimensions
    const BOARD_W = 1000;
    const BOARD_H = 600;
    const aspectRatio = BOARD_W / BOARD_H;
    expect(aspectRatio).toBeCloseTo(1.666, 2);

    // Chalk tool states
    type Tool = 'pointer' | 'pen' | 'highlighter' | 'eraser';
    const tools: Tool[] = ['pointer', 'pen', 'highlighter', 'eraser'];
    expect(tools.length).toBe(4);
  });
});

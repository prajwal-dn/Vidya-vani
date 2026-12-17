import { describe, it, expect, vi } from 'vitest';

vi.mock('@excalidraw/excalidraw', () => ({
  convertToExcalidrawElements: (skeletons: any[]) => skeletons.map((s, i) => ({ ...s, id: s.id || `el_${i}` })),
}));

import { generateSubjectDiagram, convertChalkClipToExcalidraw } from './excalidraw-generator';
import type { Clip } from './chalk/schema';

describe('Excalidraw Diagram Generator', () => {
  it('generates mathematics fraction diagram with elements', () => {
    const elements = generateSubjectDiagram('Fractions and Decimals', 'Mathematics');
    expect(elements).toBeDefined();
    expect(Array.isArray(elements)).toBe(true);
    expect(elements.length).toBeGreaterThan(3);
  });

  it('generates mathematics number line diagram', () => {
    const elements = generateSubjectDiagram('Integer Number Line', 'Mathematics');
    expect(elements.length).toBeGreaterThan(5);
  });

  it('generates science photosynthesis diagram with explanation text inside note boxes', () => {
    const elements = generateSubjectDiagram('Photosynthesis in Plants', 'Science');
    expect(elements.length).toBeGreaterThan(15);
    const textElements = elements.filter(el => el.type === 'text');
    expect(textElements.length).toBeGreaterThan(8);

    // Verify key notes and equations are present as visible text elements
    const allTexts = textElements.map(t => t.text).join(' ').replace(/\s+/g, ' ');
    expect(allTexts).toContain('PHOTOSYNTHESIS');
    expect(allTexts).toContain('Solar Energy Absorption');
    expect(allTexts).toContain('Water Transport');
    expect(allTexts).toContain('Gas Exchange');
    expect(allTexts).toContain('Food Production');
    expect(allTexts).toContain('Chlorophyll');
    expect(allTexts).toContain('6 CO₂');
  });

  it('generates science electric circuit diagram', () => {
    const elements = generateSubjectDiagram('Electric Circuit', 'Science');
    expect(elements.length).toBeGreaterThan(4);
  });

  it('generates social science government branches diagram', () => {
    const elements = generateSubjectDiagram('Democratic Government and Constitution', 'Social Science');
    expect(elements.length).toBeGreaterThan(3);
  });

  it('generates english sentence structure diagram', () => {
    const elements = generateSubjectDiagram('Sentence Structure and Grammar', 'English');
    expect(elements.length).toBeGreaterThan(3);
  });

  it('converts Chalk clip into Excalidraw elements', () => {
    const testClip: Clip = {
      title: 'Water Cycle',
      reply: 'Here is the water cycle explanation.',
      segments: [
        {
          narration: 'Water evaporates into clouds and precipitates as rain.',
          newBoard: true,
          elements: [
            { id: 'box1', type: 'rect', cue: 'Water evaporates', x: 100, y: 100, w: 120, h: 60, label: 'Evaporation' },
            { id: 'arr1', type: 'arrow', cue: 'into clouds', x1: 220, y1: 130, x2: 300, y2: 130, label: 'Vapor' },
            { id: 'c1', type: 'circle', cue: 'clouds', cx: 350, cy: 130, r: 40, label: 'Cloud' }
          ]
        }
      ]
    };
    const elements = convertChalkClipToExcalidraw(testClip);
    expect(elements.length).toBeGreaterThan(0);
  });
});

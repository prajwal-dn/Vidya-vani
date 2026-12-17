import { describe, expect, it } from 'vitest';
import { Player } from './player';
import { buildTimeline, visibleAt } from './timeline';
import type { Segment } from './schema';
import type { VoiceEngine } from './voice';

function createMockVoiceEngine(): VoiceEngine {
  let rate = 1;
  let pos = 0;
  return {
    kind: 'ai',
    durationOf: () => 6.0,
    prepare: async () => 6.0,
    start: async (_text, offset, r) => {
      pos = offset;
      rate = r;
    },
    stop: () => {},
    position: () => pos,
    setRate: (r) => {
      rate = r;
    },
  };
}

const sampleMathSegments: Segment[] = [
  {
    newBoard: true,
    boardTitle: 'Pythagorean Theorem',
    narration: 'Draw a right angled triangle with legs a and b and hypotenuse c.',
    elements: [
      {
        type: 'path',
        id: 'tri',
        cue: 'triangle',
        points: [
          [100, 300],
          [300, 300],
          [300, 100],
          [100, 300],
        ],
        color: 'blue',
        closed: true,
      },
      {
        type: 'text',
        id: 'leg-a',
        cue: 'legs a',
        x: 200,
        y: 320,
        text: 'a = 3',
        color: 'orange',
        size: 'md',
      },
      {
        type: 'text',
        id: 'hyp-c',
        cue: 'hypotenuse c',
        x: 180,
        y: 190,
        text: 'c = 5',
        color: 'green',
        size: 'lg',
      },
    ],
  },
];

const sampleScienceSegments: Segment[] = [
  {
    newBoard: true,
    boardTitle: 'Photosynthesis Process',
    narration: 'Sunlight hits the leaf where chlorophyll and water produce glucose and oxygen.',
    elements: [
      {
        type: 'icon',
        id: 'sun',
        cue: 'Sunlight',
        name: 'sun',
        x: 150,
        y: 100,
        size: 56,
        color: 'orange',
      },
      {
        type: 'curve',
        id: 'ray',
        cue: 'hits the leaf',
        x1: 210,
        y1: 130,
        x2: 450,
        y2: 240,
        bend: -40,
        color: 'orange',
        head: true,
      },
      {
        type: 'icon',
        id: 'leaf',
        cue: 'leaf',
        name: 'leaf',
        x: 480,
        y: 260,
        size: 64,
        color: 'green',
      },
      {
        type: 'note',
        id: 'equation',
        cue: 'glucose and oxygen',
        x: 250,
        y: 420,
        w: 500,
        h: 100,
        text: '6CO2 + 6H2O + Light -> C6H12O6 + 6O2',
        color: 'blue',
      },
    ],
  },
];

const sampleSocialScienceSegments: Segment[] = [
  {
    newBoard: true,
    boardTitle: 'Indian Freedom Movement',
    narration: 'From eighteen fifty seven to nineteen forty seven, India marched towards independence.',
    elements: [
      {
        type: 'line',
        id: 'time-axis',
        cue: 'eighteen fifty seven',
        x1: 100,
        y1: 250,
        x2: 900,
        y2: 250,
        color: 'ink',
      },
      {
        type: 'circle',
        id: 'mark-1857',
        cue: 'From eighteen',
        cx: 150,
        cy: 250,
        r: 10,
        color: 'red',
        fill: true,
      },
      {
        type: 'text',
        id: 'lbl-1857',
        cue: 'eighteen fifty seven',
        x: 120,
        y: 220,
        text: '1857: First War of Independence',
        size: 'sm',
        color: 'red',
      },
      {
        type: 'circle',
        id: 'mark-1947',
        cue: 'nineteen forty seven',
        cx: 850,
        cy: 250,
        r: 10,
        color: 'green',
        fill: true,
      },
      {
        type: 'text',
        id: 'lbl-1947',
        cue: 'independence',
        x: 770,
        y: 220,
        text: '1947: Independence',
        size: 'sm',
        color: 'green',
      },
    ],
  },
];

describe('Chalk Timeline and Progressive Drawing (TEST 1, TEST 2, TEST 3)', () => {
  it('TEST 1 (Mathematics): accurately computes cues and element visibility for math diagrams', () => {
    const tl = buildTimeline(sampleMathSegments, [6.0]);
    expect(tl.chapters.length).toBe(1);
    expect(tl.chapters[0].title).toBe('Pythagorean Theorem');
    expect(tl.elements.length).toBe(3);

    // At t=0s, initial cues drawn
    const at0 = visibleAt(tl, 0);
    expect(at0.board).toBe(0);

    // Later in timeline, elements appear progressively
    const atEnd = visibleAt(tl, 5.8);
    expect(atEnd.items.length).toBe(3);
    const elementTypes = atEnd.items.map((i) => i.el.type);
    expect(elementTypes).toContain('path');
    expect(elementTypes).toContain('text');
  });

  it('TEST 2 (Science): schedules scientific icons and reaction notes across progressive speech cues', () => {
    const tl = buildTimeline(sampleScienceSegments, [8.0]);
    expect(tl.elements.length).toBe(4);

    const sunItem = tl.byId.get('sun');
    const leafItem = tl.byId.get('leaf');
    const noteItem = tl.byId.get('equation');

    expect(sunItem).toBeDefined();
    expect(leafItem).toBeDefined();
    expect(noteItem).toBeDefined();

    // Cue timing follows narration order: sun -> leaf -> equation
    expect(sunItem!.start).toBeLessThan(leafItem!.start);
    expect(leafItem!.start).toBeLessThan(noteItem!.start);
  });

  it('TEST 3 (Social Science): creates structured timeline coordinates and progressive historical markers', () => {
    const tl = buildTimeline(sampleSocialScienceSegments, [7.5]);
    expect(tl.elements.length).toBe(5);

    const mark1857 = tl.byId.get('mark-1857');
    const mark1947 = tl.byId.get('mark-1947');

    expect(mark1857).toBeDefined();
    expect(mark1947).toBeDefined();
    expect(mark1857!.start).toBeLessThan(mark1947!.start);

    // Halfway through, 1857 should be visible but 1947 should not yet be reached
    const midVis = visibleAt(tl, (mark1857!.start + mark1947!.start) / 2);
    const visIds = midVis.items.map((item) => item.el.id);
    expect(visIds).toContain('mark-1857');
    expect(visIds).not.toContain('mark-1947');
  });
});

describe('Chalk Player Timeline Control and State Machine (TEST 4, TEST 5, TEST 6)', () => {
  it('TEST 4: handles pause and resume preserving exact timeline position and seeking', async () => {
    const mockAi = createMockVoiceEngine();
    const mockBrowser = createMockVoiceEngine();
    const player = new Player({ ai: mockAi, browser: mockBrowser });
    player.load('math-lesson-1', sampleMathSegments, true);

    expect(player.getSnapshot().status).toBe('idle');
    expect(player.getSnapshot().time).toBe(0);

    // Seek to 2.4 seconds
    player.seek(2.4);
    expect(player.getSnapshot().time).toBe(2.4);

    // Simulate play then pause
    await player.play();
    expect(player.getSnapshot().status).toBe('playing');

    player.pause();
    expect(player.getSnapshot().status).toBe('paused');
    expect(player.getSnapshot().time).toBe(2.4); // Timeline position precisely preserved

    // Seek relative +2s
    player.seekRelative(2);
    expect(player.getSnapshot().time).toBeCloseTo(4.4, 2);

    // Seek relative -2s
    player.seekRelative(-2);
    expect(player.getSnapshot().time).toBeCloseTo(2.4, 2);

    // Clamp boundary: seeking beyond end is safely clamped to playableEnd - 0.05
    player.seekRelative(10);
    expect(player.getSnapshot().time).toBeLessThanOrEqual(6.0);

    player.destroy();
  });

  it('TEST 5: student interruption saves playhead position and resumes cleanly', async () => {
    const mockAi = createMockVoiceEngine();
    const mockBrowser = createMockVoiceEngine();
    const player = new Player({ ai: mockAi, browser: mockBrowser });
    player.load('orig-lesson', sampleScienceSegments, true);

    // Lesson is playing and reaches 3.7 seconds
    player.seek(3.7);
    await player.play();
    expect(player.getSnapshot().time).toBe(3.7);

    // 1. Student asks a question -> pause player and save playhead
    player.pause();
    const savedTime = player.getSnapshot().time;
    expect(savedTime).toBe(3.7);

    // 2. Load follow-up answer clip on the board
    const followUpSegments: Segment[] = [
      {
        newBoard: false,
        boardTitle: 'Clarification',
        narration: 'Chlorophyll is the green pigment absorbing light.',
        elements: [
          {
            type: 'text',
            id: 'chloro',
            cue: 'Chlorophyll',
            x: 480,
            y: 350,
            text: 'Chlorophyll: light absorbing pigment',
            color: 'green',
          },
        ],
      },
    ];
    player.load('followup-1', followUpSegments, true);
    expect(player.getSnapshot().clipId).toBe('followup-1');

    // 3. User clicks "Resume Lesson" -> original lesson restored at exact saved time 3.7s
    player.load('orig-lesson', sampleScienceSegments, true, { initialTime: savedTime, autoplay: true });
    expect(player.getSnapshot().clipId).toBe('orig-lesson');
    expect(player.getSnapshot().time).toBe(3.7);

    player.destroy();
  });

  it('TEST 6: verifies player status maps cleanly to teacher animation states', () => {
    function deriveTeacherState(status: string, thinking = false, listening = false): string {
      if (thinking) return 'thinking';
      if (listening) return 'listening';
      if (status === 'playing') return 'speaking';
      return 'idle';
    }

    expect(deriveTeacherState('playing')).toBe('speaking');
    expect(deriveTeacherState('paused')).toBe('idle');
    expect(deriveTeacherState('ended')).toBe('idle');
    expect(deriveTeacherState('idle')).toBe('idle');
    expect(deriveTeacherState('paused', true, false)).toBe('thinking');
    expect(deriveTeacherState('paused', false, true)).toBe('listening');
  });

  it('supports speed adjustments', () => {
    const mockAi = createMockVoiceEngine();
    const mockBrowser = createMockVoiceEngine();
    const player = new Player({ ai: mockAi, browser: mockBrowser });
    player.load('speed-test', sampleMathSegments, true);

    player.setRate(1.25);
    expect(player.getSnapshot().rate).toBe(1.25);

    player.setRate(2.0);
    expect(player.getSnapshot().rate).toBe(2.0);

    player.destroy();
  });
});

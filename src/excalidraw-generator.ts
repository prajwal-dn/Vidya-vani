import { convertToExcalidrawElements } from '@excalidraw/excalidraw';
import type { Clip, BoardElement } from './chalk/schema';

export type ExcalidrawElementSkeleton = any;

export interface VisualStepInput {
  title: string;
  description: string;
}

export interface DiagramStep {
  title: string;
  narration: string;
  elementCount: number; // how many total elements are revealed up to this step
  focusIndices: number[]; // indices of elements to focus/frame camera on
}

// Color palettes tuned for Vidya Vani's calm, academic aesthetic
export const PALETTE = {
  primary: '#245b48',       // Deep forest green
  secondary: '#2f9e44',     // Fresh leaf green
  accent: '#1971c2',        // Educational blue
  accentWarm: '#d9480f',    // Energetic terracotta
  purple: '#6741d9',        // Royal purple
  yellow: '#f59f00',        // Warm amber
  dark: '#1e1e1e',          // Slate dark
  border: '#2b2b2b',
  bgSoftGreen: '#ebfbee',
  bgSoftBlue: '#e7f5ff',
  bgSoftYellow: '#fff9db',
  bgSoftOrange: '#fff4e6',
  bgSoftPurple: '#f3f0ff',
  bgWhite: '#ffffff',
};

let elementIdCounter = 0;
function uid(prefix = 'el'): string {
  elementIdCounter += 1;
  return `${prefix}_${Date.now()}_${elementIdCounter}`;
}

// Word-wraps text so no single line exceeds maxChars, preserving existing paragraph breaks
export function wrapTextToWidth(text: string, maxChars: number): string {
  if (!text) return '';
  return text.split('\n').map(paragraph => {
    const trimmed = paragraph.trim();
    if (!trimmed) return '';
    const words = trimmed.split(/\s+/);
    const lines: string[] = [];
    let currentLine = '';

    for (const word of words) {
      if (!currentLine) {
        currentLine = word;
      } else if (currentLine.length + 1 + word.length <= maxChars) {
        currentLine += ' ' + word;
      } else {
        lines.push(currentLine);
        currentLine = word;
      }
    }
    if (currentLine) {
      lines.push(currentLine);
    }
    return lines.join('\n');
  }).join('\n');
}

export function buildTextSkeleton(
  x: number,
  y: number,
  text: string,
  opts: { fontSize?: number; strokeColor?: string; textAlign?: 'left' | 'center' | 'right' } = {}
): ExcalidrawElementSkeleton {
  const fontSize = opts.fontSize || 18;
  const lines = text.split('\n');
  const maxLineLen = Math.max(...lines.map(l => l.length));
  // Generous bounds so Excalidraw's canvas never clips handwriting glyphs
  const textWidth = Math.max(30, Math.ceil(maxLineLen * (fontSize * 0.72)) + 24);
  const textHeight = Math.max(24, Math.ceil(lines.length * (fontSize * 1.45)) + 12);

  return {
    type: 'text',
    id: uid('text'),
    x,
    y,
    width: textWidth,
    height: textHeight,
    text,
    fontSize,
    fontFamily: 1, // Virgil signature handwriting font
    strokeColor: opts.strokeColor || PALETTE.dark,
    textAlign: opts.textAlign || 'left',
    verticalAlign: 'top',
  } as any;
}

export function buildBoxSkeleton(
  x: number,
  y: number,
  width: number,
  height: number,
  text = '',
  opts: {
    strokeColor?: string;
    backgroundColor?: string;
    fillStyle?: 'solid' | 'hachure' | 'cross-hatch';
    strokeWidth?: number;
    strokeStyle?: 'solid' | 'dashed' | 'dotted';
    fontSize?: number;
    roundness?: number;
    textColor?: string;
    textAlign?: 'left' | 'center' | 'right';
    paddingX?: number;
    paddingY?: number;
  } = {}
): ExcalidrawElementSkeleton[] {
  const fontSize = opts.fontSize || 18;
  const isCentered = opts.textAlign === 'center';
  // padX: left/right inner margin; padY: top/bottom inner margin
  const padX = opts.paddingX ?? (isCentered ? 18 : 22);
  const padY = opts.paddingY ?? (isCentered ? 14 : 18);

  // Auto-wrap text so every line fits strictly inside the box width
  const availableWidth = Math.max(40, width - padX * 2);
  // Conservative 0.76 factor for Virgil handwriting ensures text never clips or overflows
  const maxCharsPerLine = Math.max(8, Math.floor(availableWidth / (fontSize * 0.76)));
  const wrappedText = text ? wrapTextToWidth(text, maxCharsPerLine) : '';

  // BOX HEIGHT AUTO-SIZES to exactly fit wrapped text — no wasted space, no overflow
  const lines = wrappedText ? wrappedText.split('\n') : [];
  const textContentHeight = lines.length * Math.round(fontSize * 1.55);
  // actualHeight = text needs + padding; never shrinks below supplied height (for empty boxes)
  const neededHeight = lines.length > 0 ? (padY * 2 + textContentHeight) : height;
  const actualHeight = Math.max(height, neededHeight);

  const rectId = uid('rect');
  const elements: ExcalidrawElementSkeleton[] = [
    {
      type: 'rectangle',
      id: rectId,
      x,
      y,
      width,
      height: actualHeight,
      strokeColor: opts.strokeColor || PALETTE.primary,
      backgroundColor: opts.backgroundColor || PALETTE.bgSoftGreen,
      fillStyle: opts.fillStyle || 'solid',
      strokeWidth: opts.strokeWidth ?? 2,
      strokeStyle: opts.strokeStyle || 'solid',
      roundness: { type: 3 },
      roughness: 1,
    } as any,
  ];

  if (wrappedText && wrappedText.trim()) {
    const textColor = opts.textColor || (
      opts.strokeColor && opts.strokeColor !== '#2b2b2b' && opts.strokeColor !== '#868e96'
        ? opts.strokeColor
        : PALETTE.dark
    );

    if (isCentered) {
      // Span full box width; Excalidraw centers text horizontally within width
      // Vertically: start at top-padding so text sits cleanly inside
      const textY = y + padY;
      elements.push({
        type: 'text',
        id: uid('text'),
        x: x + padX,
        y: textY,
        width: availableWidth,
        height: textContentHeight,
        text: wrappedText.trim(),
        fontSize,
        fontFamily: 1,
        strokeColor: textColor,
        textAlign: 'center',
        verticalAlign: 'top',
      } as any);
    } else {
      // Left-aligned with comfortable padding away from the rounded corners
      elements.push({
        type: 'text',
        id: uid('text'),
        x: x + padX,
        y: y + padY,
        width: availableWidth,
        height: textContentHeight,
        text: wrappedText.trim(),
        fontSize,
        fontFamily: 1,
        strokeColor: textColor,
        textAlign: 'left',
        verticalAlign: 'top',
      } as any);
    }
  }

  return elements;
}

export function buildEllipseSkeleton(
  x: number,
  y: number,
  width: number,
  height: number,
  text = '',
  opts: {
    strokeColor?: string;
    backgroundColor?: string;
    fillStyle?: 'solid' | 'hachure';
    strokeWidth?: number;
    fontSize?: number;
    textColor?: string;
  } = {}
): ExcalidrawElementSkeleton[] {
  const fontSize = opts.fontSize || 22; // Prominent large handwriting font
  // Usable width in an ellipse is around 68% of total width due to curvature
  const maxCharsPerLine = Math.max(8, Math.floor((width * 0.68) / (fontSize * 0.76)));
  const wrappedText = text ? wrapTextToWidth(text, maxCharsPerLine) : '';
  const lines = wrappedText ? wrappedText.split('\n') : [];

  const maxLineLen = lines.length > 0 ? Math.max(...lines.map(l => l.length)) : 0;
  const estimatedTextWidth = Math.ceil(maxLineLen * fontSize * 0.76);
  const estimatedTextHeight = Math.ceil(lines.length * fontSize * 1.55);

  // Guarantee ellipse expands symmetrically if text needs more space
  const neededWidth = Math.max(width, Math.round(estimatedTextWidth / 0.65) + 48);
  const neededHeight = Math.max(height, Math.round(estimatedTextHeight / 0.45) + 32);
  const actualX = x - Math.round((neededWidth - width) / 2);
  const actualY = y - Math.round((neededHeight - height) / 2);

  const elements: ExcalidrawElementSkeleton[] = [
    {
      type: 'ellipse',
      id: uid('ell'),
      x: actualX,
      y: actualY,
      width: neededWidth,
      height: neededHeight,
      strokeColor: opts.strokeColor || PALETTE.accent,
      backgroundColor: opts.backgroundColor || PALETTE.bgSoftBlue,
      fillStyle: opts.fillStyle || 'solid',
      strokeWidth: opts.strokeWidth ?? 2,
      roughness: 1,
    } as any,
  ];

  if (wrappedText && wrappedText.trim()) {
    const textColor = opts.textColor || (
      opts.strokeColor && opts.strokeColor !== '#2b2b2b' ? opts.strokeColor : PALETTE.dark
    );
    // Span full width of ellipse with textAlign: 'center' so text is dead-center horizontally & vertically
    const textY = actualY + Math.max(8, Math.round((neededHeight - estimatedTextHeight) / 2));

    elements.push({
      type: 'text',
      id: uid('text'),
      x: actualX,
      y: textY,
      width: neededWidth,
      height: estimatedTextHeight,
      text: wrappedText.trim(),
      fontSize,
      fontFamily: 1,
      strokeColor: textColor,
      textAlign: 'center',
      verticalAlign: 'middle',
    } as any);
  }

  return elements;
}

export function buildArrowSkeleton(
  startX: number,
  startY: number,
  endX: number,
  endY: number,
  label = '',
  opts: { strokeColor?: string; strokeWidth?: number; fontSize?: number; textColor?: string } = {}
): ExcalidrawElementSkeleton[] {
  const dx = endX - startX;
  const dy = endY - startY;
  const elements: ExcalidrawElementSkeleton[] = [
    {
      type: 'arrow',
      id: uid('arrow'),
      x: startX,
      y: startY,
      width: Math.abs(dx) || 1,
      height: Math.abs(dy) || 1,
      strokeColor: opts.strokeColor || PALETTE.primary,
      strokeWidth: opts.strokeWidth ?? 2,
      roughness: 1,
      points: [[0, 0], [dx, dy]],
    } as any,
  ];

  if (label && label.trim()) {
    const fontSize = opts.fontSize || 15;
    const textColor = opts.textColor || opts.strokeColor || PALETTE.primary;
    const midX = (startX + endX) / 2;
    const midY = (startY + endY) / 2;
    const textWidth = Math.ceil(label.length * (fontSize * 0.76)) + 20;
    const textHeight = Math.ceil(fontSize * 1.45) + 10;

    elements.push({
      type: 'text',
      id: uid('text'),
      x: midX - Math.round(textWidth / 2),
      y: midY - Math.round(textHeight / 2) - 10,
      width: textWidth,
      height: textHeight,
      text: label.trim(),
      fontSize,
      fontFamily: 1, // Virgil handwriting font
      strokeColor: textColor,
      textAlign: 'center',
      verticalAlign: 'middle',
    } as any);
  }

  return elements;
}

export function buildLineSkeleton(
  startX: number,
  startY: number,
  endX: number,
  endY: number,
  opts: { strokeColor?: string; strokeWidth?: number; strokeStyle?: 'solid' | 'dashed' } = {}
): ExcalidrawElementSkeleton {
  const dx = endX - startX;
  const dy = endY - startY;
  return {
    type: 'line',
    id: uid('line'),
    x: startX,
    y: startY,
    width: Math.abs(dx) || 1,
    height: Math.abs(dy) || 1,
    strokeColor: opts.strokeColor || PALETTE.dark,
    strokeWidth: opts.strokeWidth ?? 2,
    strokeStyle: opts.strokeStyle || 'solid',
    roughness: 1,
    points: [[0, 0], [dx, dy]],
  } as any;
}

// Convert existing Chalk clip elements to Excalidraw elements
export function convertChalkClipToExcalidraw(clip: Clip): any[] {
  const skeletons: ExcalidrawElementSkeleton[] = [];

  // Title header banner
  skeletons.push(...buildBoxSkeleton(60, 30, 800, 50, `📌 ${clip.title}`, {
    strokeColor: PALETTE.primary,
    backgroundColor: PALETTE.bgSoftGreen,
    fontSize: 18,
    roundness: 8,
  }));

  // Render actual elements
  clip.segments.forEach(seg => {
    seg.elements.forEach((el: BoardElement) => {
      switch (el.type) {
        case 'rect':
          skeletons.push(...buildBoxSkeleton(
            el.x,
            el.y + 40,
            el.w,
            el.h,
            el.label || '',
            { strokeColor: PALETTE.primary, backgroundColor: PALETTE.bgSoftBlue }
          ));
          break;
        case 'circle':
          skeletons.push(...buildEllipseSkeleton(
            el.cx - el.r,
            el.cy - el.r + 40,
            el.r * 2,
            el.r * 2,
            el.label || '',
            { strokeColor: PALETTE.accent, backgroundColor: PALETTE.bgSoftYellow }
          ));
          break;
        case 'arrow':
          skeletons.push(...buildArrowSkeleton(
            el.x1,
            el.y1 + 40,
            el.x2,
            el.y2 + 40,
            el.label || ''
          ));
          break;
        case 'line':
          skeletons.push(buildLineSkeleton(
            el.x1,
            el.y1 + 40,
            el.x2,
            el.y2 + 40
          ));
          break;
        case 'text':
          if (el.text && !el.text.toLowerCase().startsWith('step') && !el.text.toLowerCase().startsWith('draw')) {
            skeletons.push(buildTextSkeleton(
              el.x,
              el.y + 40,
              el.text,
              { fontSize: 15, strokeColor: PALETTE.dark }
            ));
          }
          break;
        case 'note':
          skeletons.push(...buildBoxSkeleton(
            el.x,
            el.y + 40,
            el.w,
            el.h,
            el.text || '',
            { strokeColor: PALETTE.yellow, backgroundColor: PALETTE.bgSoftYellow, fontSize: 13 }
          ));
          break;
      }
    });
  });

  const flatSkeletons = (skeletons as any).flat(Infinity);
  return convertToExcalidrawElements(flatSkeletons, { regenerateIds: true });
}

// Subject-specific diagram generators for rich hand-drawn educational illustrations
export function generateSubjectDiagram(
  topic: string,
  subject: string,
  visualSteps: VisualStepInput[] = []
): any[] {
  const combined = `${topic} ${subject}`.toLowerCase();
  const skeletons: ExcalidrawElementSkeleton[] = [];
  const steps: DiagramStep[] = [];

  // ==========================================
  // 1. SCIENCE: PHOTOSYNTHESIS & PLANTS
  // ==========================================
  if (combined.includes('photo') || combined.includes('photosynthesis') || (combined.includes('plant') && (combined.includes('food') || combined.includes('leaf') || combined.includes('sun')))) {
    // -------------------------------------------------------------------------
    // STEP 1: Sunlight Energy & Absorption
    // -------------------------------------------------------------------------

    // Title Header
    skeletons.push(...buildBoxSkeleton(40, 15, 920, 58, '🌿 PHOTOSYNTHESIS: How Green Plants Convert Sunlight into Food', {
      strokeColor: PALETTE.primary,
      backgroundColor: PALETTE.bgSoftGreen,
      fontSize: 22,
      textColor: '#1b4d24',
      textAlign: 'center',
    }));

    // SUN WITH RADIATING SUNBEAMS
    const sunCenterX = 130;
    const sunCenterY = 135;
    const sunRadius = 45;
    skeletons.push(...buildEllipseSkeleton(sunCenterX - sunRadius, sunCenterY - sunRadius, sunRadius * 2, sunRadius * 2, '☀️ SUN', {
      backgroundColor: '#ffd43b',
      strokeColor: '#f59f00',
      fontSize: 20,
      textColor: '#d9480f',
      strokeWidth: 3,
    }));
    // 8 Radiating Sun Rays
    const rayAngles = [0, 45, 90, 135, 180, 225, 270, 315];
    rayAngles.forEach(deg => {
      const rad = (deg * Math.PI) / 180;
      const r1 = sunRadius + 6;
      const r2 = sunRadius + 22;
      const x1 = sunCenterX + Math.cos(rad) * r1;
      const y1 = sunCenterY + Math.sin(rad) * r1;
      const x2 = sunCenterX + Math.cos(rad) * r2;
      const y2 = sunCenterY + Math.sin(rad) * r2;
      skeletons.push(buildLineSkeleton(x1, y1, x2, y2, { strokeColor: '#f59f00', strokeWidth: 3 }));
    });
    skeletons.push(buildTextSkeleton(sunCenterX - 65, sunCenterY + 55, 'Light Energy (Photons)', { fontSize: 17, strokeColor: '#d9480f' }));

    // Sunlight beam arrows streaming down
    skeletons.push(...buildArrowSkeleton(sunCenterX + 45, sunCenterY + 35, 340, 245, 'Light Photons (Energy)', {
      strokeColor: '#f59f00',
      strokeWidth: 3,
      textColor: '#d9480f',
      fontSize: 16,
    }));
    skeletons.push(...buildArrowSkeleton(sunCenterX + 70, sunCenterY + 15, 410, 225, '', {
      strokeColor: '#f59f00',
      strokeWidth: 2,
    }));

    // Handwritten Teacher Note 1
    skeletons.push(...buildBoxSkeleton(675, 75, 295, 105, '☀️ 1. Solar Energy Absorption\nChlorophyll in the green leaves traps\nlight photons from the sun to energize\nchemical reactions.', {
      backgroundColor: '#fff9db',
      strokeColor: '#f59f00',
      fontSize: 16,
      textColor: '#873800',
    }));

    steps.push({
      title: '1. Solar Energy Absorption',
      narration: 'Photosynthesis begins with sunlight. The sun radiates light energy, which is absorbed by the green chlorophyll pigment inside the plant leaves.',
      elementCount: skeletons.length,
      focusIndices: [1, 2, 3, 4, 11],
    });

    // -------------------------------------------------------------------------
    // STEP 2: Soil Water & Root Absorption
    // -------------------------------------------------------------------------
    // SOIL STRATUM & GROUND LINE
    skeletons.push(...buildBoxSkeleton(240, 450, 440, 105, '', {
      strokeColor: '#5c3c10',
      backgroundColor: '#fff4e6',
      fillStyle: 'cross-hatch',
      strokeWidth: 2,
    }));
    // Ground surface line
    skeletons.push(buildLineSkeleton(220, 450, 700, 450, {
      strokeColor: '#5c3c10',
      strokeWidth: 4,
    }));
    skeletons.push(buildTextSkeleton(260, 460, '🌱 SOIL STRATUM (Water H₂O + Minerals)', {
      fontSize: 18,
      strokeColor: '#5c3c10',
    }));

    // PLANT ROOTS
    skeletons.push(buildLineSkeleton(500, 450, 500, 535, { strokeColor: '#5c3c10', strokeWidth: 4 }));
    skeletons.push(buildLineSkeleton(500, 470, 420, 510, { strokeColor: '#5c3c10', strokeWidth: 3 }));
    skeletons.push(buildLineSkeleton(500, 495, 450, 540, { strokeColor: '#5c3c10', strokeWidth: 2.5 }));
    skeletons.push(buildLineSkeleton(500, 475, 580, 515, { strokeColor: '#5c3c10', strokeWidth: 3 }));
    skeletons.push(buildLineSkeleton(500, 505, 550, 545, { strokeColor: '#5c3c10', strokeWidth: 2.5 }));

    // Water absorption upward arrows
    skeletons.push(...buildArrowSkeleton(380, 525, 450, 465, 'H₂O in', { strokeColor: '#1c7ed6', strokeWidth: 2, textColor: '#1864ab', fontSize: 15 }));
    skeletons.push(...buildArrowSkeleton(620, 525, 550, 465, 'H₂O in', { strokeColor: '#1c7ed6', strokeWidth: 2, textColor: '#1864ab', fontSize: 15 }));

    // Main Stem
    skeletons.push(buildLineSkeleton(500, 450, 500, 205, { strokeColor: '#2f9e44', strokeWidth: 7 }));
    skeletons.push(...buildArrowSkeleton(480, 430, 480, 260, 'H₂O up Xylem', { strokeColor: '#1c7ed6', strokeWidth: 2, textColor: '#1864ab', fontSize: 15 }));

    // Handwritten Teacher Note 2
    skeletons.push(...buildBoxSkeleton(675, 195, 295, 105, '💧 2. Water Transport\nRoots absorb moisture & minerals from\nsoil and pump water upward through\nxylem vessels in the stem.', {
      backgroundColor: '#e7f5ff',
      strokeColor: '#1971c2',
      fontSize: 16,
      textColor: '#1864ab',
    }));

    steps.push({
      title: '2. Water Transport through Roots',
      narration: 'Deep in the soil, the plant roots absorb water and essential minerals, transporting them upward through the xylem tubes inside the stem.',
      elementCount: skeletons.length,
      focusIndices: [14, 15, 17, 21, 23, 24],
    });

    // -------------------------------------------------------------------------
    // STEP 3: Leaves & Gas Exchange
    // -------------------------------------------------------------------------
    // Left Leaf
    skeletons.push(...buildEllipseSkeleton(320, 235, 180, 75, '', {
      backgroundColor: '#b2f2bb',
      strokeColor: '#2b8a3e',
      fillStyle: 'solid',
    }));
    skeletons.push(buildLineSkeleton(500, 275, 320, 272, { strokeColor: '#237032', strokeWidth: 2.5 }));
    skeletons.push(buildLineSkeleton(440, 274, 410, 250, { strokeColor: '#237032', strokeWidth: 1.5 }));
    skeletons.push(buildLineSkeleton(440, 274, 410, 293, { strokeColor: '#237032', strokeWidth: 1.5 }));
    skeletons.push(buildTextSkeleton(335, 263, '🌿 Green Leaf (Chloroplasts)', { fontSize: 16, strokeColor: '#1b4d24' }));

    // Right Leaf
    skeletons.push(...buildEllipseSkeleton(500, 305, 190, 80, '', {
      backgroundColor: '#b2f2bb',
      strokeColor: '#2b8a3e',
      fillStyle: 'solid',
    }));
    skeletons.push(buildLineSkeleton(500, 345, 690, 345, { strokeColor: '#237032', strokeWidth: 2.5 }));
    skeletons.push(buildLineSkeleton(560, 345, 590, 323, { strokeColor: '#237032', strokeWidth: 1.5 }));
    skeletons.push(buildLineSkeleton(560, 345, 590, 367, { strokeColor: '#237032', strokeWidth: 1.5 }));
    skeletons.push(buildTextSkeleton(525, 335, '🍃 Factory of Food Production', { fontSize: 16, strokeColor: '#1b4d24' }));

    // CO2 intake
    skeletons.push(...buildBoxSkeleton(40, 255, 215, 68, '💨 Carbon Dioxide (CO₂)\nEnters leaf via stomata pores', {
      backgroundColor: '#e7f5ff',
      strokeColor: '#1971c2',
      fontSize: 16,
      textColor: '#1864ab',
    }));
    skeletons.push(...buildArrowSkeleton(255, 282, 320, 282, 'CO₂ in', { strokeColor: '#1971c2', strokeWidth: 3, textColor: '#1864ab', fontSize: 15 }));

    // Oxygen output
    skeletons.push(...buildArrowSkeleton(680, 335, 755, 285, 'O₂ released', { strokeColor: '#0ca678', strokeWidth: 3, textColor: '#087f5b', fontSize: 15 }));
    skeletons.push(...buildBoxSkeleton(755, 230, 215, 68, '🌬️ Oxygen (O₂)\nReleased into the air', {
      backgroundColor: '#ebfbee',
      strokeColor: '#0ca678',
      fontSize: 16,
      textColor: '#087f5b',
    }));

    // Handwritten Teacher Note 3
    skeletons.push(...buildBoxSkeleton(675, 315, 295, 105, '💨 3. Atmospheric Gas Exchange\nLeaves absorb CO₂ through tiny\nstomata pores and release clean oxygen\ninto the atmosphere for life.', {
      backgroundColor: '#ebfbee',
      strokeColor: '#0ca678',
      fontSize: 16,
      textColor: '#087f5b',
    }));

    steps.push({
      title: '3. Gas Exchange (CO₂ in, O₂ out)',
      narration: 'Carbon dioxide enters the leaves through microscopic pores called stomata. After the reaction, life-giving oxygen is released into the atmosphere.',
      elementCount: skeletons.length,
      focusIndices: [25, 28, 30, 33, 34, 35, 36],
    });

    // -------------------------------------------------------------------------
    // STEP 4: Glucose Food & Master Chemical Formula
    // -------------------------------------------------------------------------
    // Glucose transport badge
    skeletons.push(...buildArrowSkeleton(500, 375, 530, 415, '', { strokeColor: '#d9480f', strokeWidth: 2.5 }));
    skeletons.push(...buildBoxSkeleton(525, 395, 220, 60, '🍇 Glucose (C₆H₁₂O₆)\nSugar food via Phloem', {
      backgroundColor: '#fff4e6',
      strokeColor: '#d9480f',
      fontSize: 15,
      textColor: '#d9480f',
    }));

    // Handwritten Teacher Note 4
    skeletons.push(...buildBoxSkeleton(675, 435, 295, 105, '🧪 4. Food Production & Storing\nGlucose supplies vital energy. Excess\nglucose is stored as starch in roots,\nfruits, leaves & tubers.', {
      backgroundColor: '#fff4e6',
      strokeColor: '#d9480f',
      fontSize: 16,
      textColor: '#c92a2a',
    }));

    // MASTER CHEMICAL EQUATION BANNER
    skeletons.push(...buildBoxSkeleton(40, 565, 920, 62, '🧪 6 CO₂ (Carbon Dioxide)  +  6 H₂O (Water)  +  ☀️ Light Energy  ──[ Chlorophyll ]──▶  C₆H₁₂O₆ (Glucose)  +  6 O₂ (Oxygen)', {
      backgroundColor: '#ebfbee',
      strokeColor: '#245b48',
      fontSize: 18,
      textColor: '#1b4d24',
      strokeWidth: 2,
      textAlign: 'center',
    }));

    steps.push({
      title: '4. Glucose Food & Balanced Equation',
      narration: 'Inside the chloroplasts, light energy transforms water and carbon dioxide into glucose for plant food, and releases oxygen. Six CO2 plus six H2O yields one glucose and six oxygen molecules!',
      elementCount: skeletons.length,
      focusIndices: [0, skeletons.length - 1], // Zoom out to show whole board!
    });

    const flatSkeletons = (skeletons as any).flat(Infinity);
    const finalElements = convertToExcalidrawElements(flatSkeletons, { regenerateIds: true });
    (finalElements as any).steps = steps;
    return finalElements;
  }

  // ==========================================
  // 2. SCIENCE: WATER CYCLE
  // ==========================================
  if (combined.includes('water cycle') || combined.includes('evaporation') || combined.includes('rain')) {
    skeletons.push(...buildBoxSkeleton(40, 15, 920, 56, '💧 THE EARTH WATER CYCLE: Evaporation, Condensation & Precipitation', {
      strokeColor: PALETTE.primary,
      backgroundColor: PALETTE.bgSoftBlue,
      fontSize: 20,
    }));

    skeletons.push(...buildEllipseSkeleton(80, 85, 100, 100, '☀️ Sun', { backgroundColor: '#ffd43b', strokeColor: '#f59f00', fontSize: 18 }));
    skeletons.push(...buildBoxSkeleton(60, 390, 360, 140, '🌊 OCEAN / LAKE\nSolar heat warms water', {
      backgroundColor: '#d0ebff',
      strokeColor: '#1971c2',
      fontSize: 17,
      fillStyle: 'cross-hatch',
    }));
    skeletons.push(...buildArrowSkeleton(200, 380, 200, 240, '1. Evaporation (Vapor Rises)', { strokeColor: '#1971c2', strokeWidth: 3, fontSize: 15 }));
    skeletons.push(...buildEllipseSkeleton(330, 110, 200, 90, '☁️ 2. Condensation\nVapor cools into clouds', { backgroundColor: '#edf2ff', strokeColor: '#4263eb', fontSize: 16 }));
    skeletons.push(...buildArrowSkeleton(460, 200, 460, 350, '3. Precipitation (Rain / Snow)', { strokeColor: '#364fc7', strokeWidth: 3, fontSize: 15 }));
    skeletons.push(buildLineSkeleton(550, 480, 700, 280, { strokeColor: '#5c3c10', strokeWidth: 4 }));
    skeletons.push(buildLineSkeleton(700, 280, 880, 480, { strokeColor: '#5c3c10', strokeWidth: 4 }));
    skeletons.push(buildTextSkeleton(660, 250, '🏔️ Mountains', { fontSize: 18, strokeColor: '#5c3c10' }));
    skeletons.push(...buildArrowSkeleton(680, 460, 430, 460, '4. Surface Runoff & Collection', { strokeColor: '#0ca678', strokeWidth: 3, fontSize: 15 }));

    // Handwritten Teacher Note
    skeletons.push(...buildBoxSkeleton(530, 315, 410, 130, '📝 Teacher Note:\nThe water cycle is a continuous natural loop powered by solar heat.\nWater changes states between liquid, vapor, and ice.', {
      backgroundColor: '#fff9db',
      strokeColor: '#f59f00',
      fontSize: 16,
    }));

    steps.push({
      title: '1. Evaporation',
      narration: 'Solar heat warms the ocean and lakes, causing liquid water to evaporate into water vapor.',
      elementCount: 4,
      focusIndices: [1, 2, 3],
    });
    steps.push({
      title: '2. Condensation & Clouds',
      narration: 'As warm vapor rises high into the cool atmosphere, it condenses into billions of droplets forming clouds.',
      elementCount: 6,
      focusIndices: [4, 5],
    });
    steps.push({
      title: '3. Precipitation & Collection',
      narration: 'When clouds become heavy, water falls as rain or snow, flowing back through rivers into the ocean.',
      elementCount: skeletons.length,
      focusIndices: [0, skeletons.length - 1],
    });

    const flatSkeletons = (skeletons as any).flat(Infinity);
    const finalElements = convertToExcalidrawElements(flatSkeletons, { regenerateIds: true });
    (finalElements as any).steps = steps;
    return finalElements;
  }

  // ==========================================
  // 3. SCIENCE: ELECTRIC CIRCUIT
  // ==========================================
  if (combined.includes('circuit') || combined.includes('electric') || combined.includes('battery') || combined.includes('current')) {
    skeletons.push(...buildBoxSkeleton(40, 15, 920, 56, '⚡ ELECTRIC CIRCUIT: Complete Closed Loop Flow of Current', {
      strokeColor: PALETTE.primary,
      backgroundColor: PALETTE.bgSoftYellow,
      fontSize: 20,
    }));

    skeletons.push(buildLineSkeleton(180, 160, 720, 160, { strokeWidth: 4, strokeColor: '#2b2b2b' }));
    skeletons.push(buildLineSkeleton(720, 160, 720, 420, { strokeWidth: 4, strokeColor: '#2b2b2b' }));
    skeletons.push(buildLineSkeleton(720, 420, 180, 420, { strokeWidth: 4, strokeColor: '#2b2b2b' }));
    skeletons.push(buildLineSkeleton(180, 420, 180, 160, { strokeWidth: 4, strokeColor: '#2b2b2b' }));

    skeletons.push(...buildBoxSkeleton(130, 240, 95, 95, '🔋 BATTERY\n[ + | - ]', { backgroundColor: '#fff9db', strokeColor: '#f59f00', fontSize: 16 }));
    skeletons.push(...buildBoxSkeleton(390, 120, 120, 70, '🔘 SWITCH\n(Closed)', { backgroundColor: '#e7f5ff', strokeColor: '#1971c2', fontSize: 16 }));
    skeletons.push(...buildEllipseSkeleton(670, 240, 95, 95, '💡 BULB\n(Glows)', { backgroundColor: '#ffd43b', strokeColor: '#e67700', fontSize: 17, strokeWidth: 3 }));
    skeletons.push(...buildArrowSkeleton(260, 160, 360, 160, 'Current (I)', { strokeColor: '#d9480f', strokeWidth: 2.5, fontSize: 15 }));

    skeletons.push(...buildBoxSkeleton(200, 455, 580, 70, '📝 Key Rule: Electric current can only flow through an unbroken, complete closed circuit loop.', {
      backgroundColor: '#ebfbee',
      strokeColor: '#245b48',
      fontSize: 16,
    }));

    steps.push({
      title: '1. Battery & Potential',
      narration: 'The battery acts as the energy source, pushing electric charges from positive to negative terminals.',
      elementCount: 5,
      focusIndices: [1, 4],
    });
    steps.push({
      title: '2. Switch & Closed Circuit',
      narration: 'When the switch is closed, it completes the path, allowing electric current to flow continuously.',
      elementCount: skeletons.length,
      focusIndices: [0, skeletons.length - 1],
    });

    const flatSkeletons = (skeletons as any).flat(Infinity);
    const finalElements = convertToExcalidrawElements(flatSkeletons, { regenerateIds: true });
    (finalElements as any).steps = steps;
    return finalElements;
  }

  // ==========================================
  // 4. MATHEMATICS: FRACTIONS
  // ==========================================
  if (combined.includes('fraction') || combined.includes('numerator') || combined.includes('denominator')) {
    skeletons.push(...buildBoxSkeleton(40, 15, 920, 56, '📐 FRACTIONS: Parts of a Whole (Example: 3/4)', {
      strokeColor: PALETTE.primary,
      backgroundColor: PALETTE.bgSoftBlue,
      fontSize: 20,
    }));

    skeletons.push(buildTextSkeleton(70, 90, '1. Strip Model: 3 out of 4 parts shaded', { fontSize: 18 }));
    for (let i = 0; i < 4; i++) {
      skeletons.push(...buildBoxSkeleton(70 + i * 150, 130, 150, 80, i < 3 ? '1/4 (Shaded)' : '1/4 (Unshaded)', {
        backgroundColor: i < 3 ? '#a5d8ff' : '#ffffff',
        strokeColor: i < 3 ? '#1971c2' : '#868e96',
        fillStyle: i < 3 ? 'cross-hatch' : 'solid',
        strokeWidth: 2,
        fontSize: 16,
      }));
    }

    skeletons.push(buildTextSkeleton(70, 235, '2. Circular Pie Model:', { fontSize: 18 }));
    skeletons.push(...buildEllipseSkeleton(120, 275, 150, 150, '3/4\nSelected', {
      backgroundColor: '#a5d8ff',
      strokeColor: '#1971c2',
      strokeWidth: 3,
      fontSize: 19,
    }));

    skeletons.push(...buildBoxSkeleton(320, 260, 560, 185, '📝 Teacher Formula Breakdown:\n\n• Numerator (3): Number of equal parts taken or shaded\n• Denominator (4): Total number of equal parts in whole\n\nFraction = 3/4 = 0.75 = 75%', {
      backgroundColor: '#fff9db',
      strokeColor: '#f59f00',
      fontSize: 16,
    }));

    steps.push({
      title: '1. Strip Model',
      narration: 'A fraction represents parts of a whole. Here, one whole bar is divided into four equal parts, with three parts shaded.',
      elementCount: 6,
      focusIndices: [1, 2, 3, 4],
    });
    steps.push({
      title: '2. Numerator and Denominator',
      narration: 'The top number, numerator 3, shows parts selected. The bottom number, denominator 4, shows total equal parts in the whole.',
      elementCount: skeletons.length,
      focusIndices: [0, skeletons.length - 1],
    });

    const flatSkeletons = (skeletons as any).flat(Infinity);
    const finalElements = convertToExcalidrawElements(flatSkeletons, { regenerateIds: true });
    (finalElements as any).steps = steps;
    return finalElements;
  }

  // ==========================================
  // 5. DEFAULT / ANY TOPIC
  // ==========================================
  const cleanTopic = topic
    .replace(/^(explain|tell me|what is|how does|what are)\s+(about\s+)?/i, '')
    .trim();
  const displayTopic = cleanTopic
    ? cleanTopic.charAt(0).toUpperCase() + cleanTopic.slice(1)
    : topic;

  // Header Banner across top
  skeletons.push(...buildBoxSkeleton(40, 15, 920, 58, `💡 ${subject.toUpperCase()} · ${displayTopic}`, {
    strokeColor: PALETTE.primary,
    backgroundColor: PALETTE.bgSoftGreen,
    fontSize: 22,
    textColor: '#1b4d24',
    textAlign: 'center',
  }));

  // Central Topic Ellipse
  skeletons.push(...buildEllipseSkeleton(320, 95, 360, 105, `🌟 ${displayTopic}`, {
    backgroundColor: '#fff9db',
    strokeColor: '#f59f00',
    fontSize: 21,
    textColor: '#873800',
  }));

  const defaultSteps = visualSteps.length > 0 ? visualSteps : [
    { title: '1. Fundamentals', description: 'Core principles and definitions.' },
    { title: '2. Working Mechanism', description: 'How components interact in practice.' },
    { title: '3. Real-World Application', description: 'Practical takeaways and examples.' },
  ];

  const stepsToRender = defaultSteps.slice(0, 5);
  const count = stepsToRender.length;

  // Symmetrical card layout tailored to step count — cards AUTO-SIZE to their text
  let cardPositions: Array<{ x: number; y: number; w: number; minH: number }>;
  let arrowOrigins: Array<{ x: number; y: number }>;

  if (count === 1) {
    cardPositions = [{ x: 160, y: 240, w: 680, minH: 80 }];
    arrowOrigins = [{ x: 500, y: 200 }];
  } else if (count === 2) {
    cardPositions = [
      { x: 50, y: 240, w: 430, minH: 80 },
      { x: 520, y: 240, w: 430, minH: 80 },
    ];
    arrowOrigins = [
      { x: 420, y: 200 },
      { x: 580, y: 200 },
    ];
  } else if (count === 3) {
    cardPositions = [
      { x: 30, y: 240, w: 295, minH: 80 },
      { x: 352, y: 240, w: 295, minH: 80 },
      { x: 674, y: 240, w: 295, minH: 80 },
    ];
    arrowOrigins = [
      { x: 410, y: 200 },
      { x: 500, y: 200 },
      { x: 590, y: 200 },
    ];
  } else if (count === 4) {
    // 2×2 grid — first row at y=240, second row is placed after first row + gap (computed later)
    cardPositions = [
      { x: 30, y: 240, w: 460, minH: 80 },
      { x: 510, y: 240, w: 460, minH: 80 },
      { x: 30, y: 480, w: 460, minH: 80 },
      { x: 510, y: 480, w: 460, minH: 80 },
    ];
    arrowOrigins = [
      { x: 400, y: 200 },
      { x: 600, y: 200 },
      { x: 400, y: 200 },
      { x: 600, y: 200 },
    ];
  } else {
    // 5 cards: 3 on top row, 2 centered on bottom row
    cardPositions = [
      { x: 10, y: 240, w: 310, minH: 80 },
      { x: 345, y: 240, w: 310, minH: 80 },
      { x: 680, y: 240, w: 310, minH: 80 },
      { x: 160, y: 480, w: 310, minH: 80 },
      { x: 530, y: 480, w: 310, minH: 80 },
    ];
    arrowOrigins = [
      { x: 390, y: 200 },
      { x: 500, y: 200 },
      { x: 610, y: 200 },
      { x: 450, y: 200 },
      { x: 550, y: 200 },
    ];
  }

  const cardStyles = [
    { bg: '#e7f5ff', border: '#1971c2', titleColor: '#1864ab' },
    { bg: '#ebfbee', border: '#2b8a3e', titleColor: '#237032' },
    { bg: '#fff9db', border: '#f59f00', titleColor: '#d9480f' },
    { bg: '#f3f0ff', border: '#6741d9', titleColor: '#5f3dc4' },
    { bg: '#fff4e6', border: '#d9480f', titleColor: '#c92a2a' },
  ];

  stepsToRender.forEach((step, idx) => {
    const pos = cardPositions[idx];
    const style = cardStyles[idx % cardStyles.length];
    const origin = arrowOrigins[idx];

    // Clean description to sound educational
    let cleanDesc = (step.description || '')
      .replace(/^Draw\s+(a\s+|an\s+)?/i, '')
      .replace(/^(Show|Illustrate)\s+(a\s+|an\s+)?/i, '')
      .trim();
    if (cleanDesc) {
      cleanDesc = cleanDesc.charAt(0).toUpperCase() + cleanDesc.slice(1);
    }
    const bodyText = cleanDesc || step.description || '';

    // Step Title formatting: prefix with number if not present
    const stepTitle = /^\d+\./.test(step.title.trim())
      ? step.title.trim()
      : `${idx + 1}. ${step.title.trim()}`;

    // Font sizes scale with number of cards to stay readable and prominent
    const titleFontSize = count <= 2 ? 22 : count <= 3 ? 20 : 18;
    const bodyFontSize  = count <= 2 ? 19 : count <= 3 ? 17 : 16;
    const padX    = 22;
    const padTop  = 18;
    const padBot  = 16;
    const availableWidth = pos.w - padX * 2;

    // Wrap body text — strict 0.76 char-width factor for Virgil handwriting ensures zero overflow
    const maxChars = Math.max(8, Math.floor(availableWidth / (bodyFontSize * 0.76)));
    const wrappedBody = wrapTextToWidth(bodyText, maxChars);
    const bodyLines = wrappedBody ? wrappedBody.split('\n') : [];

    // Wrap title too so long titles never overflow
    const maxTitleChars = Math.max(8, Math.floor(availableWidth / (titleFontSize * 0.76)));
    const wrappedTitle = wrapTextToWidth(stepTitle, maxTitleChars);
    const titleLines = wrappedTitle.split('\n');

    // Auto-size card height: title + gap + body + padding
    const titleHeight = titleLines.length * Math.round(titleFontSize * 1.55);
    const titleGap    = 10;
    const bodyHeight  = bodyLines.length * Math.round(bodyFontSize * 1.55);
    const neededCardH = padTop + titleHeight + (bodyLines.length > 0 ? (titleGap + bodyHeight) : 0) + padBot;
    const actualCardH = Math.max(pos.minH, neededCardH);

    // 1. Card Container Box — HEIGHT IS AUTO-SIZED
    skeletons.push(...buildBoxSkeleton(pos.x, pos.y, pos.w, actualCardH, '', {
      backgroundColor: style.bg,
      strokeColor: style.border,
      roundness: 8,
      strokeWidth: 2,
    }));

    // 2. Card Title — strictly inside card, left-padded
    skeletons.push({
      type: 'text',
      id: uid('text'),
      x: pos.x + padX,
      y: pos.y + padTop,
      width: availableWidth,
      height: titleHeight,
      text: wrappedTitle,
      fontSize: titleFontSize,
      fontFamily: 1,
      strokeColor: style.titleColor,
      textAlign: 'left',
      verticalAlign: 'top',
    } as any);

    // 3. Card Explanation Body — strictly inside card, below title
    if (wrappedBody && wrappedBody.trim()) {
      skeletons.push({
        type: 'text',
        id: uid('text'),
        x: pos.x + padX,
        y: pos.y + padTop + titleHeight + titleGap,
        width: availableWidth,
        height: bodyHeight,
        text: wrappedBody.trim(),
        fontSize: bodyFontSize,
        fontFamily: 1,
        strokeColor: PALETTE.dark,
        textAlign: 'left',
        verticalAlign: 'top',
      } as any);
    }

    // 4. Connecting Arrow from Central Ellipse to Card top-center
    const cardTargetX = pos.x + Math.round(pos.w / 2);
    skeletons.push(...buildArrowSkeleton(
      origin.x,
      origin.y,
      cardTargetX,
      pos.y,
      '',
      { strokeColor: style.border, strokeWidth: 2.5 }
    ));

    steps.push({
      title: stepTitle,
      narration: `${stepTitle}: ${bodyText}`,
      elementCount: skeletons.length,
      focusIndices: [skeletons.length - (wrappedBody ? 3 : 2), skeletons.length - 1],
    });
  });

  const flatSkeletons = (skeletons as any).flat(Infinity);
  const finalElements = convertToExcalidrawElements(flatSkeletons, { regenerateIds: true });
  (finalElements as any).steps = steps;
  return finalElements;
}

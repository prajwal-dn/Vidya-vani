import React, { useEffect, useRef, useState, useCallback } from 'react';
import { Excalidraw } from '@excalidraw/excalidraw';
import '@excalidraw/excalidraw/index.css';
import { Maximize2, Trash2, Sparkles, Play, Pause, ChevronLeft, ChevronRight, Eye } from 'lucide-react';
import type { DiagramStep } from './excalidraw-generator';

export type ExcalidrawImperativeAPI = any;

export interface ExcalidrawBoardProps {
  elements: any[];
  isLoading?: boolean;
  topic?: string;
  subject?: string;
  onClear?: () => void;
  onSpeak?: (text: string, onEnd?: () => void) => void;
  onStopSpeech?: () => void;
}

export const ExcalidrawBoard: React.FC<ExcalidrawBoardProps> = ({
  elements,
  isLoading = false,
  topic = 'Classroom Whiteboard',
  subject = 'Learning',
  onClear,
  onSpeak,
  onStopSpeech,
}) => {
  const [excalidrawAPI, setExcalidrawAPI] = useState<ExcalidrawImperativeAPI | null>(null);
  const containerRef = useRef<HTMLDivElement>(null);

  // Progressive playback state
  const steps: DiagramStep[] = (elements as any)?.steps || [];
  const [currentStepIdx, setCurrentStepIdx] = useState<number>(-1); // -1 = show all
  const [isPlaying, setIsPlaying] = useState(false);
  const isPlayingRef = useRef(false);
  isPlayingRef.current = isPlaying;

  const currentStep = steps[currentStepIdx] || null;

  // Reveal elements and scroll camera to target
  const applyStep = useCallback((stepIdx: number, allEls: any[], api: any) => {
    if (!api || !allEls || allEls.length === 0) return;

    if (stepIdx < 0 || !steps[stepIdx]) {
      // Show all elements and zoom out
      api.updateScene({
        elements: allEls,
        appState: { viewBackgroundColor: '#fdfbf7' },
      });
      setTimeout(() => {
        try {
          api.scrollToContent(allEls, { fitToContent: true, animate: true, duration: 600 });
        } catch { /* bounds timing */ }
      }, 60);
      return;
    }

    const step = steps[stepIdx];
    const visibleCount = step.elementCount || allEls.length;
    const visibleElements = allEls.slice(0, visibleCount);

    api.updateScene({
      elements: visibleElements,
      appState: { viewBackgroundColor: '#fdfbf7' },
    });

    // Determine camera focus targets
    const focusTargets = (step.focusIndices && step.focusIndices.length > 0)
      ? step.focusIndices.map(i => allEls[i]).filter(Boolean)
      : visibleElements;

    setTimeout(() => {
      try {
        api.scrollToContent(focusTargets.length > 0 ? focusTargets : visibleElements, {
          fitToContent: true,
          animate: true,
          duration: 700,
        });
      } catch { /* bounds timing */ }
    }, 60);
  }, [steps]);

  // Progressive Readout Player
  const playStep = useCallback((stepIdx: number) => {
    if (!steps || steps.length === 0) return;
    if (stepIdx >= steps.length) {
      // Completed all steps - show complete board and zoom out
      setIsPlaying(false);
      setCurrentStepIdx(-1);
      applyStep(-1, elements, excalidrawAPI);
      return;
    }

    setCurrentStepIdx(stepIdx);
    applyStep(stepIdx, elements, excalidrawAPI);

    const step = steps[stepIdx];
    if (onSpeak && step.narration) {
      onSpeak(step.narration, () => {
        // When speech finishes, wait a brief beat and advance to next step
        if (isPlayingRef.current) {
          setTimeout(() => {
            if (isPlayingRef.current) {
              playStep(stepIdx + 1);
            }
          }, 900);
        }
      });
    }
  }, [steps, elements, excalidrawAPI, applyStep, onSpeak]);

  // When new elements arrive: start progressive playback automatically
  useEffect(() => {
    if (!excalidrawAPI || !elements || elements.length === 0) return;

    if (steps.length > 0) {
      setIsPlaying(true);
      playStep(0);
    } else {
      setCurrentStepIdx(-1);
      applyStep(-1, elements, excalidrawAPI);
    }
  }, [elements, excalidrawAPI]); // eslint-disable-line react-hooks/exhaustive-deps

  const handleTogglePlay = useCallback(() => {
    if (isPlaying) {
      setIsPlaying(false);
      onStopSpeech?.();
    } else {
      setIsPlaying(true);
      const nextIdx = currentStepIdx < 0 || currentStepIdx >= steps.length - 1 ? 0 : currentStepIdx;
      playStep(nextIdx);
    }
  }, [isPlaying, currentStepIdx, steps.length, playStep, onStopSpeech]);

  const handleNextStep = useCallback(() => {
    onStopSpeech?.();
    setIsPlaying(false);
    const nextIdx = currentStepIdx < steps.length - 1 ? currentStepIdx + 1 : currentStepIdx;
    setCurrentStepIdx(nextIdx);
    applyStep(nextIdx, elements, excalidrawAPI);
    if (steps[nextIdx] && onSpeak) {
      onSpeak(steps[nextIdx].narration);
    }
  }, [currentStepIdx, steps, elements, excalidrawAPI, applyStep, onSpeak, onStopSpeech]);

  const handlePrevStep = useCallback(() => {
    onStopSpeech?.();
    setIsPlaying(false);
    const prevIdx = currentStepIdx > 0 ? currentStepIdx - 1 : 0;
    setCurrentStepIdx(prevIdx);
    applyStep(prevIdx, elements, excalidrawAPI);
    if (steps[prevIdx] && onSpeak) {
      onSpeak(steps[prevIdx].narration);
    }
  }, [currentStepIdx, steps, elements, excalidrawAPI, applyStep, onSpeak, onStopSpeech]);

  const handleShowAll = useCallback(() => {
    onStopSpeech?.();
    setIsPlaying(false);
    setCurrentStepIdx(-1);
    applyStep(-1, elements, excalidrawAPI);
  }, [elements, excalidrawAPI, applyStep, onStopSpeech]);

  const handleClear = useCallback(() => {
    onStopSpeech?.();
    setIsPlaying(false);
    setCurrentStepIdx(-1);
    if (excalidrawAPI) {
      excalidrawAPI.resetScene();
    }
    onClear?.();
  }, [excalidrawAPI, onClear, onStopSpeech]);

  return (
    <div className="excalidraw-board-container" ref={containerRef}>
      {/* Board Top Header Toolbar */}
      <div className="board-top-toolbar">
        <div className="board-badge">
          <Sparkles size={15} className="sparkle-icon" />
          <span className="badge-subject">{subject}</span>
          <span className="badge-divider">·</span>
          <span className="badge-topic">{topic}</span>
        </div>

        {/* Step-by-Step Playback Controls */}
        <div className="board-controls-group">
          {steps.length > 0 && (
            <>
              <button
                className={`board-action-btn ${isPlaying ? 'playing' : 'primary-play'}`}
                onClick={handleTogglePlay}
                title={isPlaying ? 'Pause progressive teaching' : 'Play hand-drawn explanation'}
                type="button"
              >
                {isPlaying ? <Pause size={14} /> : <Play size={14} />}
                <span>{isPlaying ? 'Pause' : 'Play Lesson'}</span>
              </button>

              <div className="board-step-nav">
                <button
                  className="board-action-icon-btn"
                  onClick={handlePrevStep}
                  disabled={currentStepIdx <= 0}
                  title="Previous Step"
                  type="button"
                >
                  <ChevronLeft size={16} />
                </button>

                <div className="board-step-pill">
                  {currentStepIdx >= 0 && currentStep
                    ? `Step ${currentStepIdx + 1}/${steps.length} · ${currentStep.title}`
                    : `Complete Board (${steps.length} Steps)`}
                </div>

                <button
                  className="board-action-icon-btn"
                  onClick={handleNextStep}
                  disabled={currentStepIdx >= steps.length - 1}
                  title="Next Step"
                  type="button"
                >
                  <ChevronRight size={16} />
                </button>
              </div>

              <button
                className="board-action-btn"
                onClick={handleShowAll}
                title="Show entire whiteboard diagram"
                type="button"
              >
                <Eye size={14} />
                <span>Show All</span>
              </button>
            </>
          )}

          <button
            className="board-action-btn"
            onClick={handleShowAll}
            title="Fit diagram to screen"
            type="button"
          >
            <Maximize2 size={14} />
            <span>Fit View</span>
          </button>

          <button
            className="board-action-btn clear-btn"
            onClick={handleClear}
            title="Clear whiteboard"
            type="button"
          >
            <Trash2 size={14} />
            <span>Clear</span>
          </button>
        </div>
      </div>

      {/* Excalidraw Canvas Area */}
      <div className="excalidraw-canvas-frame">
        {isLoading && (
          <div className="board-loading-overlay">
            <div className="board-spinner" />
            <p>Teacher is writing and drawing hand-crafted explanation on the whiteboard…</p>
          </div>
        )}

        <Excalidraw
          excalidrawAPI={api => setExcalidrawAPI(api)}
          theme="light"
          initialData={{
            appState: {
              viewBackgroundColor: '#fdfbf7',
              currentItemStrokeColor: '#245b48',
              currentItemBackgroundColor: '#ebfbee',
              currentItemRoughness: 1,
              currentItemStrokeWidth: 2,
              currentItemFontFamily: 1, // Virgil handwriting font
            },
          }}
          UIOptions={{
            canvasActions: {
              changeViewBackgroundColor: false,
              clearCanvas: false,
              loadScene: false,
              saveToActiveFile: false,
              toggleTheme: false,
              export: { saveFileToDisk: true },
            },
          }}
        />
      </div>
    </div>
  );
};

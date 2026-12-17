"use client"

import * as React from "react"
import {
  ArrowLeft,
  ArrowRight,
  BookOpen,
  Eraser,
  FastForward,
  Highlighter,
  MousePointer2,
  Pause,
  PenLine,
  Play,
  Rewind,
  RotateCcw,
  Subtitles,
} from "lucide-react"
import type { Player, PlayerSnapshot } from "./player"
import type { BoardElement, Clip } from "./schema"
import { clamp, formatTime, visibleAt } from "./timeline"
import { Whiteboard, type InkStroke, type Tool } from "./whiteboard"
import { Captions } from "./captions"

const SPEEDS = [0.75, 1, 1.25, 1.5, 2]

type Props = {
  player: Player
  snap: PlayerSnapshot
  clip: Clip | null
  isFollowup?: boolean
  savedTime?: number | null
  onBackToLesson?: () => void
  onExplain: (el: BoardElement) => void
  ink: Record<string, InkStroke[]>
  setInk: React.Dispatch<React.SetStateAction<Record<string, InkStroke[]>>>
  captions: boolean
  setCaptions: React.Dispatch<React.SetStateAction<boolean>>
}

export function BoardStage({
  player,
  snap,
  clip,
  isFollowup,
  savedTime,
  onBackToLesson,
  onExplain,
  ink,
  setInk,
  captions,
  setCaptions,
}: Props) {
  const [tool, setTool] = React.useState<Tool>("pointer")
  const [showSpeedMenu, setShowSpeedMenu] = React.useState(false)
  const timelineBarRef = React.useRef<HTMLDivElement>(null)

  const { board, items } = React.useMemo(
    () => visibleAt(snap.timeline, snap.time),
    [snap.timeline, snap.time]
  )
  const chapter = snap.timeline.chapters[Math.max(0, board)]
  const inkKey = `${snap.clipId || "default"}:${board}`
  const boardInk = ink[inkKey] ?? []
  const playing = snap.status === "playing"
  const loading = snap.status === "buffering"

  // Keyboard navigation
  React.useEffect(() => {
    const handleKey = (e: KeyboardEvent) => {
      const target = e.target as HTMLElement
      if (target.closest("input, textarea, select") || e.metaKey || e.ctrlKey || e.altKey) return
      if (e.code === "Space") {
        e.preventDefault()
        player.toggle()
      } else if (e.key === "ArrowRight") {
        player.seek(snap.time + 5)
      } else if (e.key === "ArrowLeft") {
        player.seek(snap.time - 5)
      } else if (e.key.toLowerCase() === "r") {
        player.restart()
      } else if (e.key.toLowerCase() === "c") {
        setCaptions((prev) => !prev)
      }
    }
    window.addEventListener("keydown", handleKey)
    return () => window.removeEventListener("keydown", handleKey)
  }, [player, snap.time, setCaptions])

  const handleTimelineClick = (e: React.MouseEvent<HTMLDivElement>) => {
    const bar = timelineBarRef.current
    if (!bar || snap.timeline.total <= 0) return
    const rect = bar.getBoundingClientRect()
    const fraction = clamp((e.clientX - rect.left) / rect.width, 0, 1)
    player.seek(fraction * snap.timeline.total)
  }

  return (
    <div className="chalk-board-stage">
      {/* Top Header / Toolbar */}
      <div className="chalk-stage-toolbar">
        <div className="chalk-stage-meta">
          {isFollowup && onBackToLesson && (
            <button
              className="chalk-back-lesson-btn"
              onClick={onBackToLesson}
              title="Return to the original lesson at saved position"
            >
              <ArrowLeft size={14} /> Resume Lesson {savedTime !== null && savedTime !== undefined ? `(${formatTime(savedTime)})` : ""}
            </button>
          )}
          <span className="chalk-chapter-badge">
            {chapter ? chapter.title.toUpperCase() : "WHITEBOARD"}
          </span>
          <strong className="chalk-title-text" title={clip?.title || "Classroom Whiteboard"}>
            {clip?.title || "Ask a question to begin"}
          </strong>
        </div>

        {/* Ink / Whiteboard Drawing Tools */}
        <div className="chalk-tools-group">
          <button
            className={`chalk-tool-btn ${tool === "pointer" ? "active" : ""}`}
            onClick={() => setTool("pointer")}
            title="Pointer — Click any element on board to ask a question"
            aria-label="Pointer"
          >
            <MousePointer2 size={16} />
          </button>
          <button
            className={`chalk-tool-btn ${tool === "pen" ? "active" : ""}`}
            onClick={() => setTool("pen")}
            title="Pen — Draw freehand notes"
            aria-label="Pen"
          >
            <PenLine size={16} />
          </button>
          <button
            className={`chalk-tool-btn ${tool === "highlighter" ? "active" : ""}`}
            onClick={() => setTool("highlighter")}
            title="Highlighter — Highlight board details"
            aria-label="Highlighter"
          >
            <Highlighter size={16} />
          </button>
          {boardInk.length > 0 && (
            <button
              className="chalk-tool-btn clear-ink"
              onClick={() => setInk((m) => ({ ...m, [inkKey]: [] }))}
              title="Clear drawings"
              aria-label="Clear drawings"
            >
              <Eraser size={16} />
            </button>
          )}
        </div>
      </div>

      {/* SVG Canvas Area */}
      <div className="chalk-canvas-container">
        {clip && (
          <Whiteboard
            items={items}
            tool={tool}
            ink={boardInk}
            onInk={(stroke) =>
              setInk((prev) => ({
                ...prev,
                [inkKey]: [...(prev[inkKey] ?? []), stroke],
              }))
            }
            onElementClick={(el) => {
              player.pause()
              onExplain(el)
            }}
          />
        )}

        {!clip && (
          <div className="chalk-empty">
            <BookOpen size={44} />
            <strong>Your Chalk lesson will appear here</strong>
            <span>Select a curriculum topic, type a question, or upload learning material.</span>
          </div>
        )}
      </div>

      {/* Captions View (Karaoke sync) */}
      {captions && clip && (
        <Captions snap={snap} segments={clip.segments} />
      )}

      {/* Full Player Controls */}
      <div className="chalk-player-controls">
        {/* Interactive Scrubbable Timeline */}
        <div
          ref={timelineBarRef}
          className="chalk-timeline-bar"
          onClick={handleTimelineClick}
          role="slider"
          aria-label="Lesson Timeline"
          aria-valuemin={0}
          aria-valuemax={snap.timeline.total}
          aria-valuenow={snap.time}
        >
          <div
            className="chalk-timeline-progress"
            style={{
              width: `${snap.timeline.total > 0 ? Math.min(100, (snap.time / snap.timeline.total) * 100) : 0}%`,
            }}
          />
          {snap.timeline.chapters.map((ch, idx) => (
            <div
              key={idx}
              className="chalk-chapter-marker"
              style={{
                left: `${snap.timeline.total > 0 ? (ch.start / snap.timeline.total) * 100 : 0}%`,
              }}
              title={`${ch.title} (${formatTime(ch.start)})`}
            />
          ))}
        </div>

        {/* Transport Actions */}
        <div className="chalk-transport-row">
          <button
            className="chalk-play-toggle"
            onClick={() => player.toggle()}
            disabled={!clip || (!snap.available && snap.status === "idle")}
            aria-label={playing ? "Pause" : "Play"}
            title={playing ? "Pause (Space)" : "Play (Space)"}
          >
            {loading ? (
              <span className="chalk-spinner" />
            ) : playing ? (
              <Pause size={18} fill="currentColor" />
            ) : (
              <Play size={18} fill="currentColor" />
            )}
          </button>

          <button
            className="chalk-btn-icon"
            onClick={() => player.seek(snap.time - 5)}
            disabled={!clip || snap.time <= 0}
            title="Back 5 seconds (Left Arrow)"
            aria-label="Back 5 seconds"
          >
            <Rewind size={16} />
          </button>

          <button
            className="chalk-btn-icon"
            onClick={() => player.seek(snap.time + 5)}
            disabled={!clip || snap.time >= snap.timeline.total}
            title="Forward 5 seconds (Right Arrow)"
            aria-label="Forward 5 seconds"
          >
            <FastForward size={16} />
          </button>

          <button
            className="chalk-btn-icon"
            onClick={() => player.step("prev")}
            disabled={!clip || snap.seg <= 0}
            title="Previous section"
            aria-label="Previous section"
          >
            <ArrowLeft size={16} />
          </button>

          <button
            className="chalk-btn-icon"
            onClick={() => player.step("next")}
            disabled={!clip || snap.seg >= snap.timeline.segStarts.length - 1}
            title="Next section"
            aria-label="Next section"
          >
            <ArrowRight size={16} />
          </button>

          {/* Time Display */}
          <div className="chalk-time-display">
            <span>{formatTime(snap.time)}</span>
            <span className="chalk-time-divider">/</span>
            <span>{formatTime(snap.timeline.total)}</span>
          </div>

          {/* Right Controls */}
          <div className="chalk-controls-right">
            {/* Speed Selector */}
            <div className="chalk-speed-container">
              <button
                className="chalk-speed-btn"
                onClick={() => setShowSpeedMenu((prev) => !prev)}
                title="Playback Speed"
                aria-label={`Playback speed ${snap.rate}x`}
              >
                {snap.rate}x
              </button>
              {showSpeedMenu && (
                <div className="chalk-speed-dropdown">
                  {SPEEDS.map((s) => (
                    <button
                      key={s}
                      className={`chalk-speed-item ${snap.rate === s ? "active" : ""}`}
                      onClick={() => {
                        player.setRate(s)
                        setShowSpeedMenu(false)
                      }}
                    >
                      {s}x {s === 1 ? "(Normal)" : ""}
                    </button>
                  ))}
                </div>
              )}
            </div>

            {/* Captions Toggle */}
            <button
              className={`chalk-btn-icon ${captions ? "active" : ""}`}
              onClick={() => setCaptions((prev) => !prev)}
              title="Toggle Captions (C)"
              aria-label="Toggle Captions"
            >
              <Subtitles size={16} />
            </button>

            {/* Restart Lesson */}
            <button
              className="chalk-btn-icon"
              onClick={() => player.restart()}
              disabled={!clip}
              title="Restart lesson (R)"
              aria-label="Restart lesson"
            >
              <RotateCcw size={16} />
            </button>
          </div>
        </div>
      </div>
    </div>
  )
}


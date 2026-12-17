/**
 * Synchronized playback clock for Chalk whiteboard and voice in VIDYA VANI.
 *
 * Adapted from Chalk (c) 2026 Neeraj Sharma (MIT License).
 * Provides play, pause, resume, seek, scrub, rate, and segment sync.
 */

import type { Segment } from "./schema"
import { buildTimeline, clamp, estimateDuration, segmentAt, type Timeline } from "./timeline"
import { AiVoice, BrowserVoice, VoiceUnavailableError, type VoiceEngine } from "./voice"

export type PlayerStatus = "idle" | "playing" | "paused" | "buffering" | "ended"
export type VoiceKind = "ai" | "browser"

export type PlayerSnapshot = {
  clipId: string | null
  status: PlayerStatus
  time: number
  seg: number
  rate: number
  voice: VoiceKind
  available: number
  done: boolean
  timeline: Timeline
  playableEnd: number
}

type Listener = () => void

export class Player {
  private segments: Segment[] = []
  private available = 0
  private done = false
  private clipId: string | null = null
  private status: PlayerStatus = "idle"
  private time = 0
  private seg = 0
  private rate = 1
  private voiceKind: VoiceKind = "ai"
  private ai: VoiceEngine = new AiVoice()
  private browser: VoiceEngine = new BrowserVoice()
  private token = 0
  private raf = 0
  private timeline: Timeline = buildTimeline([], [])
  private snapshot: PlayerSnapshot
  private listeners = new Set<Listener>()
  private savedTimes = new Map<string, number>()
  private wantPlay = false
  private onNotice?: (msg: string) => void

  constructor(engines?: { ai?: VoiceEngine; browser?: VoiceEngine }) {
    if (engines?.ai) this.ai = engines.ai
    if (engines?.browser) this.browser = engines.browser
    this.snapshot = this.makeSnapshot()
  }

  setNoticeHandler(fn: (msg: string) => void) {
    this.onNotice = fn
  }

  setLanguage(lang: "Kannada" | "English") {
    this.ai.setLanguage?.(lang)
    this.browser.setLanguage?.(lang)
  }

  subscribe = (l: Listener) => {
    this.listeners.add(l)
    return () => {
      this.listeners.delete(l)
    }
  }

  getSnapshot = () => this.snapshot

  private emit() {
    this.snapshot = this.makeSnapshot()
    this.listeners.forEach((l) => l())
  }

  private makeSnapshot(): PlayerSnapshot {
    const end = this.available > 0 && this.timeline.segStarts.length >= this.available
      ? (this.timeline.segStarts[this.available - 1] ?? 0) + (this.timeline.segDurs[this.available - 1] ?? 0)
      : 0
    return {
      clipId: this.clipId,
      status: this.status,
      time: this.time,
      seg: this.seg,
      rate: this.rate,
      voice: this.voiceKind,
      available: this.available,
      done: this.done,
      timeline: this.timeline,
      playableEnd: end,
    }
  }

  private get engine(): VoiceEngine {
    return this.voiceKind === "ai" ? this.ai : this.browser
  }

  load(clipId: string, segments: Segment[], done: boolean, opts: { autoplay?: boolean; initialTime?: number } = {}) {
    if (this.clipId === clipId) return this.setContent(segments, done)
    if (this.clipId) this.savedTimes.set(this.clipId, this.time)
    this.halt()
    this.clipId = clipId
    this.segments = []
    this.available = 0
    this.done = false
    this.time = opts.initialTime ?? (this.savedTimes.get(clipId) ?? 0)
    this.status = "idle"
    this.wantPlay = !!opts.autoplay
    this.setContent(segments, done)
  }

  setContent(segments: Segment[], done: boolean) {
    const prevAvailable = this.available
    this.segments = segments
    this.done = done
    this.available = done ? segments.length : Math.max(0, segments.length - 1)
    this.rebuild()
    this.prefetch()

    if (this.available > prevAvailable) {
      if (this.status === "buffering") this.startAt(this.time)
      else if (this.wantPlay && this.status === "idle") {
        this.wantPlay = false
        this.startAt(this.time)
      }
    }
    if (done && this.status === "buffering" && this.seg >= this.available) {
      this.status = this.available ? "ended" : "idle"
    }
    this.emit()
  }

  private rebuild() {
    const durs = this.segments.map((s, i) =>
      i < this.available ? this.engine.durationOf(s.narration) ?? estimateDuration(s.narration) : estimateDuration(s.narration)
    )
    this.timeline = buildTimeline(this.segments, durs)
  }

  private requested = new Set<string>()
  private inflight = 0

  private prefetch() {
    if (this.voiceKind !== "ai") return
    const from = segmentAt(this.timeline, this.time)
    const order = [
      ...Array.from({ length: Math.max(0, this.available - from) }, (_, k) => from + k),
      ...Array.from({ length: Math.min(from, this.available) }, (_, k) => k),
    ]
    for (const i of order) {
      if (this.inflight >= 2) return
      const text = this.segments[i]?.narration
      if (!text || this.requested.has(text)) continue
      this.requested.add(text)
      this.inflight++
      this.ai
        .prepare(text)
        .then(() => {
          this.rebuild()
          this.emit()
        })
        .catch((err) => {
          this.requested.delete(text)
          if (err instanceof VoiceUnavailableError) this.fallbackToBrowser()
        })
        .finally(() => {
          this.inflight--
          this.prefetch()
        })
    }
  }

  play() {
    if (this.status === "playing" || this.status === "buffering") return
    if (!this.available) {
      this.wantPlay = true
      return
    }
    const t = this.status === "ended" ? 0 : this.time
    this.startAt(t)
  }

  pause() {
    this.wantPlay = false
    if (this.status !== "playing" && this.status !== "buffering") return
    this.halt()
    this.status = "paused"
    this.emit()
  }

  toggle() {
    if (this.status === "playing" || this.status === "buffering") this.pause()
    else this.play()
  }

  restart() {
    this.seek(0, true)
  }

  seek(t: number, forcePlay = false) {
    const wasPlaying = this.status === "playing" || this.status === "buffering"
    const end = this.snapshot.playableEnd || this.timeline.total
    t = clamp(t, 0, Math.max(0, end - 0.05))
    this.halt()
    this.time = t
    this.seg = segmentAt(this.timeline, t)
    if (wasPlaying || forcePlay) this.startAt(t)
    else {
      if (this.status === "ended") this.status = "paused"
      this.emit()
    }
  }

  seekRelative(delta: number) {
    this.seek(this.time + delta)
  }

  step(direction: "prev" | "next") {
    if (!this.timeline.segStarts.length) return
    const current = segmentAt(this.timeline, this.time)
    const target = direction === "prev" ? Math.max(0, current - 1) : Math.min(this.timeline.segStarts.length - 1, current + 1)
    const t = this.timeline.segStarts[target] ?? 0
    this.seek(t)
  }

  scrub(t: number) {
    this.halt()
    if (this.status === "playing" || this.status === "buffering") this.status = "paused"
    this.time = clamp(t, 0, this.timeline.total)
    this.seg = segmentAt(this.timeline, this.time)
    this.emit()
  }

  setRate(rate: number) {
    this.rate = rate
    if (this.status === "playing") {
      this.engine.setRate(rate)
    }
    this.emit()
  }

  setVoice(kind: VoiceKind) {
    if (kind === this.voiceKind) return
    const wasPlaying = this.status === "playing" || this.status === "buffering"
    this.halt()
    this.voiceKind = kind
    this.rebuild()
    this.prefetch()
    if (wasPlaying) this.startAt(Math.min(this.time, this.timeline.total))
    else this.emit()
  }

  destroy() {
    this.halt()
    this.listeners.clear()
  }

  private halt() {
    this.token++
    if (typeof cancelAnimationFrame !== "undefined") {
      cancelAnimationFrame(this.raf)
    }
    this.ai.stop()
    this.browser.stop()
  }

  private fallbackToBrowser() {
    if (this.voiceKind === "browser") return
    this.onNotice?.("AI voice is unavailable; using browser voice narration.")
    this.setVoice("browser")
  }

  private async startAt(t: number) {
    this.halt()
    const tok = this.token
    let seg = segmentAt(this.timeline, t)
    if (t >= (this.timeline.segStarts[seg] ?? 0) + (this.timeline.segDurs[seg] ?? 0) - 0.01) seg++
    this.seg = seg
    this.time = t

    if (seg >= this.available) {
      this.status = this.done ? "ended" : "buffering"
      this.emit()
      return
    }

    const offset = Math.max(0, t - (this.timeline.segStarts[seg] ?? 0))
    const text = this.segments[seg].narration
    this.status = "buffering"
    this.emit()
    this.prefetch()

    try {
      await this.engine.start(text, offset, this.rate, () => {
        if (tok === this.token) this.onSegmentEnd(seg)
      })
    } catch (err) {
      if (tok !== this.token) return
      if (err instanceof VoiceUnavailableError || this.voiceKind === "ai") {
        if (this.voiceKind === "ai") {
          this.fallbackToBrowser()
          return
        }
      }
      this.status = "paused"
      this.emit()
      return
    }

    if (tok !== this.token) return
    this.rebuild()
    this.status = "playing"
    this.emit()
    this.loop(tok, seg)
  }

  private loop(tok: number, seg: number) {
    if (typeof requestAnimationFrame === "undefined") return
    const step = () => {
      if (tok !== this.token) return
      const pos = this.engine.position()
      const start = this.timeline.segStarts[seg] ?? 0
      const dur = this.timeline.segDurs[seg] ?? 0
      this.time = start + Math.min(pos, dur)
      this.seg = seg
      this.emit()
      if (typeof requestAnimationFrame !== "undefined") {
        this.raf = requestAnimationFrame(step)
      }
    }
    this.raf = requestAnimationFrame(step)
  }

  private onSegmentEnd(seg: number) {
    const next = seg + 1
    const nextStart = this.timeline.segStarts[next] ?? this.timeline.total
    if (next < this.available) {
      this.startAt(nextStart)
      return
    }
    this.halt()
    this.time = nextStart
    if (this.done) {
      this.status = "ended"
      this.time = this.timeline.total
    } else {
      this.status = "buffering"
      this.seg = next
    }
    this.emit()
  }
}

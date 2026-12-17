/**
 * Narration voice engines for Chalk whiteboard tutor in VIDYA VANI.
 *
 * Adapted from Chalk (c) 2026 Neeraj Sharma (MIT License).
 * Integrated with VIDYA VANI speech synthesis and browser voices.
 */

import { estimateDuration } from "./timeline"
import { selectTeacherVoice } from "../speech"

export class VoiceUnavailableError extends Error {}

export interface VoiceEngine {
  readonly kind: "ai" | "browser"
  durationOf(text: string): number | undefined
  prepare(text: string): Promise<number | undefined>
  start(text: string, offset: number, rate: number, onEnd: () => void): Promise<void>
  stop(): void
  position(): number
  setRate(rate: number): void
  setLanguage?(lang: "Kannada" | "English"): void
}

type Prepared = { url: string; duration: number }

function measure(url: string): Promise<number> {
  return new Promise((resolve) => {
    if (typeof Audio === "undefined") {
      resolve(3)
      return
    }
    try {
      const a = new Audio()
      a.preload = "metadata"
      a.src = url
      a.onloadedmetadata = () => {
        resolve(isFinite(a.duration) && a.duration > 0 ? a.duration : 3)
      }
      a.onerror = () => resolve(3)
    } catch {
      resolve(3)
    }
  })
}

export class AiVoice implements VoiceEngine {
  readonly kind = "ai" as const
  private cache = new Map<string, Promise<Prepared>>()
  private durations = new Map<string, number>()
  private el: HTMLAudioElement | null = null
  private currentUrl = ""
  private ended = () => {}
  private speakingLanguage: "Kannada" | "English" = "English"

  setLanguage(lang: "Kannada" | "English") {
    this.speakingLanguage = lang
  }

  private audio() {
    if (!this.el) {
      if (typeof Audio === "undefined") {
        throw new VoiceUnavailableError("Audio element not available")
      }
      this.el = new Audio()
      this.el.preload = "auto"
      this.el.addEventListener("ended", () => this.ended())
    }
    return this.el
  }

  durationOf(text: string) {
    return this.durations.get(text)
  }

  prepare(text: string) {
    return this.load(text).then((p) => p.duration).catch(() => undefined)
  }

  private load(text: string): Promise<Prepared> {
    if (typeof window === "undefined" || typeof Audio === "undefined") {
      return Promise.reject(new VoiceUnavailableError("Audio not available"))
    }
    let p = this.cache.get(text)
    if (!p) {
      p = (async () => {
        const res = await fetch("/api/speech/tts", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ text, language: this.speakingLanguage }),
        })
        if (res.status === 503 || res.status === 404 || !res.ok) {
          throw new VoiceUnavailableError("AI voice unavailable")
        }
        const blob = await res.blob()
        const url = URL.createObjectURL(blob)
        const duration = await measure(url)
        this.durations.set(text, duration)
        return { url, duration }
      })()
      p.catch(() => this.cache.delete(text))
      this.cache.set(text, p)
    }
    return p
  }

  async start(text: string, offset: number, rate: number, onEnd: () => void) {
    const { url } = await this.load(text)
    const el = this.audio()
    this.ended = onEnd
    if (this.currentUrl !== url) {
      this.currentUrl = url
      el.src = url
    }
    el.playbackRate = rate
    el.currentTime = Math.max(0, offset)
    await el.play()
  }

  stop() {
    if (this.el) {
      this.el.pause()
      this.ended = () => {}
    }
  }

  position() {
    return this.el?.currentTime ?? 0
  }

  setRate(rate: number) {
    if (this.el) this.el.playbackRate = rate
  }
}

export class BrowserVoice implements VoiceEngine {
  readonly kind = "browser" as const
  private utterance: SpeechSynthesisUtterance | null = null
  private startTime = 0
  private rate = 1
  private ended = () => {}
  private estimatedDuration = 0
  private speakingLanguage: "Kannada" | "English" = "English"

  setLanguage(lang: "Kannada" | "English") {
    this.speakingLanguage = lang
  }

  durationOf(text: string) {
    return estimateDuration(text)
  }

  prepare(text: string) {
    return Promise.resolve(estimateDuration(text))
  }

  start(text: string, offset: number, rate: number, onEnd: () => void): Promise<void> {
    this.stop()
    this.rate = rate
    this.ended = onEnd
    this.estimatedDuration = estimateDuration(text)

    if (typeof window === "undefined" || !("speechSynthesis" in window)) {
      return Promise.reject(new VoiceUnavailableError("Browser speech not supported"))
    }

    return new Promise((resolve, reject) => {
      window.speechSynthesis.cancel()

      const u = new SpeechSynthesisUtterance(text)
      this.utterance = u
      const voices = window.speechSynthesis.getVoices()
      const selection = selectTeacherVoice(voices, this.speakingLanguage)
      if (selection.voice) u.voice = selection.voice
      u.lang = this.speakingLanguage === "Kannada" ? "kn-IN" : "en-IN"
      u.rate = Math.max(0.5, Math.min(2, rate * (this.speakingLanguage === "Kannada" ? 0.9 : 0.95)))
      u.pitch = 1.04

      let started = false
      u.onstart = () => {
        started = true
        this.startTime = performance.now() - (offset / rate) * 1000
        resolve()
      }

      u.onend = () => {
        this.utterance = null
        this.ended()
      }

      u.onerror = (e) => {
        this.utterance = null
        if (!started && e.error !== "canceled") {
          reject(new Error(`Speech failed: ${e.error}`))
        }
      }

      window.speechSynthesis.speak(u)

      // Fallback if onstart takes a moment
      setTimeout(() => {
        if (!started) {
          this.startTime = performance.now()
          resolve()
        }
      }, 50)
    })
  }

  stop() {
    if (typeof window !== "undefined" && "speechSynthesis" in window) {
      window.speechSynthesis.cancel()
    }
    this.utterance = null
    this.ended = () => {}
  }

  position() {
    if (!this.utterance) return 0
    const elapsedSec = (performance.now() - this.startTime) / 1000
    return Math.min(this.estimatedDuration, Math.max(0, elapsedSec * this.rate))
  }

  setRate(rate: number) {
    this.rate = rate
  }
}

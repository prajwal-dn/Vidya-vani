"use client"

import * as React from "react"
import type { PlayerSnapshot } from "./player"
import type { Segment } from "./schema"
import { wordIndexAt } from "./timeline"

/**
 * Karaoke-style caption of the Chalk narration, highlighting spoken words.
 *
 * Adapted from Chalk (c) 2026 Neeraj Sharma (MIT License).
 */
export function Captions({ snap, segments }: { snap: PlayerSnapshot; segments: Segment[] }) {
  const seg = segments[Math.min(snap.seg, segments.length - 1)]
  const words = React.useMemo(() => seg?.narration.split(/\s+/).filter(Boolean) ?? [], [seg])
  if (!seg || snap.seg >= snap.available || snap.status === "idle") return null

  const start = snap.timeline.segStarts[snap.seg] ?? 0
  const dur = snap.timeline.segDurs[snap.seg] ?? 1
  const frac = Math.min(1, Math.max(0, (snap.time - start) / dur))
  const current = snap.status === "ended" ? words.length : wordIndexAt(words, frac)

  return (
    <div className="chalk-captions" aria-live="off">
      <p>
        {words.map((w, i) => (
          <span
            key={i}
            className={`caption-word ${i <= current ? "spoken" : "upcoming"}`}
          >
            {w}{" "}
          </span>
        ))}
      </p>
    </div>
  )
}


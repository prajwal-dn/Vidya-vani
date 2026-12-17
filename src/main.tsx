import React, { useEffect, useMemo, useRef, useState } from 'react';
import ReactDOM, { type Root } from 'react-dom/client';
import { Canvas, useFrame } from '@react-three/fiber';
import { ContactShadows, Environment } from '@react-three/drei';
import {
  ArrowLeft, ArrowRight, BookOpen, ChevronRight, GraduationCap,
  Mic, Paperclip, Pause, Play, RotateCcw, Send, Sparkles, Volume2, X
} from 'lucide-react';
import * as THREE from 'three';
import { askTutor, TutorHistoryMessage, TutorVisualStep } from './tutorApi';
import { prepareSpeechText, selectTeacherVoice, teacherVoiceNotice } from './speech';
import { synthesizeSpeech as requestSpeechAudio, transcribeAudio } from './speechApi';
import { ExcalidrawBoard } from './excalidraw-board';
import { generateSubjectDiagram, convertChalkClipToExcalidraw } from './excalidraw-generator';
import { Player, type PlayerSnapshot } from './chalk/player';
import { clipSchema, type BoardElement, type Clip } from './chalk/schema';
import type { InkStroke } from './chalk/whiteboard';
import { buildTimeline, estimateDuration, formatTime, visibleAt } from './chalk/timeline';
import './styles.css';

declare global {
  interface Window {
    vidyaVaniRoot?: Root;
  }
}

type Screen = 'landing' | 'onboarding' | 'dashboard' | 'classroom';
type TeacherState = 'idle' | 'speaking' | 'listening' | 'thinking';
const KANNADA_ENABLED = import.meta.env.VITE_KANNADA_ENABLED === 'true';
interface Profile {
  name: string; preferredName: string; classLevel: number;
  medium: 'Kannada' | 'English'; speaking: 'Kannada' | 'English';
  subtitles: 'Kannada' | 'English' | 'None';
}
interface CurriculumBook {
  textbook_id: string;
  title: string;
  subject: string;
  source_url: string;
  part: number | null;
  listing_status?: string;
  chapter_contents_status?: string;
  authorization_status: string;
  import_status: string;
  chapters: CurriculumChapter[];
  chapters_available: boolean;
  unverified_chapter_count: number;
  supplementary_mode_allowed?: boolean;
}
interface CurriculumChapter {
  chapter_id?: string;
  chapter_number?: number;
  title: string;
  verified?: boolean;
  topics: CurriculumTopic[];
  topics_available?: boolean;
  unverified_topic_count?: number;
}
interface CurriculumTopic {
  topic_id: string;
  title: string;
  verified?: boolean;
}
const defaultProfile: Profile = {
  name: '', preferredName: '', classLevel: 7, medium: 'English',
  speaking: 'English', subtitles: 'English',
};
function readProfile(): Profile {
  try {
    const saved = { ...defaultProfile, ...JSON.parse(localStorage.getItem('vidya-vani-profile') || '{}') };
    return KANNADA_ENABLED ? saved : { ...saved, medium: 'English', speaking: 'English', subtitles: 'English' };
  }
  catch { return defaultProfile; }
}

function ProceduralTeacher({ state }: { state: TeacherState }) {
  const group = useRef<THREE.Group>(null);
  const mouth = useRef<THREE.Mesh>(null);
  const pointerArm = useRef<THREE.Group>(null);
  const gestureArm = useRef<THREE.Group>(null);
  const leftEye = useRef<THREE.Mesh>(null);
  const rightEye = useRef<THREE.Mesh>(null);
  const pallu = useMemo(() => {
    const shape = new THREE.Shape();
    shape.moveTo(-0.43, 0.36);
    shape.lineTo(-0.16, 0.28);
    shape.lineTo(0.62, -1.54);
    shape.lineTo(0.4, -1.68);
    shape.lineTo(0.13, -1.55);
    shape.lineTo(-0.37, -0.12);
    shape.closePath();
    return shape;
  }, []);
  const palluBorder = useMemo(() => {
    const shape = new THREE.Shape();
    shape.moveTo(-0.43, 0.36);
    shape.lineTo(-0.16, 0.28);
    shape.lineTo(0.62, -1.54);
    shape.lineTo(0.51, -1.62);
    shape.lineTo(0.4, -1.51);
    shape.lineTo(-0.27, 0.13);
    shape.lineTo(-0.43, 0.24);
    shape.closePath();
    return shape;
  }, []);
  useFrame(({ clock }) => {
    const t = clock.elapsedTime;
    const blinkPhase = t % 4.1;
    const blink = blinkPhase > 3.92 ? 0.1 : 1;
    if (group.current) {
      group.current.position.y = Math.sin(t * 1.2) * 0.018 - 0.15;
      group.current.rotation.y = state === 'listening' ? -0.16 : Math.sin(t * 0.35) * 0.025;
    }
    if (leftEye.current) leftEye.current.scale.y = blink * 0.085;
    if (rightEye.current) rightEye.current.scale.y = blink * 0.085;
    if (mouth.current) mouth.current.scale.y = state === 'speaking' ? 0.025 + (Math.sin(t * 11) + 1) * 0.035 : 0.018;
    if (pointerArm.current) pointerArm.current.rotation.z = state === 'speaking' ? -0.16 + Math.sin(t * 2.4) * 0.08 : -0.08;
    if (gestureArm.current) {
      gestureArm.current.rotation.z = state === 'listening'
        ? -0.4
        : state === 'speaking' ? 0.16 + Math.sin(t * 2.2) * 0.14 : Math.sin(t * 0.7) * 0.025;
    }
  });
  return (
    <group ref={group} position={[0.05, -0.15, 0]} scale={0.9}>
      <mesh position={[0, -0.93, 0]} scale={[0.78, 1.5, 0.42]} castShadow>
        <capsuleGeometry args={[0.48, 1.35, 8, 16]} /><meshStandardMaterial color="#e9ce94" roughness={0.82} />
      </mesh>
      <mesh position={[0, -1.28, 0.04]}>
        <coneGeometry args={[0.48, 1.75, 32]} /><meshStandardMaterial color="#ead6a8" roughness={0.82} />
      </mesh>
      <mesh position={[0, -0.27, 0.1]} scale={[0.58, 0.39, 0.4]}>
        <sphereGeometry args={[0.75, 24, 20]} /><meshStandardMaterial color="#ee841d" roughness={0.68} />
      </mesh>
      <mesh position={[0, -0.18, 0.45]}><shapeGeometry args={[pallu]} /><meshStandardMaterial color="#e4bd7d" side={THREE.DoubleSide} roughness={0.78} /></mesh>
      <mesh position={[0, -0.18, 0.46]}><shapeGeometry args={[palluBorder]} /><meshStandardMaterial color="#8f4e2d" side={THREE.DoubleSide} roughness={0.72} /></mesh>
      <mesh position={[0.04, -0.18, 0.47]} rotation={[0, 0, -0.4]} scale={[0.035, 0.82, 0.025]}>
        <capsuleGeometry args={[0.12, 1.25, 4, 8]} /><meshStandardMaterial color="#d29b53" />
      </mesh>
      <mesh position={[0, 0.43, 0]} scale={[0.54, 0.61, 0.44]} castShadow>
        <sphereGeometry args={[0.75, 32, 32]} /><meshStandardMaterial color="#b76e48" roughness={0.68} />
      </mesh>
      <mesh position={[0, 0.83, -0.05]} scale={[0.57, 0.37, 0.49]}>
        <sphereGeometry args={[0.78, 32, 24]} /><meshStandardMaterial color="#211815" roughness={0.74} />
      </mesh>
      <mesh position={[0.42, 0.61, -0.11]} scale={[0.31, 0.3, 0.3]}>
        <sphereGeometry args={[0.75, 24, 20]} /><meshStandardMaterial color="#211815" roughness={0.74} />
      </mesh>
      <mesh position={[-0.39, 0.7, 0.06]} scale={[0.19, 0.33, 0.35]} rotation={[0, 0, -0.3]}>
        <sphereGeometry args={[0.72, 24, 20]} /><meshStandardMaterial color="#211815" roughness={0.74} />
      </mesh>
      {[-0.23, 0.23].map((x, index) => (
        <group key={x}>
          <mesh ref={index === 0 ? leftEye : rightEye} position={[x, 0.48, 0.393]} scale={[0.115, 0.085, 0.035]}>
            <sphereGeometry args={[1, 20, 16]} /><meshStandardMaterial color="#fffaf1" />
          </mesh>
          <mesh position={[x + (x < 0 ? 0.012 : -0.012), 0.48, 0.425]} scale={[0.043, 0.052, 0.025]}>
            <sphereGeometry args={[1, 16, 12]} /><meshStandardMaterial color="#28201d" />
          </mesh>
          <mesh position={[x, 0.63, 0.402]} rotation={[0, 0, x < 0 ? 0.14 : -0.14]} scale={[0.14, 0.025, 0.025]}>
            <capsuleGeometry args={[0.5, 0.5, 4, 8]} /><meshStandardMaterial color="#38211a" />
          </mesh>
        </group>
      ))}
      <mesh position={[0, 0.34, 0.424]} scale={[0.055, 0.07, 0.045]}>
        <sphereGeometry args={[1, 16, 12]} /><meshStandardMaterial color="#a95e42" />
      </mesh>
      <mesh ref={mouth} position={[0, 0.2, 0.414]} scale={[0.105, 0.018, 0.035]}>
        <sphereGeometry args={[1, 20, 16]} /><meshStandardMaterial color="#963d3a" />
      </mesh>
      <mesh position={[0, 0.21, 0.429]} scale={[0.065, 0.012, 0.015]}>
        <sphereGeometry args={[1, 16, 12]} /><meshStandardMaterial color="#fff0df" />
      </mesh>
      {[-0.43, 0.43].map((x) => (
        <mesh key={`ear-${x}`} position={[x, 0.38, 0.21]} scale={[0.09, 0.12, 0.05]}>
          <sphereGeometry args={[1, 16, 12]} /><meshStandardMaterial color="#bf754d" />
        </mesh>
      ))}
      {[-0.43, 0.43].map((x) => (
        <group key={`earring-${x}`} position={[x, 0.27, 0.28]}>
          <mesh scale={[0.11, 0.11, 0.055]}><sphereGeometry args={[0.55, 16, 12]} /><meshStandardMaterial color="#e9ae19" metalness={0.35} /></mesh>
          <mesh position={[0, -0.14, 0]} scale={[0.09, 0.12, 0.055]}><sphereGeometry args={[0.55, 16, 12]} /><meshStandardMaterial color="#f0be24" metalness={0.35} /></mesh>
        </group>
      ))}
      <group ref={pointerArm} position={[-0.55, -0.03, 0.56]}>
        <mesh position={[-0.18, -0.28, 0]} rotation={[0, 0, -0.48]} scale={[0.12, 0.44, 0.12]}>
          <capsuleGeometry args={[0.16, 0.48, 5, 12]} /><meshStandardMaterial color="#b76e48" />
        </mesh>
        <mesh position={[-0.31, -0.48, 0.01]} scale={[0.13, 0.13, 0.11]}>
          <sphereGeometry args={[1, 16, 12]} /><meshStandardMaterial color="#c47a50" />
        </mesh>
        <mesh position={[-0.75, 0.5, -0.02]} rotation={[0, 0, 0.62]} scale={[0.028, 1.75, 0.028]}>
          <cylinderGeometry args={[1, 1, 1, 10]} /><meshStandardMaterial color="#744426" />
        </mesh>
        <mesh position={[-1.28, 1.26, -0.02]} scale={[0.035, 0.06, 0.035]}>
          <sphereGeometry args={[1, 12, 12]} /><meshStandardMaterial color="#c79351" />
        </mesh>
        <mesh position={[-0.32, -0.5, 0.11]} rotation={[0, 0, 0.62]}>
          <torusGeometry args={[0.13, 0.025, 8, 18]} /><meshStandardMaterial color="#edb42a" metalness={0.3} />
        </mesh>
      </group>
      <group ref={gestureArm} position={[0.55, -0.03, 0.56]}>
        <mesh position={[0.16, -0.25, 0]} rotation={[0, 0, 0.22]} scale={[0.12, 0.44, 0.12]}>
          <capsuleGeometry args={[0.16, 0.48, 5, 12]} /><meshStandardMaterial color="#b76e48" />
        </mesh>
        <mesh position={[0.31, -0.48, 0.03]} scale={[0.14, 0.12, 0.11]}>
          <sphereGeometry args={[1, 16, 12]} /><meshStandardMaterial color="#c47a50" />
        </mesh>
        <mesh position={[0.15, -0.49, 0.12]} rotation={[0, 0, 0.22]}>
          <torusGeometry args={[0.13, 0.025, 8, 18]} /><meshStandardMaterial color="#edb42a" metalness={0.3} />
        </mesh>
      </group>
      {[-1, 1].map((side) => (
        <mesh key={`bangle-${side}`} position={[side * 0.86, -0.43, 0.63]} rotation={[0, 0, side < 0 ? -0.12 : 0.12]}>
          <torusGeometry args={[0.12, 0.022, 8, 22]} /><meshStandardMaterial color="#e6ab20" metalness={0.35} />
        </mesh>
      ))}
      {[-0.26, 0.26].map((x) => (
        <mesh key={`skirt-fold-${x}`} position={[x, -1.14, 0.3]} rotation={[0, 0, x < 0 ? -0.08 : 0.08]} scale={[0.018, 0.62, 0.018]}>
          <capsuleGeometry args={[0.1, 1, 4, 8]} /><meshStandardMaterial color="#d3b77f" />
        </mesh>
      ))}
    </group>
  );
}
function TeacherScene({ state, position = 'side' }: { state: TeacherState; position?: 'side' | 'center' }) {
  return (
    <Canvas camera={{ position: [0, 0, 6.8], fov: 40 }} dpr={[1, 1.5]} gl={{ antialias: true }}>
      <ambientLight intensity={1.4} /><directionalLight position={[3, 5, 4]} intensity={2.2} />
      <Environment preset="city" />
      <group position={position === 'center' ? [0, 0.3, 0] : [0.2, 0.3, 0]}><ProceduralTeacher state={state} /></group>
      <ContactShadows position={[0, -2.1, 0]} opacity={0.35} scale={5} blur={2} />
    </Canvas>
  );
}

function MotionGraphBackground() {
  return (
    <div className="landing-graph-bg" aria-hidden="true">
      <div className="landing-grid-layer" />
      <div className="landing-grid-major" />
      <svg className="landing-graph-svg" viewBox="0 0 1440 820" preserveAspectRatio="xMidYMid slice">
        <defs>
          <linearGradient id="graph-wave-green" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stopColor="#245b48" stopOpacity="0.06" />
            <stop offset="50%" stopColor="#245b48" stopOpacity="0.22" />
            <stop offset="100%" stopColor="#245b48" stopOpacity="0.06" />
          </linearGradient>
          <linearGradient id="graph-wave-gold" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stopColor="#d09c4a" stopOpacity="0.05" />
            <stop offset="50%" stopColor="#d09c4a" stopOpacity="0.24" />
            <stop offset="100%" stopColor="#d09c4a" stopOpacity="0.05" />
          </linearGradient>
        </defs>
        {/* Subtle coordinate axes */}
        <line x1="0" y1="540" x2="1440" y2="540" className="graph-axis" />
        <line x1="160" y1="0" x2="160" y2="820" className="graph-axis" />
        {/* Flowing sine & trend curves */}
        <path
          className="graph-curve graph-curve-a"
          d="M -120 520 Q 140 380, 380 490 T 880 440 T 1380 320 T 1620 260"
          fill="none"
          stroke="url(#graph-wave-green)"
          strokeWidth="2.5"
        />
        <path
          className="graph-curve graph-curve-b"
          d="M -80 610 Q 220 660, 480 510 T 1020 390 T 1520 210"
          fill="none"
          stroke="url(#graph-wave-gold)"
          strokeWidth="2.2"
        />
        <path
          className="graph-curve graph-curve-c"
          d="M -100 320 C 180 220, 420 430, 720 280 C 1020 130, 1240 290, 1540 160"
          fill="none"
          stroke="#43805f"
          strokeOpacity="0.14"
          strokeWidth="1.8"
          strokeDasharray="8 8"
        />
        {/* Plotted data nodes */}
        <g className="graph-nodes">
          <circle cx="160" cy="465" r="5" className="graph-dot dot-1" />
          <circle cx="380" cy="490" r="6" className="graph-dot dot-2" />
          <circle cx="630" cy="465" r="5" className="graph-dot dot-3" />
          <circle cx="880" cy="440" r="6" className="graph-dot dot-4" />
          <circle cx="1130" cy="378" r="5" className="graph-dot dot-5" />
          <circle cx="1380" cy="320" r="6" className="graph-dot dot-6" />
        </g>
      </svg>
    </div>
  );
}

function BrandMark() {
  return (
    <span className="brand-mark" aria-hidden="true">
      <svg viewBox="0 0 120 96" fill="none" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <linearGradient id="vv-book-grad" x1="8" y1="20" x2="112" y2="84" gradientUnits="userSpaceOnUse">
            <stop offset="0%" stopColor="#133a5c" />
            <stop offset="55%" stopColor="#1a586f" />
            <stop offset="100%" stopColor="#297e82" />
          </linearGradient>
        </defs>
        {/* Outer book cover & spine */}
        <path
          d="M12 28 V42 M12 52 V76 C28 76, 46 80, 60 88 C74 80, 92 76, 108 76 V52 M108 42 V28"
          stroke="url(#vv-book-grad)"
          strokeWidth="6"
          strokeLinecap="round"
          strokeLinejoin="round"
        />
        <circle cx="60" cy="88" r="5" fill="#164666" />
        {/* Amber inner page layer */}
        <path
          d="M19 21 V42 M19 52 V69 C33 69, 48 73, 60 81 C72 73, 87 69, 101 69 V52 M101 42 V21"
          stroke="#ea9a38"
          strokeWidth="4.2"
          strokeLinecap="round"
          strokeLinejoin="round"
        />
        {/* Inner open pages */}
        <path
          d="M60 22 C49 13, 33 11, 24 12 V42 M24 52 V63 C36 63, 49 66, 60 74 M60 22 C71 13, 87 11, 96 12 V42 M96 52 V63 C84 63, 71 66, 60 74 M60 22 V82"
          stroke="url(#vv-book-grad)"
          strokeWidth="3.6"
          strokeLinecap="round"
          strokeLinejoin="round"
        />
        {/* Secondary amber voice wave */}
        <path
          d="M10 47 H20 C25 47, 27 38, 31 38 C35 38, 36 58, 40 58 C44 58, 45 27, 49 27 C53 27, 55 68, 59 68 C63 68, 65 25, 69 25 C73 25, 75 61, 79 61 C83 61, 85 37, 89 37 C93 37, 95 47, 100 47 H110"
          stroke="#ea9a38"
          strokeWidth="2.8"
          strokeLinecap="round"
          strokeLinejoin="round"
        />
        {/* Primary navy-teal voice wave */}
        <path
          d="M8 47 H19 C24 47, 26 40, 30 40 C34 40, 36 55, 40 55 C44 55, 45 32, 49 32 C53 32, 55 62, 59 62 C63 62, 65 30, 69 30 C73 30, 75 56, 79 56 C83 56, 85 40, 89 40 C93 40, 95 47, 101 47 H112"
          stroke="url(#vv-book-grad)"
          strokeWidth="3.6"
          strokeLinecap="round"
          strokeLinejoin="round"
        />
      </svg>
    </span>
  );
}

function Landing({ onStart }: { onStart: () => void }) {
  return (
    <main className="landing">
      <nav className="nav">
        <div className="brand"><BrandMark /><div><strong>VIDYA VANI</strong><small>KNOWLEDGE THROUGH VOICE</small></div></div>
        <button className="nav-link" onClick={onStart}>Demo login</button>
        <button className="primary small" onClick={onStart}>Get started</button>
      </nav>
      <section className="hero">
        <div className="hero-copy">
          <div className="eyebrow"><Sparkles size={15} /> LEARN WITH CONFIDENCE</div>
          <h1>Your personal AI teacher.<br /><em>Learn anything, one step at a time.</em></h1>
          <p>Clear explanations, animated lessons and a patient teacher—made for Karnataka students from Class 1 to 10.</p>
          <div className="hero-actions"><button className="primary" onClick={onStart}>Start learning <ArrowRight size={18} /></button><button className="secondary" onClick={onStart}><Play size={17} fill="currentColor" /> Try demo lesson</button></div>
          <div className="trust-row"><span>{KANNADA_ENABLED ? 'Kannada + English' : 'English learning'}</span><span>Class 1–10</span><span>Interactive board</span></div>
        </div>
        <div className="hero-visual">
          <div className="sun-disc" />
          <div className="hero-board">
            <span className="board-label">TODAY'S LESSON</span>
            <div className="mini-title">One idea at a time</div>
            <svg viewBox="0 0 360 230" aria-label="A lesson explained with connected visual steps">
              <rect x="26" y="48" width="88" height="92" rx="14" fill="#edf4e9" stroke="#709a72" strokeWidth="3"/>
              <path d="M70 48 V140 M70 48 Q43 35 26 48 M70 48 Q97 35 114 48" fill="none" stroke="#709a72" strokeWidth="3"/>
              <path d="M126 94 H158 M151 86 L159 94 L151 102" fill="none" stroke="#d7a94d" strokeWidth="4" strokeLinecap="round" strokeLinejoin="round"/>
              <rect x="170" y="48" width="72" height="92" rx="14" fill="#f8efd9" stroke="#c99a45" strokeWidth="3"/>
              <path d="M188 76 H224 M188 94 H224 M188 112 H216" stroke="#9c763d" strokeWidth="4" strokeLinecap="round"/>
              <path d="M254 94 H286 M279 86 L287 94 L279 102" fill="none" stroke="#d7a94d" strokeWidth="4" strokeLinecap="round" strokeLinejoin="round"/>
              <circle cx="320" cy="94" r="28" fill="#e3eee3" stroke="#709a72" strokeWidth="3"/>
              <path d="M307 94 L316 103 L334 82" fill="none" stroke="#4d7b58" strokeWidth="4" strokeLinecap="round" strokeLinejoin="round"/>
              <text x="70" y="164" textAnchor="middle" fill="#4c6753" fontSize="11">IDEA</text>
              <text x="206" y="164" textAnchor="middle" fill="#8d6b35" fontSize="11">EXAMPLE</text>
              <text x="320" y="139" textAnchor="middle" fill="#4c6753" fontSize="11">DONE</text>
            </svg>
          </div>
          <div className="teacher-preview"><TeacherScene state="speaking" position="center" /></div>
        </div>
      </section>
      <section className="feature-strip">
        <div><BookOpen /><span><strong>Textbook learning</strong><small>Chapter-aligned lessons</small></span></div>
        <div><Mic /><span><strong>Ask in English</strong><small>Typed or spoken questions</small></span></div>
        <div><GraduationCap /><span><strong>Practice and progress</strong><small>Quizzes that adapt</small></span></div>
      </section>
    </main>
  );
}

function Onboarding({ profile, setProfile, onComplete }: { profile: Profile; setProfile: (p: Profile) => void; onComplete: () => void }) {
  const [step, setStep] = useState(profile.name ? 1 : 0);
  const valid = step === 0 ? profile.name.trim().length > 1 : true;
  return (
    <main className="auth-shell">
      <div className="auth-card onboarding-card">
        <div className="auth-brand"><BrandMark /><strong>VIDYA VANI</strong></div>
        {step === 0 ? (
          <>
            <div className="step-count">PROFILE SETUP · 1 OF 2</div>
            <h2>Let’s get to know you</h2>
            <p className="muted">Your teacher will use this name throughout the lesson.</p>
            <label>Full name<input value={profile.name} placeholder="Enter your name" onChange={e => setProfile({ ...profile, name: e.target.value, preferredName: profile.preferredName || e.target.value.split(' ')[0] })} /></label>
            <label>What should I call you?<input value={profile.preferredName} placeholder="Preferred name" onChange={e => setProfile({ ...profile, preferredName: e.target.value })} /></label>
            <button className="primary wide" disabled={!valid} onClick={() => setStep(1)}>Continue <ArrowRight size={18} /></button>
          </>
        ) : (
          <>
            <div className="step-count">PROFILE SETUP · 2 OF 2</div>
            <h2>Choose your learning settings</h2>
            <label>Class<select value={profile.classLevel} onChange={e => setProfile({ ...profile, classLevel: Number(e.target.value) })}>{[1,2,3,4,5,6,7,8,9,10].map(n => <option key={n} value={n}>Class {n}</option>)}</select></label>
            <div className="choice-grid">
              <label>Medium{KANNADA_ENABLED
                ? <select value={profile.medium} onChange={e => setProfile({ ...profile, medium: e.target.value as Profile['medium'] })}><option>Kannada</option><option>English</option></select>
                : <input value="English" readOnly />}</label>
              <label>Teacher language{KANNADA_ENABLED
                ? <select value={profile.speaking} onChange={e => setProfile({ ...profile, speaking: e.target.value as Profile['speaking'] })}><option>Kannada</option><option>English</option></select>
                : <input value="English" readOnly />}</label>
            </div>
            <label>Subtitles{KANNADA_ENABLED
              ? <select value={profile.subtitles} onChange={e => setProfile({ ...profile, subtitles: e.target.value as Profile['subtitles'] })}><option>English</option><option>Kannada</option><option>None</option></select>
              : <input value="English" readOnly />}</label>
            <button className="primary wide" onClick={() => { localStorage.setItem('vidya-vani-profile', JSON.stringify(profile)); onComplete(); }}>Enter classroom <ArrowRight size={18} /></button>
          </>
        )}
      </div>
    </main>
  );
}

function Dashboard({ profile, onLesson }: { profile: Profile; onLesson: (subject: string, initialQuestion?: string, initialFile?: File | null) => void }) {
  const [curriculumMessage, setCurriculumMessage] = useState('');
  const [curriculumBooks, setCurriculumBooks] = useState<CurriculumBook[]>([]);
  const [selectedSubject, setSelectedSubject] = useState('');
  const [selectedBookId, setSelectedBookId] = useState('');
  const [selectedChapterId, setSelectedChapterId] = useState('');
  const [selectedTopicId, setSelectedTopicId] = useState('');
  const dashboardFileRef = useRef<HTMLInputElement>(null);
  const subjects = [...new Set(curriculumBooks.map(book => book.subject))];
  const subjectBooks = curriculumBooks.filter(book => book.subject === selectedSubject);
  const selectedBook = subjectBooks.find(book => book.textbook_id === selectedBookId);
  const chapters = selectedBook?.chapters || [];
  const selectedChapter = chapters.find(chapter => (chapter.chapter_id || String(chapter.chapter_number)) === selectedChapterId);
  const topics = selectedChapter?.topics || [];
  useEffect(() => {
    let active = true;
    fetch(`/api/curriculum?class_level=${profile.classLevel}&medium=${profile.medium}`)
      .then(async response => {
        if (!response.ok) throw new Error('Curriculum status is unavailable.');
        return response.json() as Promise<{ message?: string; textbooks?: CurriculumBook[] }>;
      })
      .then(result => {
        if (!active) return;
        setCurriculumMessage(result.message || '');
        const books = result.textbooks || [];
        setCurriculumBooks(books);
        setSelectedSubject(books[0]?.subject || '');
        setSelectedBookId(books[0]?.textbook_id || '');
        setSelectedChapterId('');
        setSelectedTopicId('');
      })
      .catch(() => {
        if (!active) return;
        setCurriculumMessage('Verified textbook chapters are not available right now.');
        setCurriculumBooks([]);
      });
    return () => { active = false; };
  }, [profile.classLevel, profile.medium]);
  return (
    <main className="dashboard">
      <aside className="sidebar">
        <div className="brand compact"><BrandMark /><strong>VIDYA VANI</strong></div>
        <nav>
          <button className="active"><BookOpen /> Learn</button>
          <button disabled title="Progress tracking is not implemented yet"><GraduationCap /> Progress</button>
          <button onClick={() => onLesson('General')}><Sparkles /> Explore</button>
        </nav>
        <div className="student-chip"><span>{profile.preferredName?.[0] || 'A'}</span><div><strong>{profile.preferredName || 'Student'}</strong><small>Class {profile.classLevel}</small></div></div>
      </aside>
      <section className="dashboard-main">
        <header><div><small>TODAY'S LEARNING</small><h1>Hello, {profile.preferredName || 'Student'}!</h1></div><button className="language-chip"><Volume2 /> {profile.speaking}</button></header>
        <div className="continue-card">
          <div><span className="subject-badge">CLASS {profile.classLevel} · YOUR LEARNING SPACE</span><h2>What would you like to learn?</h2><p>Choose any subject, ask a question, or upload a page for an explanation.</p><button className="primary" onClick={() => onLesson('General')}>Ask a question <ArrowRight size={17} /></button></div>
          <div className="plant-card"><span className="leaf leaf-a"></span><span className="leaf leaf-b"></span><span className="plant-stem"></span></div>
        </div>
        <h3>Subject workspaces</h3>
        <div className="subjects">
          {subjects.length > 0 ? subjects.map((name, index) => {
            const descriptions: Record<string, string> = {
              'Mathematics': 'Numbers · Shapes · Problem solving',
              'Environmental Studies': 'People · Places · Nature',
              'Science': 'Biology · Physics · Chemistry',
              'Social Science': 'History · Geography · Civics',
            };
            const colors = ['green', 'orange', 'blue', 'green'];
            const symbols: Record<string, string> = {
              'Mathematics': 'π', 'Environmental Studies': '🌱',
              'Science': '⚗', 'Social Science': '🌍',
            };
            return (
              <button className={`subject-card ${colors[index % colors.length]} ${selectedSubject === name ? 'selected' : ''}`} key={name} onClick={() => {
                setSelectedSubject(name);
                setSelectedBookId(curriculumBooks.find(book => book.subject === name)?.textbook_id || '');
                setSelectedChapterId('');
                setSelectedTopicId('');
              }}>
                <div className="subject-icon">{symbols[name] || name.slice(0, 2)}</div>
                <strong>{name}</strong><small>{descriptions[name] || 'Open subject workspace'}</small><ChevronRight />
              </button>
            );
          }) : <p className="curriculum-note">No official subject listings are recorded for this class and medium yet. You can still use Explore Anything.</p>}
        </div>
        <div className="dashboard-learning-actions">
          <button className="secondary" onClick={() => onLesson('General')}>Explore anything <Sparkles size={16} /></button>
          <button className="secondary" onClick={() => dashboardFileRef.current?.click()}>Learn from a photo or PDF <Paperclip size={16} /></button>
          <input
            ref={dashboardFileRef}
            className="file-input"
            type="file"
            accept="application/pdf,image/jpeg,image/png,image/webp"
            onChange={event => {
              const file = event.target.files?.[0] || null;
              if (!file) return;
              if (file.size > 10 * 1024 * 1024) {
                setCurriculumMessage('Uploads must be 10 MB or smaller.');
                event.target.value = '';
                return;
              }
              onLesson('General', 'Please explain the uploaded material step by step.', file);
              event.target.value = '';
            }}
          />
        </div>
        <p className="curriculum-note"><BookOpen size={16} /> {curriculumMessage} Upload an authorized textbook page to ask about it.</p>
        {curriculumBooks.length > 0 && <section className="official-books" id="curriculum-explorer">
          <h3>Curriculum explorer · 2026–27</h3>
          <div className="curriculum-selectors">
            <label>Subject
              <select value={selectedSubject} onChange={event => {
                const subject = event.target.value;
                setSelectedSubject(subject);
                setSelectedBookId(curriculumBooks.find(book => book.subject === subject)?.textbook_id || '');
                setSelectedChapterId('');
                setSelectedTopicId('');
              }}>
                {subjects.map(subject => <option key={subject} value={subject}>{subject}</option>)}
              </select>
            </label>
            <label>Textbook
              <select value={selectedBookId} onChange={event => {
                setSelectedBookId(event.target.value);
                setSelectedChapterId('');
                setSelectedTopicId('');
              }}>
                {subjectBooks.map(book => <option key={book.textbook_id} value={book.textbook_id}>{book.title}</option>)}
              </select>
            </label>
            <label>Chapter
              <select value={selectedChapterId} disabled={!chapters.length} onChange={event => {
                const nextChapterId = event.target.value;
                setSelectedChapterId(nextChapterId);
                const nextChapter = chapters.find(c => (c.chapter_id || String(c.chapter_number)) === nextChapterId);
                setSelectedTopicId(nextChapter?.topics?.[0]?.topic_id || '');
              }}>
                <option value="">{chapters.length ? 'Select chapter' : selectedBook?.unverified_chapter_count ? 'Unavailable · needs verification' : 'Unavailable · not imported'}</option>
                {chapters.map(chapter => {
                  const id = chapter.chapter_id || String(chapter.chapter_number);
                  return <option key={id} value={id}>{chapter.title}</option>;
                })}
              </select>
            </label>
            <label>Topic
              <select value={selectedTopicId} disabled={!topics.length} onChange={event => setSelectedTopicId(event.target.value)}>
                <option value="">
                  {!selectedChapter
                    ? 'Select a chapter first'
                    : topics.length
                      ? 'Select topic'
                      : selectedChapter?.unverified_topic_count
                        ? 'Unavailable · needs verification'
                        : 'Unavailable · not verified'}
                </option>
                {topics.map(topic => <option key={topic.topic_id} value={topic.topic_id}>{topic.title}</option>)}
              </select>
            </label>
          </div>
          {selectedBook && <div className="curriculum-book-details">
            <div>
              <strong>{selectedBook.title}</strong>
              <div style={{ display: 'flex', gap: '8px', flexWrap: 'wrap', marginTop: '6px' }}>
                <span className="demo-badge" style={{ backgroundColor: '#e7f5ff', color: '#1971c2', borderColor: '#a5d8ff' }}>✓ Official KTBS Listing</span>
                <span className="demo-badge" style={{ backgroundColor: selectedBook.chapters_available ? '#ebfbee' : '#fff9db', color: selectedBook.chapters_available ? '#2b8a3e' : '#f59f00', borderColor: selectedBook.chapters_available ? '#b2f2bb' : '#ffe066' }}>
                  {selectedBook.chapters_available ? '✓ Chapters & Topics Verified' : '⏳ Chapters Pending'}
                </span>
                <span className="demo-badge" style={{ backgroundColor: selectedBook.import_status === 'imported' ? '#ebfbee' : '#f8f9fa', color: selectedBook.import_status === 'imported' ? '#2b8a3e' : '#495057', borderColor: '#dee2e6' }}>
                  {selectedBook.import_status === 'imported' ? '✓ PDF Text Indexed' : 'ℹ️ PDF Pending · Supplementary AI Mode'}
                </span>
              </div>
            </div>
            <div className="curriculum-book-actions">
              <a href={selectedBook.source_url} target="_blank" rel="noreferrer">Open official PDF</a>
              <button className="secondary small" onClick={() => onLesson(selectedBook.subject)}>Open {selectedBook.subject} workspace</button>
            </div>
          </div>}
          <button
            className="primary"
            disabled={!selectedTopicId || !selectedChapter || !selectedBook}
            onClick={() => {
              const topic = topics.find(item => item.topic_id === selectedTopicId);
              if (!topic || !selectedChapter || !selectedBook) return;
              const isImported = selectedBook.import_status === 'imported';
              const prompt = isImported
                ? `Teach me the topic "${topic.title}" from chapter "${selectedChapter.title}" in ${selectedBook.title}. I am in Class ${profile.classLevel}. Explain it step by step and stay aligned with the selected textbook.`
                : `[Supplementary Explanation · Verified Syllabus Topic] Teach me the topic "${topic.title}" from chapter "${selectedChapter.title}" in ${selectedBook.title} (Class ${profile.classLevel} ${selectedBook.subject}). Explain it step by step with whiteboard visual illustrations.`;
              onLesson(selectedBook.subject, prompt);
            }}
          >
            Start selected topic <ArrowRight size={17} />
          </button>
          <small>Only verified chapters and topics can be selected. The existing classroom PDF/photo upload remains available for explanations; selecting a listing does not mean its text is indexed.</small>
        </section>}
      </section>
    </main>
  );
}


function Classroom({ profile, subject, initialQuestion = '', initialFile = null, onProfileChange, onBack }: {
  profile: Profile;
  subject: string;
  initialQuestion?: string;
  initialFile?: File | null;
  onProfileChange: (profile: Profile) => void;
  onBack: () => void;
}) {
  const playerRef = useRef<Player | null>(null);
  if (!playerRef.current) {
    playerRef.current = new Player();
  }
  const player = playerRef.current;
  const [snap, setSnap] = useState<PlayerSnapshot>(() => player.getSnapshot());
  const [ink, setInk] = useState<Record<string, InkStroke[]>>({});
  const [captions, setCaptions] = useState(true);
  const [originalLesson, setOriginalLesson] = useState<Clip | null>(null);
  const [savedLessonTime, setSavedLessonTime] = useState<number | null>(null);
  const [speakingAnswer, setSpeakingAnswer] = useState(false);

  const [teacherState, setTeacherState] = useState<TeacherState>('idle');
  const [question, setQuestion] = useState(initialQuestion);
  const [selectedFile, setSelectedFile] = useState<File | null>(initialFile);
  const [chalkClip, setChalkClip] = useState<Clip | null>(null);
  const [messages, setMessages] = useState<Array<TutorHistoryMessage & {
    visualSteps?: TutorVisualStep[];
    provider?: string;
    subtitle?: string | null;
    chalkLesson?: Clip | null;
    sources?: Array<{ title: string; pages: number[] }>;
  }>>([]);
  const [pending, setPending] = useState(false);
  const [transcribing, setTranscribing] = useState(false);
  const [recording, setRecording] = useState(false);
  const [tutorMode, setTutorMode] = useState('Checking tutor…');
  const [tutorWarning, setTutorWarning] = useState('');
  const [speechNotice, setSpeechNotice] = useState('');
  const [speechVoices, setSpeechVoices] = useState<SpeechSynthesisVoice[]>([]);
  const [tutorSubtitle, setTutorSubtitle] = useState<string | null>(null);
  const [position, setPosition] = useState<'side' | 'center'>('side');
  const [speechStatus, setSpeechStatus] = useState<{ stt_configured: boolean; tts_configured: boolean } | null>(null);
  const [failedQuestion, setFailedQuestion] = useState<string | null>(null);
  const [boardElements, setBoardElements] = useState<any[]>([]);
  const [boardLoading, setBoardLoading] = useState(false);
  const mediaRecorderRef = useRef<MediaRecorder | null>(null);
  const mediaStreamRef = useRef<MediaStream | null>(null);
  const audioPlayerRef = useRef<HTMLAudioElement | null>(null);
  const audioUrlRef = useRef<string | null>(null);
  const speechGenerationRef = useRef(0);
  const fileInputRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    player.setLanguage(profile.speaking);
  }, [player, profile.speaking]);

  useEffect(() => {
    const unsub = player.subscribe(() => {
      setSnap(player.getSnapshot());
    });
    return () => {
      unsub();
    };
  }, [player]);

  useEffect(() => {
    if (pending || transcribing) {
      setTeacherState('thinking');
    } else if (recording) {
      setTeacherState('listening');
    } else if (snap.status === 'playing' || speakingAnswer) {
      setTeacherState('speaking');
    } else if (snap.status === 'buffering') {
      setTeacherState('thinking');
    } else {
      setTeacherState('idle');
    }
  }, [snap.status, speakingAnswer, pending, transcribing, recording]);
  useEffect(() => {
    let active = true;
    fetch('/api/tutor/status')
      .then(async response => {
        if (!response.ok) throw new Error(`Tutor status returned HTTP ${response.status}.`);
        return response.json() as Promise<{
          configured: boolean;
          provider: string;
          message?: string;
          speech?: { stt_configured: boolean; tts_configured: boolean };
        }>;
      })
      .then(status => {
        if (!active) return;
        setTutorMode(status.provider);
        setTutorWarning(status.message || '');
        setSpeechStatus(status.speech || null);
      })
      .catch(() => {
        if (!active) return;
        setTutorMode('Tutor API unavailable');
        setTutorWarning('Start the FastAPI backend with npm run dev:api to ask questions.');
      })
    return () => { active = false; };
  }, []);
  useEffect(() => {
    if (!('speechSynthesis' in window)) return;
    const updateVoices = () => setSpeechVoices(window.speechSynthesis.getVoices());
    updateVoices();
    window.speechSynthesis.addEventListener('voiceschanged', updateVoices);
    return () => window.speechSynthesis.removeEventListener('voiceschanged', updateVoices);
  }, []);


  const disposeAudio = () => {
    if (audioPlayerRef.current) {
      audioPlayerRef.current.onended = null;
      audioPlayerRef.current.onerror = null;
      audioPlayerRef.current.pause();
      audioPlayerRef.current = null;
    }
    if (audioUrlRef.current) {
      URL.revokeObjectURL(audioUrlRef.current);
      audioUrlRef.current = null;
    }
  };
  const stopSpeech = () => {
    speechGenerationRef.current += 1;
    window.speechSynthesis?.cancel();
    disposeAudio();
  };
  const playBrowserSpeech = (
    text: string,
    onEnd: (() => void) | undefined,
    isLesson: boolean,
    generation: number,
    fallbackReason = '',
  ) => {
    if (generation !== speechGenerationRef.current) return;
    if ('speechSynthesis' in window) {
      const utterance = new SpeechSynthesisUtterance(text);
      const currentVoices = window.speechSynthesis.getVoices();
      const selection = selectTeacherVoice(currentVoices.length ? currentVoices : speechVoices, profile.speaking);
      utterance.lang = profile.speaking === 'Kannada' ? 'kn-IN' : 'en-IN';
      if (selection.voice) utterance.voice = selection.voice;
      utterance.rate = profile.speaking === 'Kannada' ? 0.88 : 0.92;
      utterance.pitch = 1.04;
      setSpeechNotice([
        fallbackReason,
        speechStatus?.tts_configured === false
          ? 'Sarvam TTS is not configured; using browser speech.'
          : !speechStatus
            ? 'Sarvam TTS status is unavailable; using browser speech.'
            : '',
        teacherVoiceNotice(selection, profile.speaking),
      ].filter(Boolean).join(' '));
      utterance.onend = () => {
        if (generation !== speechGenerationRef.current) return;
        setTeacherState('idle');
        setSpeakingAnswer(false);
        onEnd?.();
      };
      utterance.onerror = event => {
        if (event.error === 'canceled' || event.error === 'interrupted') return;
        if (generation !== speechGenerationRef.current) return;
        setTeacherState('idle');
        setSpeechNotice(`Speech playback failed: ${event.error}. Check your browser's text-to-speech settings.`);
        setSpeakingAnswer(false);
        onEnd?.();
      };
      setTeacherState('speaking');
      setSpeakingAnswer(true);
      window.speechSynthesis.speak(utterance);
    } else {
      setTeacherState('idle');
      setSpeechNotice(`${fallbackReason} Browser speech playback is not supported.`.trim());
      setSpeakingAnswer(false);
      onEnd?.();
    }
  };
  const speak = (text: string, onEnd?: () => void, isLesson = false) => {
    stopSpeech();
    const generation = speechGenerationRef.current;
    const spoken = prepareSpeechText(text);
    if (!spoken) {
      setTeacherState('idle');
      setSpeakingAnswer(false);
      onEnd?.();
      return;
    }
    if (!speechStatus?.tts_configured) {
      playBrowserSpeech(spoken, onEnd, isLesson, generation);
      return;
    }
    setSpeechNotice('');
    setTeacherState('thinking');
    setSpeakingAnswer(false);
    void requestSpeechAudio(spoken, profile.speaking)
      .then(blob => {
        if (generation !== speechGenerationRef.current) return;
        disposeAudio();
        const url = URL.createObjectURL(blob);
        audioUrlRef.current = url;
        const player = new Audio(url);
        audioPlayerRef.current = player;
        let fallbackStarted = false;
        const useBrowserFallback = (reason: string) => {
          if (fallbackStarted || generation !== speechGenerationRef.current) return;
          fallbackStarted = true;
          disposeAudio();
          playBrowserSpeech(spoken, onEnd, isLesson, generation, reason);
        };
        player.onended = () => {
          if (generation !== speechGenerationRef.current) return;
          disposeAudio();
          setTeacherState('idle');
          setSpeakingAnswer(false);
          onEnd?.();
        };
        player.onerror = () => useBrowserFallback('Sarvam audio playback failed; using browser speech.');
        setSpeechNotice('');
        setTeacherState('speaking');
        setSpeakingAnswer(true);
        void player.play().catch(error => {
          const reason = error instanceof Error ? error.message : 'Audio playback was blocked.';
          useBrowserFallback(`Sarvam audio could not play (${reason}); using browser speech.`);
        });
      })
      .catch(error => {
        if (generation !== speechGenerationRef.current) return;
        const reason = error instanceof Error ? error.message : 'Sarvam speech synthesis failed.';
        playBrowserSpeech(
          spoken,
          onEnd,
          isLesson,
          generation,
          `Sarvam TTS failed; using browser speech. ${reason}`,
        );
      });
  };
  const playChalkLesson = (clip: Clip, initialTime = 0) => {
    stopSpeech();
    setChalkClip(clip);
    try {
      const excalidrawEls = generateSubjectDiagram(clip.title, subject, []);
      if (excalidrawEls && excalidrawEls.length > 0) {
        setBoardElements(excalidrawEls);
      }
    } catch {
      // fallback
    }
    player.load(clip.title, clip.segments, true, { autoplay: true, initialTime });
  };

  const resumeOriginalLesson = () => {
    if (!originalLesson) return;
    const returnTime = savedLessonTime ?? 0;
    const lesson = originalLesson;
    setOriginalLesson(null);
    setSavedLessonTime(null);
    setChalkClip(lesson);
    player.load(lesson.title, lesson.segments, true, { autoplay: true, initialTime: returnTime });
  };

  const handleExplainElement = (el: BoardElement) => {
    const label = ("label" in el && typeof el.label === "string" ? el.label : "") ||
                  ("text" in el && typeof el.text === "string" ? el.text.split("\n")[0] : "") ||
                  el.type;
    void ask(`Can you explain ${label} on the whiteboard in more detail?`);
  };

  const togglePlay = () => {
    player.toggle();
  };

  const ask = async (explicitQuestion?: string) => {
    const submittedQuestion = (explicitQuestion ?? question).trim()
      || (selectedFile ? 'Please explain the uploaded material step by step.' : '');
    if (!submittedQuestion || pending) return;
    if (selectedFile && selectedFile.size > 10 * 1024 * 1024) {
      setTutorWarning('Uploads must be 10 MB or smaller.');
      return;
    }

    // Interruption flow:
    // If a lesson was playing/loaded, save it and pause playback immediately
    if (chalkClip) {
      setOriginalLesson(chalkClip);
      setSavedLessonTime(snap.time);
      player.pause();
    }
    stopSpeech();

    const history: TutorHistoryMessage[] = messages
      .filter(message => message.provider !== 'Tutor request failed')
      .slice(-8)
      .map(({ role, content }) => ({ role, content }));
    setMessages(current => [...current, { role: 'user', content: submittedQuestion }]);
    setQuestion('');
    setTutorWarning('');
    setSpeechNotice('');
    setTutorSubtitle('');
    setFailedQuestion(null);
    setTeacherState('thinking');
    setPending(true);
    try {
      const reply = await askTutor({
        question: submittedQuestion,
        class_level: profile.classLevel,
        subject,
        language: profile.speaking,
        subtitle_language: profile.subtitles,
        preferred_name: profile.preferredName || profile.name || 'Student',
        history,
      }, selectedFile || undefined);
      setTutorMode(reply.provider);
      setTutorWarning(reply.configuration_message || '');
      if (profile.subtitles !== 'None' && profile.subtitles !== profile.speaking && !reply.subtitle) {
        setTutorWarning(current => [current, 'A translated subtitle was not returned for this answer.'].filter(Boolean).join(' '));
      }
      const parsedClip = reply.chalk_lesson === null
        ? null
        : clipSchema.safeParse(reply.chalk_lesson);
      const lesson = parsedClip?.success ? parsedClip.data : null;
      if (reply.is_ai && !lesson) {
        setTutorWarning(current => [current, 'The AI answer arrived, but it did not include a valid Chalk board lesson.'].filter(Boolean).join(' '));
      }
      setMessages(current => [...current, {
        role: 'assistant',
        content: reply.answer,
        visualSteps: reply.visual_steps,
        provider: reply.provider,
        subtitle: reply.subtitle,
        chalkLesson: lesson,
        sources: reply.sources,
      }]);
      setSelectedFile(null);
      if (fileInputRef.current) fileInputRef.current.value = '';
      setTutorSubtitle(profile.subtitles === 'None'
        ? ''
        : reply.subtitle || (profile.subtitles === profile.speaking ? reply.answer : ''));
      let hasSteps = false;
      try {
        const generatedEls = generateSubjectDiagram(submittedQuestion, subject, reply.visual_steps);
        if (generatedEls && generatedEls.length > 0) {
          setBoardElements(generatedEls);
          hasSteps = ((generatedEls as any)?.steps?.length || 0) > 0;
        }
      } catch {
        // fallback
      }
      if (lesson) {
        setChalkClip(lesson);
      }
      if (!hasSteps) {
        setTeacherState('thinking');
        speak(reply.answer, () => {
          setPosition('side');
          setTeacherState('idle');
        }, false);
      }
    } catch (error) {
      const message = error instanceof Error ? error.message : 'The tutor could not answer this question.';
      setTutorWarning(message);
      setFailedQuestion(submittedQuestion);
      setMessages(current => [...current, {
        role: 'assistant',
        content: `I couldn't get an answer just now: ${message}`,
        provider: 'Tutor request failed',
      }]);
      setPosition('side');
      setTeacherState('idle');
    } finally {
      setPending(false);
    }
  };

  useEffect(() => {
    if (initialQuestion && initialQuestion.trim()) {
      try {
        const previewEls = generateSubjectDiagram(initialQuestion, subject, []);
        if (previewEls && previewEls.length > 0) {
          setBoardElements(previewEls);
        }
      } catch {
        // fallback
      }
      void ask(initialQuestion);
    }
  }, []); // eslint-disable-line react-hooks/exhaustive-deps
  const handleProfileChange = (next: Profile) => {
    onProfileChange(next);
    if (messages.some(message => message.role === 'assistant')) {
      setTutorSubtitle('');
      setTutorWarning('Language settings apply to new answers. Ask your question again to regenerate subtitles in the selected language.');
    } else {
      setTutorSubtitle(null);
    }
  };
  const startVoiceQuestion = async () => {
    if (recording) {
      mediaRecorderRef.current?.stop();
      return;
    }
    if (pending || transcribing) return;
    if (!navigator.mediaDevices?.getUserMedia || typeof MediaRecorder === 'undefined') {
      setSpeechNotice('Microphone recording is not supported by this browser. You can type your question instead.');
      return;
    }
    try {
      stopSpeech();
      player.pause();
      setSpeakingAnswer(false);
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      mediaStreamRef.current = stream;
      const mimeType = ['audio/webm;codecs=opus', 'audio/webm', 'audio/mp4', 'audio/ogg;codecs=opus']
        .find(type => MediaRecorder.isTypeSupported(type));
      const recorder = new MediaRecorder(stream, mimeType ? { mimeType } : undefined);
      const chunks: Blob[] = [];
      mediaRecorderRef.current = recorder;
      recorder.ondataavailable = event => { if (event.data.size) chunks.push(event.data); };
      recorder.onerror = () => {
        setSpeechNotice('Microphone recording failed. Please try again or type your question.');
        stream.getTracks().forEach(track => track.stop());
        mediaStreamRef.current = null;
        setRecording(false);
      };
      recorder.onstop = async () => {
        setRecording(false);
        stream.getTracks().forEach(track => track.stop());
        mediaStreamRef.current = null;
        mediaRecorderRef.current = null;
        if (!chunks.length) {
          setSpeechNotice('No audio was recorded. Please try again.');
          return;
        }
        const type = recorder.mimeType || chunks[0].type || 'audio/webm';
        const extension = type.includes('mp4') ? 'm4a' : type.includes('ogg') ? 'ogg' : 'webm';
        setTranscribing(true);
        setTeacherState('thinking');
        try {
          const transcript = await transcribeAudio(
            new Blob(chunks, { type }),
            profile.speaking,
            `question.${extension}`,
          );
          setQuestion(transcript);
          await ask(transcript);
        } catch (error) {
          const message = error instanceof Error ? error.message : 'Speech recognition failed.';
          setSpeechNotice(message);
          setTeacherState('idle');
        } finally {
          setTranscribing(false);
        }
      };
      recorder.start();
      setRecording(true);
      setSpeechNotice('Listening… select the microphone again when you have finished speaking.');
      setTeacherState('listening');
    } catch (error) {
      const message = error instanceof Error ? error.message : 'Microphone access was denied.';
      setSpeechNotice(`Could not access the microphone: ${message}`);
      setTeacherState('idle');
    }
  };
  useEffect(() => () => {
    mediaRecorderRef.current?.stop();
    mediaStreamRef.current?.getTracks().forEach(track => track.stop());
    stopSpeech();
    player.destroy();
  }, [player]);
  const latestLesson = [...messages].reverse().find(message => message.role === 'assistant' && message.chalkLesson)?.chalkLesson;
  return (
    <main className="classroom">
      <header className="classroom-header">
        <button className="icon-button" onClick={onBack} aria-label="Back"><ArrowLeft /></button>
        <div className="lesson-heading"><span>CLASS {profile.classLevel} · {subject.toUpperCase()}</span><strong>{chalkClip?.title || `${subject} workspace`}</strong></div>
        <div className="header-actions"><span className="demo-badge">{tutorMode}</span><button className="icon-button" onClick={() => latestLesson && playChalkLesson(latestLesson)} aria-label="Replay lesson" disabled={!latestLesson}><RotateCcw /></button></div>
      </header>
      <section className="classroom-grid">
        <div className="board-area">
          <ExcalidrawBoard
            elements={boardElements}
            isLoading={boardLoading || pending}
            topic={chalkClip?.title || (boardElements.length > 0 ? `${subject} lesson` : `${subject} workspace`)}
            subject={subject}
            onClear={() => setBoardElements([])}
            onSpeak={(narration, onEnd) => {
              setTutorSubtitle(profile.subtitles === 'None' ? '' : narration);
              speak(narration, onEnd, true);
            }}
            onStopSpeech={() => {
              stopSpeech();
            }}
          />
        </div>
        <aside className="teacher-panel">
          <div className="teacher-stage"><TeacherScene state={teacherState} position={position} /></div>
          {pending && (
            <div className="teacher-thinking-badge">
              <Sparkles size={14} className="sparkle-icon" />
              <span>Teacher is writing and drawing on the whiteboard…</span>
            </div>
          )}
          {messages.length > 0 && messages[messages.length - 1].role === 'assistant' && (
            <div style={{ margin: '8px 0', fontSize: '12px', padding: '6px 10px', borderRadius: '6px', backgroundColor: '#f8f9fa', border: '1px solid #e9ecef', color: '#495057' }}>
              {selectedFile || (messages[messages.length - 1].sources && messages[messages.length - 1].sources!.length > 0) ? (
                <span>📖 <strong>Textbook-Grounded Lesson</strong> (Page references cited)</span>
              ) : (
                <span>💡 <strong>Supplementary Explanation</strong> (Based on verified KTBS outline; full textbook text pending authorization)</span>
              )}
            </div>
          )}
          {tutorWarning && <p className="tutor-warning">{tutorWarning}</p>}
          {speechNotice && <p className="tutor-warning">{speechNotice}</p>}
          {failedQuestion && <button className="retry-button" onClick={() => void ask(failedQuestion)}>Retry question</button>}
          <div className="question-bar">
            <button className={`mic-button ${recording ? 'recording' : ''}`} onClick={() => void startVoiceQuestion()} disabled={pending || transcribing} aria-label={recording ? 'Stop recording' : 'Record an English voice question'} title={recording ? 'Stop recording' : 'Record an English voice question'}>
              <Mic />
            </button>
            <input ref={fileInputRef} className="file-input" type="file" accept="application/pdf,image/jpeg,image/png,image/webp" onChange={event => {
              const file = event.target.files?.[0] || null;
              if (file && file.size > 10 * 1024 * 1024) {
                setTutorWarning('Uploads must be 10 MB or smaller.');
                event.target.value = '';
                return;
              }
              setSelectedFile(file);
              setTutorWarning('');
            }} />
            <button className="mic-button attachment-button" onClick={() => fileInputRef.current?.click()} disabled={pending || transcribing} aria-label="Attach a PDF or photo" title="Attach a PDF or photo"><Paperclip /></button>
            <input value={question} disabled={pending || transcribing} onChange={e => setQuestion(e.target.value)} onKeyDown={e => e.key === 'Enter' && void ask()} placeholder={transcribing ? 'Transcribing your question…' : selectedFile ? `Attached: ${selectedFile.name}` : 'Ask any learning question...'} />
            {selectedFile && <button className="remove-file" onClick={() => { setSelectedFile(null); if (fileInputRef.current) fileInputRef.current.value = ''; }} aria-label="Remove attachment"><X size={15} /></button>}
            <button className="send-button" onClick={() => void ask()} disabled={pending || transcribing || (!question.trim() && !selectedFile)} aria-label="Send"><Send /></button>
          </div>
        </aside>
      </section>
    </main>
  );
}


function App() {
  const [screen, setScreen] = useState<Screen>('landing');
  const [profile, setProfile] = useState<Profile>(() => readProfile());
  const [activeSubject, setActiveSubject] = useState('General');
  const [activeTopicPrompt, setActiveTopicPrompt] = useState('');
  const [activeFile, setActiveFile] = useState<File | null>(null);
  const updateProfile = (next: Profile) => {
    setProfile(next);
    localStorage.setItem('vidya-vani-profile', JSON.stringify(next));
  };
  useEffect(() => { document.title = screen === 'classroom' ? `${activeSubject} · VIDYA VANI` : 'VIDYA VANI'; }, [activeSubject, screen]);
  return (
    <>
      <MotionGraphBackground />
      {screen === 'landing' && <Landing onStart={() => setScreen(profile.name ? 'onboarding' : 'onboarding')} />}
      {screen === 'onboarding' && <Onboarding profile={profile} setProfile={setProfile} onComplete={() => setScreen('dashboard')} />}
      {screen === 'dashboard' && <Dashboard profile={profile} onLesson={(subject, initialQuestion = '', initialFile = null) => {
        setActiveSubject(subject);
        setActiveTopicPrompt(initialQuestion);
        setActiveFile(initialFile);
        setScreen('classroom');
      }} />}
      {screen === 'classroom' && <Classroom profile={profile} subject={activeSubject} initialQuestion={activeTopicPrompt} initialFile={activeFile} onProfileChange={updateProfile} onBack={() => {
        setActiveFile(null);
        setActiveTopicPrompt('');
        setScreen('dashboard');
      }} />}
    </>
  );
}

const rootElement = document.getElementById('root');
if (!rootElement) throw new Error('Missing VIDYA VANI root element.');
window.vidyaVaniRoot ??= ReactDOM.createRoot(rootElement);
window.vidyaVaniRoot.render(<React.StrictMode><App /></React.StrictMode>);

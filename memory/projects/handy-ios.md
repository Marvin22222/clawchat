# Handy-iOS — Voice-to-Text App (Konzept & Plan)

**Status:** 🟡 Planungsphase (Konzept finalisiert am 17.06.2026)
**Owner:** Marvin (Marvis assistiert)
**Repo-Name:** TBD (`handy-ios`? `voiceflow`? `flowtype`? → abstimmen)
**Platform:** iOS first, Android später
**Modell:** Open-Source (MIT) + Free + später Werbung/Monetarisierung

---

## 🎯 Vision & Mission

Eine **kostenlose, lokale Voice-to-Text App für iPhone**, die wie Handy (Desktop) funktioniert:
- Hotkey/Button drücken → sprechen → loslassen → Text wird transkribiert & eingefügt
- **100% on-device** (kein Cloud, kein Abo, keine Daten verlassen das Phone)
- Zwei Trigger: **Custom Keyboard Mic-Button** + **iPhone Action Button**

**Warum es funktionieren kann:** Markt hat eine Lücke — alle guten iOS-Diktier-Apps (Wispr Flow, WhisperFlow, Superwhisper Pro) kosten Geld. **Lokal + kostenlos + Mobile = sweet spot.**

---

## 🏗️ Architektur

### Tech-Stack
```
📱 iOS App (SwiftUI, native)
├── 🧠 WhisperKit (Argmax)         ← lokale Whisper-Engine
│   ├── MIT-Lizenz, Swift Package
│   ├── CoreML → Apple Neural Engine (ANE)
│   ├── Modelle: tiny/base/small/large-v3-turbo
│   └── Streaming + Real-time capable
├── 🎤 AVAudioEngine              ← Audio-Capture
├── 🔇 Silero VAD                 ← Voice Activity Detection
├── 📦 App Group (Shared)         ← Container für Text-Sharing
├── ⌨️ Custom Keyboard Extension  ← Mic-Button in Tastatur
├── 🎬 Live Activity              ← Recording-Status
└── 🔘 iPhone Action Button       ← Hardware-Shortcut
```

### Komponenten-Übersicht
| Komponente | Zweck | Library/Apple-API |
|---|---|---|
| **Main App** | Aufnehmen, Transkribieren, Settings | SwiftUI + WhisperKit |
| **Keyboard Extension** | Text einfügen in jedes Feld | `UIInputViewController` |
| **App Group** | Text-Sharing zwischen App & Keyboard | `UserDefaults(suiteName:)` + JSON-File |
| **Action Button** | Hardware-Shortcut (iPhone 15 Pro+) | SiriKit / Shortcuts |
| **Live Activity** | Recording-Indikator im Dynamic Island | ActivityKit |

### Daten-Flow (Standard)
```
[User drückt Mic in Tastatur ODER Action Button]
       ↓
[Trigger öffnet Companion-App oder startet Recording-Service]
       ↓
[AVAudioEngine captured Audio (PCM 16kHz mono)]
       ↓
[Silero VAD filtert Silence]
       ↓
[WhisperKit transkribiert lokal (tiny/base/small)]
       ↓
[Text → App Group (UserDefaults + JSON-File)]
       ↓
[Keyboard Extension holt Text → insertText() ins aktive Feld]
```

### Daten-Flow (Action Button Variante)
```
[User hält Action Button]
       ↓
[App im Vordergrund (oder Live Activity zeigt Recording)]
       ↓
[Speak → Release → Transcribe]
       ↓
[Live Activity kopiert Text automatisch ins Clipboard]
       ↓
[User kann in jedes Feld pasten]
```

---

## 🎨 UI/UX Konzept

### Design-Philosophie
- **Minimal**: Keine Buttons die man nicht braucht
- **Modern**: iOS 18 HIG, Liquid Glass vibes, Dynamic Island nutzen
- **Schick**: Dunkles Theme + Akzentfarbe (default: electric blue oder lila)
- **Smooth**: SF Pro, große Touch-Targets, haptisches Feedback

### App-Farbschema (Vorschlag)
- **Primary Background:** `#0A0A0F` (deep dark)
- **Accent:** `#5B5FE6` (electric indigo) oder `#FF4D6D` (coral red — wie Handy.computer)
- **Text:** `#FFFFFF` (white), `#8E8E93` (secondary)
- **Recording Indicator:** `#FF3B30` (iOS system red, pulsing)

### Screens

#### Screen 1: Home / Capture Screen (Default)
```
┌─────────────────────────────────┐
│                          ⚙️     │  ← Settings (top-right)
│                                 │
│       VoiceFlow                 │  ← App-Name
│   Tip & Speak, Release & Done   │  ← Subtitle
│                                 │
│                                 │
│                                 │
│           ╭───────╮             │
│           │  🎤   │             │  ← Großer pulsierender Mic-Button
│           │ HOLD  │             │     (Hold-to-Talk)
│           ╰───────╯             │
│                                 │
│       "Press and hold"          │
│                                 │
│                                 │
│  tiny  ▸  base  ▸  small  ▸     │  ← Modell-Selector (compact)
│                                 │
│  ⚡ Fast  🎯 Balanced  🧠 Best   │  ← Modell-Beschreibungen
└─────────────────────────────────┘
```

#### Screen 2: Recording (Live)
```
┌─────────────────────────────────┐
│                          ⚙️     │
│                                 │
│        ● Recording...           │  ← Pulsing red dot
│                                 │
│    ╭─ waveform animation ─╮     │  ← Live audio waveform
│    ▁▃▆█▆▃▁▃▆█▆▃▁▃▆█▆▃         │     (animiert)
│    ╰─────────────────────╯     │
│                                 │
│       "Hallo, ich bin"          │  ← Live partial transcription
│                                 │
│                                 │
│           ╭───────╮             │
│           │  ⏹️   │             │  ← Stop-Button (rot)
│           ╰───────╯             │
│                                 │
│         Release to insert       │
└─────────────────────────────────┘
```

#### Screen 3: Result / Insert
```
┌─────────────────────────────────┐
│                          ⚙️     │
│                                 │
│       ✓ Transcribed             │
│                                 │
│  ┌─────────────────────────────┐│
│  │ Hallo, ich bin Marvin und   ││  ← Editierbarer Text-Output
│  │ das ist eine Sprachnachricht││
│  │ an dich Marvis.             ││
│  └─────────────────────────────┘│
│                                 │
│   [📋 Copy]   [📤 Share]        │
│                                 │
│      [Insert into field →]      │  ← Nur wenn Keyboard-Trigger
│                                 │
└─────────────────────────────────┘
```

#### Screen 4: Settings
```
┌─────────────────────────────────┐
│  ← Back       Settings          │
│─────────────────────────────────│
│                                 │
│  MODEL                           │
│  ┌─────────────────────────────┐│
│  │ ⚡ Tiny (39 MB)             ││
│  │   Fast, ok accuracy         ││
│  ├─────────────────────────────┤│
│  │ ◉ 🎯 Base (74 MB) ← active  ││
│  │   Balanced (recommended)    ││
│  ├─────────────────────────────┤│
│  │ 🧠 Small (244 MB)           ││
│  │   Best accuracy, slower     ││
│  └─────────────────────────────┘│
│                                 │
│  LANGUAGE                       │
│  [Auto-detect] / [DE] / [EN]    │
│                                 │
│  TRIGGER                         │
│  [✓] Keyboard Mic-Button        │
│  [✓] Action Button              │
│  [ ] Hold to Talk               │
│  [ ] Tap to Toggle              │
│                                 │
│  APPEARANCE                     │
│  ◉ Dark  ○ Light  ○ System      │
│  Accent: [Indigo] [Coral] [...] │
│                                 │
│  ADVANCED                       │
│  • Custom Vocabulary            │
│  • Auto-punctuation             │
│  • Auto-capitalize              │
│  • Audio Quality                 │
│                                 │
└─────────────────────────────────┘
```

#### Screen 5: Onboarding (First Launch)
```
┌─────────────────────────────────┐
│                                 │
│          Welcome to             │
│         VoiceFlow ✨            │
│                                 │
│   Voice-to-text, 100% local.    │
│   No subscriptions. No cloud.   │
│                                 │
│   ┌─────────────────────────┐   │
│   │                         │   │
│   │      [Animated GIF]     │   │  ← Demo: Tap → Speak → Text
│   │                         │   │
│   └─────────────────────────┘   │
│                                 │
│   ⚡ Privacy first              │
│   🆓 Free forever               │
│   🧠 On-device AI               │
│                                 │
│   [ Get Started → ]             │
│                                 │
│   Continue with Demo Model      │  ← Tiny (39 MB) wird geladen
│                                 │
└─────────────────────────────────┘
```

### Micro-Interactions
- **Hold-to-Talk Button**: 
  - Press → scale to 0.9 + haptic light
  - Recording → pulse animation + haptic medium
  - Release → scale to 1.0 + haptic success
- **Live Transcription**: Type-out-Animation (smoother als abrupt einfügen)
- **Model-Switch**: Smooth fade transition + small badge animation
- **Success**: Subtle confetti oder checkmark-Animation

### iOS-spezifische Features (nutzen!)
- **Dynamic Island**: Live Activity zeigt Recording-Status wenn App im Background
- **Action Button (iPhone 15 Pro/16/17)**: Hardware-Shortcut konfigurierbar
- **Control Center**: Optional Toggle für Quick-Access
- **Lock Screen Widget**: "Tap to dictate" Button
- **Spotlight Integration**: Searchable transcriptions
- **Siri Shortcuts**: "Hey Siri, dictate to VoiceFlow"

---

## 🛣️ Roadmap

### Phase 1: MVP (4-6 Wochen, ~80h)
**Ziel:** Funktionierende Core-App

- [ ] **Woche 1:** Xcode-Projekt + SwiftUI Setup
  - [ ] Repo anlegen (GitHub)
  - [ ] Xcode Workspace erstellen
  - [ ] App Group konfigurieren
  - [ ] SwiftUI Tab/Screen-Architektur
- [ ] **Woche 2:** Audio-Capture + WhisperKit
  - [ ] AVAudioEngine Setup
  - [ ] WhisperKit Integration
  - [ ] Tiny/Base Model Download on first launch
  - [ ] Basic UI (Home + Settings)
- [ ] **Woche 3:** Recording + Transkription
  - [ ] Hold-to-Talk Button
  - [ ] Live Audio-Visualization (waveform)
  - [ ] Silero VAD
  - [ ] Streaming transcription
- [ ] **Woche 4:** Polish + Onboarding
  - [ ] Onboarding-Flow (5 Screens)
  - [ ] Settings-Screen (vollständig)
  - [ ] Model-Management (Download/Cache)
  - [ ] Error-Handling + Empty States
- [ ] **Woche 5-6:** TestFlight + Bug-Bashing
  - [ ] TestFlight Upload
  - [ ] Eigene Tests
  - [ ] 5 Beta-Tester

### Phase 2: Keyboard Extension (2-3 Wochen)
**Ziel:** Überall einfügen

- [ ] **Woche 7:** Keyboard Extension Setup
  - [ ] Custom Keyboard Target hinzufügen
  - [ ] Mic-Button in Keyboard-Layout
  - [ ] App Group Container-Sharing
- [ ] **Woche 8:** Text-Sharing Pipeline
  - [ ] Main App schreibt Text in Shared Container
  - [ ] Keyboard liest Text + insertText()
  - [ ] Live-Status (Warte-/Recording-/Done-State)
- [ ] **Woche 9:** Keyboard-Polish
  - [ ] Keyboard-Höhe anpassbar
  - [ ] Haptic-Feedback
  - [ ] Toggle Full Keyboard ↔ Mic-Only

### Phase 3: Action Button + Live Activity (1-2 Wochen)
**Ziel:** Hardware-Integration

- [ ] **Woche 10:** Action Button
  - [ ] SiriKit/Shortcuts Integration
  - [ ] App öffnen via Action Button
  - [ ] Auto-Start Recording on Launch
- [ ] **Woche 11:** Live Activity
  - [ ] ActivityKit Setup
  - [ ] Dynamic Island Recording-Indicator
  - [ ] Lock Screen Widget

### Phase 4: Launch (1-2 Wochen)
**Ziel:** App Store

- [ ] **Woche 12:** App Store Vorbereitung
  - [ ] App Store Listing (Name, Description, Screenshots)
  - [ ] ASO (App Store Optimization)
  - [ ] Privacy Nutrition Labels
  - [ ] Privacy Policy URL
- [ ] **Woche 13:** Submission + Marketing
  - [ ] App Store Submission
  - [ ] Reddit Posts (r/iOSProgramming, r/sideproject)
  - [ ] Hacker News "Show HN" Post
  - [ ] Product Hunt Launch
  - [ ] GitHub Repo Public + README

### Phase 5: Post-Launch (ongoing)
- [ ] User Feedback sammeln
- [ ] Bug-Fixes
- [ ] Android-Version (React Native oder native Kotlin?)
- [ ] Custom Vocabulary
- [ ] Multiple Languages (Auto-detect)
- [ ] Cloud-Sync (optional, opt-in)
- [ ] Werbung / Pro-Version

---

## 💰 Monetarisierung (Optionen)

### Option A: Komplett Free + Open Source
- MIT-Lizenz
- Kein Tracking, keine Werbung
- Donations via GitHub Sponsors / Ko-fi
- **Pro:** Trust, Community, schnelles Wachstum
- **Con:** Kein direkter Revenue

### Option B: Freemium
- **Free:** Tiny/Base Modell, alle Core-Features
- **Pro (€4.99 einmalig oder €0.99/Mo):**
  - Small/Large Modell
  - Custom Vocabulary
  - Cloud-Sync (optional)
  - Erweiterte Themes
- **Pro:** Revenue, Privacy-First bleibt gewahrt
- **Con:** Subscription-Fatigue, Updates müssen gepflegt werden

### Option C: Free + Werbung (Marvin's Präferenz lt. Audio)
- Free App, kleine Banner-Ads in Settings/Home
- Optional: "Remove Ads" für €1.99
- **Pro:** Jeder kann App nutzen, kleine Revenue
- **Con:** Verschlechtert UX, User könnten sich beschweren

**Empfehlung:** Option A first (Open Source), später Option B als Pro-Edition wenn App wächst.

---

## 📊 Success Metrics

### MVP (Monat 1)
- App im App Store
- 100+ Downloads
- 4.5+ Stars
- < 5 Crashes pro 1000 Sessions

### 3 Monate
- 1.000+ Downloads
- 50+ GitHub Stars
- Top 50 in "Utilities" Category (DE/US)
- Featured in einem Newsletter / Blog

### 6 Monate
- 10.000+ Downloads
- 200+ GitHub Stars
- 100+ TestFlight-Beta-Tester
- Android-Version in Planung
- Pro-Version (oder Donations) generiert erste €100+

---

## 🛠️ Tech-Entscheidungen (offene Fragen)

| Frage | Optionen | Empfehlung |
|---|---|---|
| **Sprache** | Swift nativ vs. React Native vs. Flutter | **Swift nativ** (beste ANE-Performance, WhisperKit ist Swift-only) |
| **Min. iOS-Version** | iOS 16 / 17 / 18 | **iOS 17** (guter Markt, Live Activities verfügbar) |
| **Whisper-Engine** | WhisperKit (Argmax) vs. whisper.cpp | **WhisperKit** (ANE, aktiv maintained, easy) |
| **Model-Default** | Tiny / Base / Small | **Base** (sweet spot, 74 MB) |
| **Audio-Format** | PCM 16kHz mono / WAV / M4A | **PCM 16kHz mono** (optimal für Whisper) |
| **App-Name** | Handy / VoiceFlow / FlowType / WhisprFree / Talkr | **Abstimmung nötig** |
| **Storage** | CoreData / SwiftData / SQLite / Realm | **SwiftData** (modern, Apple-native) |
| **CI/CD** | GitHub Actions + Fastlane | **GitHub Actions** |
| **Analytics** | Keine / TelemetryDeck / Posthog | **TelemetryDeck** (privacy-friendly, optional) |

---

## 🔗 Referenzen & Inspiration

### Open-Source Vorbilder
- [cjpais/Handy](https://github.com/cjpais/handy) — Desktop-Vorbild (Rust + Tauri)
- [Saik0s/Whisperboard](https://github.com/Saik0s/Whisperboard) — iOS Whisper-App (Referenz)
- [argmaxinc/WhisperKit](https://github.com/argmaxinc/WhisperKit) — DIE Library
- [argmaxinc/argmax-oss-swift](https://github.com/argmaxinc/argmax-oss-swift) — WhisperKit + mehr

### Konkurrenz (für Research)
- Wispr Flow (Cloud, $$$)
- WhisperFlow (Cloud, $$)
- Superwhisper (Lokal, Pro-Paywall)
- Whisper Notes (Lokal, aber kein Keyboard)
- MacWhisper (Mac only)
- OpenWhispr (Cross-platform, Desktop)
- ScribeAI (iOS, lokal)

### Design-References
- iOS 18 HIG (Human Interface Guidelines)
- Whisperboard UI (für Layout-Pattern)
- Apple Voice Memos (für Recording-UX)
- iA Writer (für minimal Text-Editing)

---

## 📝 Next Steps (konkret)

### Diese Woche
- [ ] **Repo anlegen:** `github.com/Marvin22222/handy-ios` (oder Name wählen)
- [ ] **README schreiben:** Vision, Features, Screenshots-Plan
- [ ] **Wireframes erstellen:** Mit Excalidraw/Figma die 5 Screens skizzieren
- [ ] **Xcode-Projekt aufsetzen:** SwiftUI + App Group + Keyboard Extension

### Nächste 2 Wochen
- [ ] WhisperKit integrieren
- [ ] Audio-Capture funktionsfähig
- [ ] Hold-to-Talk Button
- [ ] Tiny-Model testen

### Nächste 4 Wochen
- [ ] MVP fertig (Phase 1)
- [ ] TestFlight erste Beta
- [ ] Feedback von 5 Beta-Testern

---

## 🤔 Offene Entscheidungen

1. **App-Name final?** (Vorschläge: VoiceFlow, FlowType, Talkr, WhisprFree, VoiceKey)
2. **Bundle-ID?** (z.B. `de.marvinschwab.handy`)
3. **Soll Marvis das Xcode-Projekt remote aufsetzen** (via SSH auf einem Mac) oder macht Marvin das lokal?
4. **Wer macht Design?** (Marvin selbst? oder soll Marvis ein Design-System vorschlagen?)
5. **GitHub Org vs. Personal Repo?** (Marvin22222/handy-ios oder eigene Org?)

---

*Plan erstellt am 17.06.2026 von Marvis. Letzte Aktualisierung: 17.06.2026*

# 🎯 VoiceFlow — Implementation Plan (Post-MVP)

**Datum:** 17.06.2026
**Status:** 🟡 Strategische Planung (vor Implementation)
**Owner:** Marvin (Product) + Marvis (Plan & Code) + Cody (Code)
**Ziel:** Saubere, durchdachte, Apple-like Voice-to-Text App

---

## 📋 Executive Summary

Basierend auf Marvin's Anforderungen (17.06.2026):

| Requirement | Status |
|---|---|
| Kein Zeitdruck, Qualität > Speed | ✅ Bestätigt |
| Wie Wispr Flow UX (Live-Transkription im Keyboard) | ✅ Architektur definiert |
| Open-Source-Modelle (Whisper + Parakeet + Breeze + ...) | ✅ Phase 1.5+2 |
| Kostenlos oder sehr günstig (10€/Jahr / 1€/Monat) | ⏳ Entscheidung offen |
| Cleane Apple-App (HIG, modern, klar, aufgeräumt) | 🎯 Hauptfokus dieses Plans |
| Nicht überfüllt, gutes Button-Layout | 🎯 Hauptfokus dieses Plans |
| Detail-Plan für alle fehlenden Sachen | 🎯 **DIESES DOKUMENT** |

**Empfehlung:** Erst 2 Wochen Planung + Detail-Design, dann 6-8 Wochen Implementation.

---

## 💰 Pricing-Strategie (Entscheidungshilfe)

### Option A: Komplett Open Source (MIT)
- ✅ Maximale Reichweite, Trust, Community
- ✅ Kein Backend, keine User-Verwaltung
- ❌ Kein direkter Revenue
- ❌ Wirkt "unprofessionell" für manche User

### Option B: Free + Optional Tip Jar
- ✅ Kein Paywall
- ✅ User können freiwillig zahlen (Ko-fi, GitHub Sponsors)
- ❌ Typische Conversion: 1-3% der User

### Option C: Free + Pro Tier (4.99€ einmalig)
- Free: Whisper Tiny/Base, alle Core-Features
- Pro (4.99€ einmalig): Whisper Small/Large, Parakeet, Breeze, Cohere, Custom Vocabulary, iCloud Sync
- ✅ Einmalig kaufen ist im Apple-Kosmos beliebt
- ✅ Pro-Features sind echte Differentiators
- ❌ Manche User wollen Abo

### Option D: Subscription (1€/Mo, 10€/Jahr)
- Free Tier mit Limit (z.B. 30 Min/Monat)
- Pro Unlimited: 1€/Monat oder 10€/Jahr
- ✅ Recurring Revenue
- ❌ Subscription-Fatigue
- ❌ Apple nimmt 15-30% Cut

### Option E: Werbung in App (Marvin's Idee)
- Free, mit kleinen Bannern in Settings/History
- ❌ Verschiechtert UX
- ❌ User beschweren sich über Werbung
- ❌ Sehr geringer Revenue (<100€/Monat bei 10k Usern)

### 🎯 Meine Empfehlung: **Option C — Free + Pro Tier**

**Warum:**
1. **Einmaliger Kauf** ist im iOS-Kosmos beliebt (1Password, Things, Bear)
2. **Pro-Features** sind echte Differentiators (große Modelle, mehr Sprachen)
3. **Kein Backend nötig** — nur StoreKit Framework
4. **Kein Subscription-Management**
5. Apple-Friendly: 70/30 Revenue-Split (85/15 nach 1 Jahr)
6. User können testen ohne Commitment

**Pricing:**
- Free: Whisper Tiny + Base, alle Core-Features
- Pro (4.99€ einmalig): Whisper Small + Large, Parakeet, Breeze, GigaAM, Cohere, iCloud Sync, Custom Vocabulary, erweiterte Themes
- Optional später: Family Sharing (1.99€ zusätzlich)

**StoreKit Integration:**
- `Product` für Pro Unlock (non-consumable)
- `Transaction.updates` für Käufe
- LocalStorage: `isProUser: Bool` in UserDefaults
- Kein Backend nötig

---

## 🎨 Apple-Design-Philosophie (HIG-konform)

### Apple's Design Principles (für VoiceFlow adaptiert)

1. **Clarity** — Jedes Element hat einen klaren Zweck
2. **Deference** — Content im Vordergrund, UI zurückhaltend
3. **Depth** — Schichten schaffen visuelle Hierarchie
4. **Consistency** — iOS-Konventionen respektieren

### Design-Sprache: "Modern iOS 18"

**Inspirationen:**
- Apple Voice Memos (Aufnahme-Pattern)
- Apple Translate (Clean, minimalistisch)
- Bear App (Typography-Fokus)
- Things 3 (Micro-Interactions)
- Apple Music (Dynamic Island Patterns)

**Kern-Entscheidungen:**
- ✅ **Dark Mode by Default** (OLED-friendly, "Hacker-Vibe")
- ✅ **Light Mode optional** (Apple-konform)
- ✅ **System-Fonts** (SF Pro, SF Pro Rounded)
- ✅ **SF Symbols** für Icons (nicht custom)
- ✅ **Liquid Glass** Vibes (subtle blurs, translucency)
- ✅ **Dynamic Island** als Recording-Indicator
- ❌ Keine Custom-Fonts (zu "fischig")
- ❌ Keine Custom-Icons wo SF Symbols reichen

### Layout-Grid

**Spacing (8pt Grid):**
```
xs: 4pt   (icon padding)
sm: 8pt   (inline spacing)
md: 16pt  (default spacing)
lg: 24pt  (section spacing)
xl: 32pt  (large gaps)
xxl: 48pt (major sections)
```

**Safe Areas:**
- Top: 47pt (Dynamic Island) oder 0pt (compact)
- Bottom: 34pt (home indicator) oder 0pt

**Touch Targets:**
- Minimum: 44×44pt (Apple HIG)
- Buttons: 50pt standard, 60pt large
- List rows: 56pt minimum

---

## 📱 Screen-by-Screen UI/UX Detail-Plan

### SCREEN 1: Home (Hauptbildschirm)

**Zweck:** Schneller Zugriff auf Diktier-Funktion

**Layout (groß, iPhone 15 Pro):**
```
┌─────────────────────────────────┐
│                          ⚙️     │ ← Top: nur Settings-Icon
│                                 │    (kein Titel, clean)
│                                 │
│                                 │ ← Spacing xxl: 96pt oben
│                                 │
│        VoiceFlow                │ ← App-Name (Title 2, 22pt)
│                                 │    Single line, zentriert
│                                 │
│                                 │
│                                 │
│                                 │
│         ╭──────────────╮        │
│         │              │        │ ← Mic-Button
│         │      🎤      │        │    Größe: 200×200pt
│         │              │        │    Color: appAccent
│         │              │        │    Position: zentriert
│         ╰──────────────╯        │    30% vom oberen Rand
│                                 │
│       Press and hold           │ ← Hint (Footnote, 13pt, secondary)
│                                 │
│                                 │    KEIN Text "Tap and hold to dictate"
│                                 │    (zu verbose, sieht nach Onboarding aus)
│                                 │
│                                 │
│  ┌──────┬─────────┬──────┐     │
│  │ 🏠   │  ⓘ      │  ⋯   │     │ ← Bottom: minimal navigation
│  │ Home │ About   │ More │     │    (NICHT TabBar mit 4 Tabs)
│  └──────┴─────────┴──────┘     │    (zu cluttered)
│                                 │
└─────────────────────────────────┘
```

**Warum nicht TabBar?**
- 4 Tabs wirken überfüllt auf kleinem Screen
- Home ist 95% der Nutzung — sollte Full-Screen sein
- Andere Screens sind selten: Settings (1× pro Woche), Models (1× pro Monat), History (gelegentlich)

**Alternative: Sheet-basierte Navigation**
- Home ist Full-Screen
- Tap auf ⚙️ öffnet Settings als Sheet (halb-transparent)
- Swipe down to dismiss
- Models: lange nicht da → "Manage Models" Link in Settings
- History: "View Past" Button unter dem letzten Transcription-Result

**Micro-Interactions:**
- Mic-Button tap: scale 1.0 → 0.92 (spring)
- Mic-Button release: scale 0.92 → 1.0 (spring)
- Recording start: pulse-ring animation (1.5s loop)
- Recording stop: tap with haptic success
- Transcription done: confetti-emoji OR checkmark

**Empty States:**
- Noch keine Aufnahme: nur Hint "Press and hold"
- Nach Aufnahme: zeigt transkribierten Text mit Action-Buttons

---

### SCREEN 2: Recording (Active)

**Zweck:** Visuelles Feedback während Aufnahme

**Layout:**
```
┌─────────────────────────────────┐
│                          ✕     │ ← Close (links oben, dezent)
│                                 │
│                                 │
│         ● Recording             │ ← Title (Title 2, 22pt)
│                                 │    Pulsing red dot
│                                 │
│                                 │
│    ╭────────────────────────╮   │
│    │ ▁▃▆█▆▃▁▃▆█▆▃▁▃▆█▆▃▁▃   │   │ ← Waveform (200pt breit)
│    │                        │   │    Animated bars
│    │                        │   │    Color: appAccent
│    ╰────────────────────────╯   │
│                                 │
│                                 │
│                                 │
│                                 │
│                                 │
│         "Hallo, ich bin"        │ ← Live partial text
│                                 │    (Title 3, 20pt)
│                                 │    Crossfade animation
│                                 │    Max 3 lines, dann scroll
│                                 │
│                                 │
│                                 │
│                                 │
│                                 │
│         ╭──────────────╮        │
│         │      ⏹       │        │ ← Stop-Button (140×140pt)
│         │              │        │    Red, etwas kleiner als Mic
│         ╰──────────────╯        │
│                                 │
│         Release to insert      │ ← Hint
│                                 │
│  0:08                            │ ← Duration (caption)
│                                 │
└─────────────────────────────────┘
```

**Animationen:**
- Pulse-Dot: opacity 1.0 → 0.4 → 1.0 (1s loop)
- Waveform: continuous animation (60fps)
- Partial text: opacity 0 → 1 (crossfade) wenn neue Worte kommen
- Stop-Button: erscheint mit spring animation (scale 0 → 1)

---

### SCREEN 3: Result (Nach Aufnahme)

**Zweck:** Anzeige + Aktionen für transkribierten Text

**Layout:**
```
┌─────────────────────────────────┐
│  ← Back      Transcribed ✓    │ ← Top bar
│                                 │
│                                 │
│                                 │
│  Hallo, ich bin Marvin und    │ ← Editable text
│  das ist eine Sprachnachricht │    (Body, 17pt)
│  an dich Marvis, meinem        │    Multi-line
│  AI-Assistenten.               │    Auto-focus für Edit
│                                 │    Cursor am Ende
│                                 │
│                                 │
│                                 │
│                                 │
│                                 │
│  Whisper Base · 0:08 · 95%     │ ← Metadata (caption)
│  confidence · English          │    Subtle gray
│                                 │
│                                 │
│                                 │
│  ┌─────────────────────────┐  │
│  │ 📋 Copy                 │  │ ← Action-Buttons (sekundär)
│  ├─────────────────────────┤  │    Tap = haptic light
│  │ 📤 Share                │  │
│  ├─────────────────────────┤  │
│  │ 🔄 Re-record            │  │
│  └─────────────────────────┘  │
│                                 │
│  ┌─────────────────────────┐  │
│  │   ⏎ Insert to field    │  │ ← Primary Action (groß)
│  └─────────────────────────┘  │
│                                 │
└─────────────────────────────────┘
```

**Action-Verhalten:**
- **Copy:** kopiert in Zwischenablage, toast "Copied ✓"
- **Share:** iOS Share Sheet
- **Re-record:** zurück zu Recording
- **Insert:** bei Keyboard-Trigger → fügt ins Textfeld ein, Keyboard schließt sich

---

### SCREEN 4: Settings (Sheet von Home)

**Zweck:** Alle Konfigurationen an einem Ort

**Layout:**
```
┌─────────────────────────────────┐
│  × Done       Settings          │ ← Modal sheet (dragged to dismiss)
│─────────────────────────────────│
│                                 │
│  ⓘ VoiceFlow v0.1.0            │ ← About (small header)
│                                 │
│  MODEL                           │
│  ┌─────────────────────────────┐│
│  │ Active                  →  ││
│  │ Whisper Base · 74 MB        ││
│  ├─────────────────────────────┤│
│  │ Manage Models           →  ││
│  │ Download, delete, update    ││
│  └─────────────────────────────┘│
│                                 │
│  APPEARANCE                     │
│  ┌─────────────────────────────┐│
│  │ Theme      ◉ Dark ○ Light  ││
│  │ Accent     ◉ Indigo ...    ││
│  └─────────────────────────────┘│
│                                 │
│  KEYBOARD                        │
│  ┌─────────────────────────────┐│
│  │ Setup Guide             →  ││  ← First-time: "Set up VoiceFlow Keyboard"
│  │ Allow Full Access           ││
│  │ Test Keyboard           →  ││
│  └─────────────────────────────┘│
│                                 │
│  ACTION BUTTON                   │
│  ┌─────────────────────────────┐│
│  │ Setup Guide             →  ││
│  └─────────────────────────────┘│
│                                 │
│  ABOUT                           │
│  ┌─────────────────────────────┐│
│  │ View on GitHub           →  ││
│  │ Privacy Policy           →  ││
│  │ Version 0.1.0              ││
│  └─────────────────────────────┘│
│                                 │
└─────────────────────────────────┘
```

**Warum als Sheet?**
- Settings ist selten benutzt → muss nicht Full-Screen sein
- Sheet ist iOS-konventioneller Modal
- Drag-to-dismiss ist smooth

---

### SCREEN 5: Models Management (innerhalb Settings)

**Zweck:** Modelle downloaden/löschen/auswählen

**Layout:**
```
┌─────────────────────────────────┐
│  ← Back      Models             │
│─────────────────────────────────│
│                                 │
│  ⓘ Choose a transcription       │
│  model. Different models offer  │
│  different accuracy & speed.    │
│                                 │
│  DOWNLOADED                      │
│  ┌─────────────────────────────┐│
│  │ ⚡ Whisper Base         ✓ ││  ← Active
│  │ 74 MB · Multilingual (99+)  ││
│  │ Acc ████░ Speed █████       ││
│  │                  Delete     ││
│  ├─────────────────────────────┤│
│  │ ⚡ Whisper Tiny            ││  ← Downloaded, inactive
│  │ 39 MB · Multilingual (99+)  ││
│  │ Acc ███░░ Speed █████       ││
│  │              Activate       ││
│  └─────────────────────────────┘│
│                                 │
│  AVAILABLE FOR DOWNLOAD          │
│  ┌─────────────────────────────┐│
│  │ 🌟 Cohere Transcribe      ││  ← Pro only
│  │ 1.7 GB · 100+ languages    ││
│  │ Acc █████ Speed ██░░░       ││
│  │ Best accuracy               ││
│  │              Download ↓ 🔒 ││  ← Lock icon for Pro
│  ├─────────────────────────────┤│
│  │ ⚡ Parakeet TDT v3        ││  ← Pro only
│  │ 500 MB · 25 EU languages   ││
│  │              Download ↓ 🔒 ││
│  └─────────────────────────────┘│
│                                 │
│  STORAGE: 113 MB / 50 GB free  │
│                                 │
└─────────────────────────────────┘
```

**Pro-Feature-Gating:**
- Free User sehen Pro-Models mit 🔒 Lock-Icon
- Tap auf Lock: "Upgrade to Pro" Sheet
- Pro User sehen alle Modelle ohne Lock

---

### SCREEN 6: Keyboard Extension (innerhalb WhatsApp/Slack/etc.)

**Zweck:** Live-Transkription direkt im Keyboard

**Layout (3 Modi):**

#### Modus 1: Standard Keyboard (QWERTY)
```
┌─────────────────────────────────┐
│  q w e r t z u i o p ü         │ ← Standard QWERTY
│  a s d f g h j k l ö ä        │    System-Layout
│  ⇧ y x c v b n m ⌫            │
│  123 🌐 🎤  space  . return   │ ← Mic-Button links
└─────────────────────────────────┘
                                    Höhe: ~280pt
                                    Mic-Button: 36×36pt, appAccent
```

#### Modus 2: Recording (Hold Mic)
```
┌─────────────────────────────────┐
│                                 │
│       ● Recording               │ ← Pulsing red dot
│       "Hallo ich bin..."        │ ← Live text (Title 3)
│                                 │
│       ╭──────────────╮          │
│       │      ⏹       │          │ ← Big stop button
│       ╰──────────────╯          │
│                                 │
│       Release to insert        │ ← Hint
│                                 │
└─────────────────────────────────┘
                                    Volle Höhe (~350pt)
                                    KEINE QWERTY während Recording
                                    User kann nichts falsch tippen
```

#### Modus 3: Processing
```
┌─────────────────────────────────┐
│                                 │
│       ⏳ Transcribing...        │ ← Spinner
│                                 │
│       "Hallo ich bin Marvin"    │ ← Final text preview
│                                 │
│       ╭──────────────────╮     │
│       │   ⏎ Insert       │     │ ← Insert button
│       ╰──────────────────╯     │
│                                 │
└─────────────────────────────────┘
```

---

### SCREEN 7: History (Sheet von Home)

**Zweck:** Vergangene Transkriptionen ansehen

**Layout:**
```
┌─────────────────────────────────┐
│  ← Back      History            │
│─────────────────────────────────│
│                                 │
│  🔍 Search                     │ ← Optional Search
│                                 │
│  ┌─────────────────────────────┐│
│  │ "Hallo ich bin Marvin"      ││ ← Latest first
│  │ Whisper Base · English      ││
│  │ 2 minutes ago           > ││
│  ├─────────────────────────────┤│
│  │ "Reminder: buy milk"        ││
│  │ Whisper Base · German       ││
│  │ Yesterday              >  ││
│  ├─────────────────────────────┤│
│  │ "Meeting notes: Q2..."      ││
│  │ Whisper Small · English     ││
│  │ 2 days ago              >  ││
│  └─────────────────────────────┘│
│                                 │
│  [Clear All]                    │ ← Bottom button
│                                 │
└─────────────────────────────────┘
```

---

## 🎯 Micro-Interactions & Animationen

### Hold-to-Talk Button (Home Screen)

```
Idle:    scale = 1.0, kein pulse
Pressed: scale = 0.92 (spring 0.3s, damping 0.6)
         haptic: .light
Recording: scale = 0.92, pulse-ring animiert
           haptic: .medium
Released: scale = 1.0 (spring 0.3s)
          haptic: .success
```

### Pulse Ring (während Recording)
```swift
withAnimation(.easeInOut(duration: 1.5).repeatForever(autoreverses: false)) {
    pulseScale = 1.3
    pulseOpacity = 0
}
```

### Live Transcription (Keyboard)
```
New word arrived:
  - Fade in: opacity 0 → 1 (0.2s)
  - Slide: y -10 → 0 (spring)
  - Color: accent (transient) → white (settled)
```

### Model Switch (Home)
```
Old model fades out (0.2s)
New model fades in (0.2s) + slight scale-up
Haptic: .light on selection
```

### Navigation (Sheet)
```
Settings opens:
  - Slide up from bottom
  - Background blur
  - Drag handle visible
Settings closes:
  - Slide down OR drag down by user
  - Haptic on dismiss
```

---

## 🚨 Error States & Edge Cases

### Microphone Permission Denied
```
┌─────────────────────────────────┐
│                                 │
│         🎤                      │
│                                 │
│   Microphone Access Required    │
│                                 │
│   VoiceFlow needs microphone    │
│   access to transcribe speech.  │
│                                 │
│   [Open Settings]               │ ← Deep-link to Settings
│                                 │
└─────────────────────────────────┘
```

### Model Not Downloaded
```
┌─────────────────────────────────┐
│  No Model Selected              │
│                                 │
│  Choose a model to start        │
│  dictating.                     │
│                                 │
│  [Download Whisper Base]        │ ← Quick action
│                                 │
└─────────────────────────────────┘
```

### Transcription Failed
```
┌─────────────────────────────────┐
│  ⚠️ Transcription Failed        │
│                                 │
│  Could not transcribe audio.    │
│  Please try again.              │
│                                 │
│  [Retry]  [Cancel]              │
│                                 │
└─────────────────────────────────┘
```

### No Internet (offline - shouldn't matter, but...)
```
┌─────────────────────────────────┐
│  ℹ️ Offline Mode                │
│                                 │
│  VoiceFlow works offline.       │
│  All processing happens on      │
│  your device.                   │
│                                 │
└─────────────────────────────────┘
```

### Low Storage
```
"Banner oben: Only 500 MB free. Some models need 1+ GB."
[Tap to manage storage]
```

---

## ♿ Accessibility

### VoiceOver
- Mic-Button: "Hold to start dictation"
- Recording: "Recording. Double tap to stop"
- Result: "Transcribed text. Double tap to edit"
- Live text: announced as words appear (rate-limited)

### Dynamic Type
- All text uses semantic styles (.title, .body, etc.)
- Layouts reflow gracefully up to .accessibility5
- Mic-Button stays usable at all sizes

### Reduce Motion
- Pulse-ring animation: disabled
- All transitions use cross-fade instead of slide
- Scale animations removed

### High Contrast
- All text meets WCAG AA (4.5:1)
- Accent colors have alternatives for High Contrast mode
- VoiceOver focus rings visible

---

## 🎨 Animation Specs (Detail)

| Element | Animation | Duration | Curve |
|---|---|---|---|
| Mic button press | scale 1.0 → 0.92 | 0.3s | spring(0.6) |
| Mic button release | scale 0.92 → 1.0 | 0.3s | spring(0.6) |
| Pulse ring | scale 1.0 → 1.3, opacity 1 → 0 | 1.5s loop | easeInOut |
| Recording dot | opacity 1.0 → 0.4 | 1.0s loop | easeInOut |
| Waveform bars | amplitude | continuous | linear |
| Sheet open | translateY 100% → 0 | 0.3s | spring(0.8) |
| Sheet close | translateY 0 → 100% | 0.25s | easeOut |
| Text fade-in | opacity 0 → 1 | 0.2s | easeOut |
| Tab switch | cross-fade | 0.2s | easeInOut |
| Model badge | scale 0.8 → 1.0 | 0.3s | spring(0.7) |
| Confetti | particles | 2s | easeOut |

---

## 🛣️ Implementation Roadmap (Detailliert)

### Phase 1: Foundation (CURRENT — already done)
- ✅ Xcode project setup
- ✅ Models, Services, Views skeleton
- ✅ Coding conventions
- ✅ SETUP.md

### Phase 2: Core UX (Polish — 3 weeks)
**Ziel:** Apple-grade UI quality

**Issue #19: Home Screen Polish**
- Hold-to-talk button (already exists, refine)
- Pulse animation
- Haptic feedback
- Result display with metadata
- Acceptance: Feels like an Apple app

**Issue #20: Recording UX Polish**
- Live waveform (60fps smooth)
- Live partial text (cross-fade animation)
- Duration counter
- Stop button
- Acceptance: User knows exactly what's happening

**Issue #21: Settings as Sheet**
- Refactor Settings to be presented as modal sheet
- Re-organize sections
- Add Keyboard setup guide
- Add Action Button setup guide
- Acceptance: Settings feels native

**Issue #22: Empty States & Errors**
- "No model selected" state
- Permission denied state
- Transcription failed state
- Offline state
- Acceptance: All edge cases handled gracefully

**Issue #23: Result View Polish**
- Editable text field with proper cursor
- Copy with haptic + toast
- Share sheet integration
- Re-record button
- Acceptance: Result flow is smooth

### Phase 3: Custom Keyboard (4 weeks)
**Ziel:** Wispr Flow-like UX in any app

**Issue #24: Keyboard Extension Setup**
- QWERTY layout using UIInputViewController
- Mic-Button in layout
- Mic-Button → URL-Schema → Companion-App
- Acceptance: Keyboard visible in any app

**Issue #25: Live Transcription in Keyboard**
- Poll AppGroup every 200ms
- Display partial text
- 3-mode switching (Idle/Recording/Processing)
- Acceptance: User sees transcription live in keyboard

**Issue #26: Companion-App Background Service**
- URL-Schema handler
- Background audio session
- Picture-in-Picture like overlay
- Acceptance: Companion app runs invisibly

**Issue #27: Stop & Insert Flow**
- Stop button in keyboard
- Companion app finalizes
- AppGroup sync
- Keyboard inserts text
- Acceptance: Smooth end-to-end

### Phase 4: Action Button + Live Activity (2 weeks)
**Ziel:** Hardware-Integration

**Issue #28: AppIntents Setup**
- `AppIntent` for "Start Dictation"
- `AppShortcutsProvider`
- Donate intents to Siri
- Acceptance: VoiceFlow appears in Action Button settings

**Issue #29: Live Activity (Dynamic Island)**
- ActivityKit setup
- Recording indicator widget
- Compact + Minimal + Expanded views
- Acceptance: Recording status visible in Dynamic Island

**Issue #30: Background Audio Session**
- UIBackgroundModes: audio
- AVAudioSession configuration
- Continuity across app states
- Acceptance: Recording continues when app backgrounded

### Phase 5: Multi-Model + Pro Tier (4 weeks)
**Ziel:** Differentiation through more models

**Issue #14: Parakeet TDT v3 (FluidAudio)** — already created
**Issue #15: Breeze ASR 25** — already created
**Issue #16: GigaAM v3** — already created
**Issue #17: Language Auto-Detection** — already created

**Issue #31: StoreKit Pro Tier**
- Product definition
- Purchase flow
- Receipt validation
- Restore purchases
- Acceptance: Pro features unlock after purchase

**Issue #32: Pro Feature Gating**
- Lock UI for free users
- "Upgrade to Pro" sheet
- Local receipt verification
- Acceptance: Free/Pro distinction clear

### Phase 6: App Store Launch (2 weeks)
**Ziel:** Public release

**Issue #33: App Icon Design** — already created
**Issue #10: Demo GIF/Video** — already created
**Issue #34: App Store Listing**
- Description
- Screenshots (all sizes)
- Keywords
- Privacy nutrition labels
- Acceptance: App Store ready

**Issue #35: TestFlight Beta**
- Internal testing
- 10-20 beta testers
- Feedback collection
- Bug fixes
- Acceptance: Ready for public launch

**Issue #36: Marketing**
- Hacker News post
- Reddit r/iOSProgramming
- Product Hunt
- Twitter launch
- Acceptance: 100+ downloads in week 1

---

## 🤝 Was baut Marvis vs. Cody

### Marvis (Plan, Architektur, Orchestration)
- ✅ Strategic planning (THIS DOCUMENT)
- ✅ UI/UX specification (alle Screens)
- ✅ Coding conventions
- ✅ Architecture decisions
- ✅ Code reviews
- ✅ Documentation
- ✅ GitHub management (issues, milestones, PRs)
- ✅ Marketing content

### Cody (Implementation)
- 🔨 Swift code (Views, Services, etc.)
- 🔨 Unit tests
- 🔨 Bug fixes
- 🔨 UI refinements
- 🔨 Integration of dependencies (WhisperKit, etc.)
- 🔨 Build & test on Mac

### Marvin (Product Owner)
- 👤 Design decisions (Apple-y feel)
- 👤 Final UI approval
- 👤 App Store submission
- 👤 Marketing strategy
- 👤 Pricing decisions

---

## 📋 Was Cody als Erstes macht (nach diesem Plan)

### Sprint 1 (1-2 Wochen): Polish the existing UI

**Issue #19: Home Screen Polish**
- Refactor Mic-Button (already exists, needs polish)
- Add pulse animation
- Add haptics
- Improve result display

**Issue #20: Recording UX Polish**
- Waveform component (60fps)
- Live partial text component
- Duration counter

**Issue #22: Empty States & Errors**
- Create reusable error views
- Wire them up in HomeViewModel

### Sprint 2 (1-2 Wochen): Keyboard Extension

**Issue #24: Keyboard Extension Setup**
- Create KeyboardViewController with QWERTY
- Add mic button
- Wire up URL scheme

**Issue #25: Live Transcription in Keyboard**
- Polling timer
- 3-mode UI

### Sprint 3 (2 Wochen): Action Button + Live Activity

**Issue #28: AppIntents Setup**
**Issue #29: Live Activity**

---

## 🎯 Acceptance Criteria für "Apple-grade" Quality

Wenn wir fertig sind, muss die App folgende Kriterien erfüllen:

### Visual Quality
- [ ] Keine offensichtlichen Custom-Fonts
- [ ] Alle Icons sind SF Symbols
- [ ] Spacing folgt 8pt-Grid
- [ ] Dark Mode ist default + polished
- [ ] Keine "fischigen" Custom-Designs
- [ ] Fühlt sich an wie eine Apple-App

### Animation Quality
- [ ] Alle Transitions sind smooth (60fps)
- [ ] Haptic Feedback bei allen wichtigen Actions
- [ ] Pulse-Animation bei Recording
- [ ] Live-Text fade-in/out smooth
- [ ] Spring-Animationen (nicht linear)

### Code Quality
- [ ] 100% SwiftLint-clean
- [ ] SwiftFormat-konform
- [ ] DocC comments auf allen public APIs
- [ ] MARK sections überall
- [ ] Test coverage > 70%
- [ ] Keine force-cast / force-try

### UX Quality
- [ ] Onboarding ist selbsterklärend
- [ ] Alle Edge Cases haben States
- [ ] Permission-Flow ist smooth
- [ ] Keyboard-Setup ist einfach
- [ ] Action-Button-Setup ist einfach
- [ ] Errors haben actionable Fix-Its

---

## 📅 Geschätzter Zeitplan

| Phase | Dauer | Status |
|---|---|---|
| Planung (dieses Dokument) | 1 Woche | 🟡 In Arbeit |
| Phase 2: UI/UX Polish | 3 Wochen | 🔴 Pending |
| Phase 3: Custom Keyboard | 4 Wochen | 🔴 Pending |
| Phase 4: Action Button | 2 Wochen | 🔴 Pending |
| Phase 5: Multi-Model + Pro | 4 Wochen | 🔴 Pending |
| Phase 6: App Store Launch | 2 Wochen | 🔴 Pending |
| **TOTAL bis App Store** | **~16 Wochen (~4 Monate)** | |

---

## 💡 Offene Punkte für Marvin

1. **Pricing-Modell:** Option C (Free + Pro 4.99€ einmalig) — einverstanden?
2. **Tab vs. Sheet Navigation:** Sheet-basierte Settings — einverstanden?
3. **Werbung:** Komplett weglassen — einverstanden?
4. **Pro-Features:** Liste oben — soll ich was ändern?
5. **Domain:** voiceflow.app kaufen (~12€/Jahr)?
6. **GitHub Org:** voiceflow org erstellen oder Marvin22222/voiceflow behalten?

---

*Plan erstellt: 17.06.2026 (Abends)*
*Letzte Aktualisierung: 17.06.2026*
*Marvis (Marvin's AI Assistant)*

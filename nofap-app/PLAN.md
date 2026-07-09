# Apex - NoFap App Detailplan

**Status:** Planning
**Focus:** MODERN CLEAN MINIMAL UI/UX
**Erstellt:** 2026-05-14
**Design Ethos:** Linear meets Apple Health – weniger ist mehr

---

## 1. Design Ethos: "Quiet Luxury"

### Die Wahrheit über Farbe
**Zu viele Farben = billig wirken.** Premium Apps nutzen:
- Monochromatisch (ein Akzent)
- Oder ein starkes visuelles Element (unsere Fire Animation)
- Alles andere tritt zurück

### Vorbilder
| App | Was wir lernen | Warum gut |
|-----|----------------|-----------|
| **Linear** | Near-monochromatic, ein Accent | Ultra-clean, professionell |
| **Apple Health** | Weiß als Standard, ein Akzent | Klar, fokussiert |
| **Notion** | Near-zero color, nur Text hierarchy | Elegant, timeless |
| **Arc Browser** | Minimal UI, einzigartige Interaktion | Futuristisch |

### Unser Approach
**EIN Akzent: Weiß-invertiert (dark mode)** + **Fire Orange NUR für Streak/Progress**
- Der Rest: **Reines Weiß, Graustufen, Schwarzes**
- Kein Blau, kein Gradient-Geschwafel
- Fire Orange NUR beim Streak-Counter

---

## 2. Color Palette (MINIMAL)

```dart
// app_colors.dart

// Background (WHITE - cleanest possible)
const background = Color(0xFFFFFFFF);
const backgroundSecondary = Color(0xFFF5F5F7);

// Text (Apple-style)
const textPrimary = Color(0xFF000000);      // Pure black
const textSecondary = Color(0xFF86868B);    // Apple gray
const textTertiary = Color(0xFFAEAEB2);     // Light gray

// Accent: FIRE ORANGE (only where it matters)
const accentFire = Color(0xFFFF9500);        // Apple orange
const accentFireLight = Color(0xFFFFD60A);  // For gradients

// Streak Heatmap (grayscale with fire accent)
const streakClean = Color(0xFF000000);       // Black dot = clean day
const streakRelapse = Color(0xFFE5E5EA);     // Light gray = relapse
const streakToday = Color(0xFFFF9500);       // Orange ring = today

// Success/Error (minimal use)
const success = Color(0xFF34C759);           // Green (only for wins)
const error = Color(0xFFFF3B30);            // Red (only for relapse)

// No gradients. No blue. No purple. Just clean.
```

### Warum kein Dark Mode default?
- **Light ist moderner** als Dark (Apple, Linear, Notion)
- Clean = White Space = Premium
- Dark kommt später (optional toggle)

---

## 3. Typography (Inter - same family, different weights)

```dart
// app_typography.dart

// Font: Inter (free, MIT)
// Weights: 400 (Regular), 500 (Medium), 600 (SemiBold), 700 (Bold)

// Display - Big Numbers
displayLarge: Inter, 700, 80sp     // Streak Counter "23"
displayMedium: Inter, 700, 56sp    // Milestones
displaySmall: Inter, 600, 40sp     // Level numbers

// Headlines
headlineLarge: Inter, 600, 28sp    // Screen titles
headlineMedium: Inter, 600, 22sp   // Section headers
headlineSmall: Inter, 600, 18sp    // Card titles

// Body
bodyLarge: Inter, 400, 17sp       // Primary text
bodyMedium: Inter, 400, 15sp     // Secondary
bodySmall: Inter, 400, 13sp       // Captions

// Labels
labelLarge: Inter, 500, 15sp      // Buttons
labelMedium: Inter, 500, 13sp    // Tags
labelSmall: Inter, 500, 11sp     // Micro labels

// Line Height: 1.2 for headlines, 1.5 for body
// Letter Spacing: -0.02em for large text (Apple style)
```

---

## 4. Spacing & Layout (8pt Grid + Apple's Padding)

```dart
// app_spacing.dart

// 8pt Grid
const spacing4 = 4.0;
const spacing8 = 8.0;
const spacing12 = 12.0;
const spacing16 = 16.0;
const spacing20 = 20.0;
const spacing24 = 24.0;
const spacing32 = 32.0;
const spacing48 = 48.0;
const spacing64 = 64.0;

// Apple's Safe Area Standard
const horizontalPadding = 20.0;   // Links/Rechts
const verticalPadding = 16.0;     // Oben/Unten

// Cards (minimal border-radius, not rounded)
const radiusSmall = 10.0;     // Buttons
const radiusMedium = 14.0;    // Cards
const radiusLarge = 20.0;     // Modals
```

---

## 5. Screen Designs (Clean & Minimal)

### 5.1 Home Screen (MAIN - Fokus)

```
┌────────────────────────────────────────────┐
│  (Safe Area Top)                           │
│                                            │
│                                            │
│                                            │
│                 23                          │
│               days                         │
│                                            │
│           longest: 47                      │
│                                            │
│                                            │
│    ─────────────────────────────           │
│                                            │
│    Level 5 · 650 / 1,000 XP               │
│    [████████░░░░░░░░░░░░░░░]              │
│                                            │
│                                            │
│    ┌────────────────────────────────┐      │
│    │                                │      │
│    │      Check In Today            │      │
│    │                                │      │
│    └────────────────────────────────┘      │
│                                            │
│                                            │
│  ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─         │
│  │      │      │      │                    │
│  🏠     📅     🏆     👤                   │
│  Home  Calendar  Badges  Profile            │
└────────────────────────────────────────────┘

KEY DESIGN DECISIONS:
- Numbers are BIG and BLACK (not colored)
- White background (no dark)
- Fire Orange appears NUR in progress bar
- Minimal chrome - content is king
- Bottom nav: line icons, not filled
```

### 5.2 Streak Hero Component (Clean Version)

```
                    23
                   days

           ●─────────────────
           longest streak
                 47


Animation:
- Numbers fade in on load (200ms)
- On streak increase: number scales up (1.0 → 1.1) then settles
- Fire flame: subtle, grayscale with orange, small (not overwhelming)
```

### 5.3 Check-In Screen (Minimal Modal)

```
┌────────────────────────────────────────────┐
│                                            │
│  How are you feeling today?                │
│                                            │
│                                            │
│        ○      ●      ○      ○      ○       │
│        1      2      3      4      5        │
│                                            │
│                                            │
│    Energy                      Stress      │
│    ●●●○○                      ●●○○○        │
│                                            │
│                                            │
│    ┌────────────────────────────────┐      │
│    │          Check In             │      │
│    └────────────────────────────────┘      │
│                                            │
│                                            │
└────────────────────────────────────────────┘

- Mood: simple circles, not emoji
- Energy/Stress: minimal dots
- One primary button
- No visual noise
```

### 5.4 Calendar Screen (Clean Heatmap)

```
┌────────────────────────────────────────────┐
│                                            │
│  May 2026                                  │
│                                            │
│     M   T   W   T   F   S   S             │
│                                    1       │
│     2   3   4   5   6   7   8             │
│     ●   ●   ●   ●   ○   ○   ○             │
│     9  10  11  12  13  14  15             │
│     ●   ●   ●   ○   ○   ○   ○             │
│                                            │
│                                            │
│  ● Clean     ○ Relapse     Today ○        │
│                                            │
│                                            │
│  This month: 12 days clean                 │
│  Longest streak: 8 days                   │
│                                            │
└────────────────────────────────────────────┘

- Simple dots, not colored heatmap
- Black = clean, gray = relapse
- Orange ring for today
- Minimal legend
- Stats below in small text
```

### 5.5 Achievements Screen (Grid)

```
┌────────────────────────────────────────────┐
│                                            │
│  Achievements                        8/24 │
│                                            │
│  ┌────────┐ ┌────────┐ ┌────────┐          │
│  │   🏆   │ │   🔥   │ │   ⭐   │          │
│  │  7-day │ │ 30-day │ │100-day │          │
│  │  Done  │ │  Done  │ │Locked  │          │
│  └────────┘ └────────┘ └────────┘          │
│  ┌────────┐ ┌────────┐ ┌────────┐          │
│  │   📅   │ │   🎯   │ │   💪   │          │
│  │Consist │ │NoRelaps│ │ Phoenix│          │
│  │ Locked │ │ Locked │ │ Locked │          │
│  └────────┘ └────────┘ └────────┘          │
│                                            │
│                                            │
└────────────────────────────────────────────┘

- Locked = grayscale (not colored with lock icon)
- Unlocked = black with subtle orange accent
- Simple, even grid
```

### 5.6 Profile Screen (Minimal)

```
┌────────────────────────────────────────────┐
│                                            │
│            A                              │
│         Level 5                            │
│        Warrior                             │
│                                            │
│    Member since January 2026               │
│                                            │
│    ─────────────────────────────           │
│                                            │
│    Current Streak              23 days     │
│    Longest Streak              47 days     │
│    Total Clean Days            89          │
│    Relapses                    12          │
│    Total XP                  1,847         │
│                                            │
│    ─────────────────────────────           │
│                                            │
│    Export Data                             │
│    Settings                                │
│    About                                   │
│                                            │
│    Version 1.0.0                           │
│                                            │
└────────────────────────────────────────────┘

- Simple list layout
- No cards, no boxes
- Just text and dividers
```

### 5.7 Relapse Logger (Bottom Sheet - Clean)

```
┌────────────────────────────────────────────┐
│                                            │
│              ═══════════                   │
│                                            │
│  Log Relapse                                │
│                                            │
│  Triggers                                   │
│                                            │
│  ┌─────────┐ ┌─────────┐ ┌─────────┐       │
│  │ Stress  │ │ Lonely  │ │ Bored   │       │
│  └─────────┘ └─────────┘ └─────────┘       │
│  ┌─────────┐ ┌─────────┐                  │
│  │  Late   │ │Anxiety  │                  │
│  │  Night  │ │        │                  │
│  └─────────┘ └─────────┘                  │
│                                            │
│  Notes                                     │
│  ┌────────────────────────────────────┐    │
│  │                                    │    │
│  └────────────────────────────────────┘    │
│                                            │
│  ┌────────────────────────────────┐        │
│  │       Save & Stay Strong       │        │
│  └────────────────────────────────┘        │
│                                            │
└────────────────────────────────────────────┘

- Minimal tags (simple rounded rectangles)
- Text field is simple underline style
- Button is full-width, minimal
- No fancy gradients
```

### 5.8 Onboarding (3 Screens - Ultra Clean)

```
SCREEN 1:
┌────────────────────────────────────────────┐
│                                            │
│                                            │
│                                            │
│                   ○                        │
│              (simple circle)               │
│                                            │
│                                            │
│           Track Your Progress              │
│                                            │
│       See your streaks, patterns,          │
│              growth over time              │
│                                            │
│                                            │
│              ○ ○ ○                         │
│                                            │
└────────────────────────────────────────────┘

SCREEN 2:
                    ↓ same layout, different content

           Build Your Strength

        Stay accountable with daily
           check-ins and insights


SCREEN 3:


           Become Your Best

       Join thousands building
          healthier habits
```

---

## 6. Navigation

### Bottom Tab Bar (4 Tabs - Line Icons)

```
┌────────────────────────────────────────────────────────┐
│                                                        │
│  ─────────────────────────────────────────             │
│                                                        │
│  ┌────────┐  ┌────────┐  ┌────────┐  ┌────────┐        │
│  │        │  │        │  │        │  │        │        │
│  │  Home  │  │Calendar│  │ Badges │  │Profile │        │
│  │        │  │        │  │        │  │        │        │
│  └────────┘  └────────┘  └────────┘  └────────┘        │
│                                                        │
└────────────────────────────────────────────────────────┘

- Line icons (not filled)
- No emojis in nav
- Active tab: black icon + dot below
- Inactive: gray icon
```

---

## 7. Animations (Subtle & Purposeful)

| Animation | Duration | Easing | Description |
|-----------|----------|--------|-------------|
| Screen transitions | 300ms | ease-in-out | Simple fade + slide |
| Button press | 100ms | ease-out | Scale 0.97 |
| Check-In success | 400ms | spring | Card slides up + fades |
| Level up | 600ms | bounce | Number scales up |
| Relapse save | 500ms | ease-in | Fade to gray, then reset |
| Tab switch | 200ms | ease-in-out | Cross-fade |

### Principles
- **Keine übertriebenen Animationen**
- **Jede Animation hat einen Zweck**
- **Schnell und smooth (iOS feel)**
- **Haptic feedback bei wichtigen Aktionen**

---

## 8. Components Library (Minimal)

### 8.1 Primary Button

```
┌─────────────────────────────────────┐
│                                     │
│           Button Text               │
│                                     │
└─────────────────────────────────────┘

- Background: Black
- Text: White, 15sp, medium
- Padding: 16px vertical, full width - 40px
- Border-radius: 10px
- Pressed: opacity 0.8, scale 0.98
```

### 8.2 Secondary Button

```
──── Button Text ────

- Border: 1px black
- Text: Black, 15sp, medium
- Background: Transparent
- Pressed: background #F5F5F7
```

### 8.3 Tag/Chip

```
┌─────────────┐
│   Label    │
└─────────────┘

- Border: 1px #E5E5EA
- Text: 13sp, #86868B
- Padding: 8px 12px
- Border-radius: 20px (pill)
- Selected: Black border, black text
```

### 8.4 Progress Bar

```
[████████░░░░░░░░░░░░░░░░░░░░░░░░]

- Track: #E5E5EA (gray)
- Fill: #FF9500 (orange - ONLY accent color)
- Height: 6px
- Border-radius: 3px
```

### 8.5 Card

```
┌─────────────────────────────────────────┐
│                                         │
│                                         │
│                                         │
└─────────────────────────────────────────┘

- Background: #F5F5F7
- Border-radius: 14px
- No shadow
- No border
- Padding: 20px
```

---

## 9. Technical Architecture

### Flutter Project Structure (Clean)

```
apex_app/
├── lib/
│   ├── main.dart
│   │
│   ├── app/
│   │   ├── app.dart              # MaterialApp
│   │   └── router.dart            # Navigation
│   │
│   ├── core/
│   │   ├── theme/
│   │   │   ├── app_theme.dart
│   │   │   ├── app_colors.dart
│   │   │   ├── app_typography.dart
│   │   │   └── app_spacing.dart
│   │   └── utils/
│   │       └── haptic_utils.dart
│   │
│   ├── data/
│   │   ├── models/
│   │   ├── repositories/
│   │   └── services/
│   │
│   ├── presentation/
│   │   ├── screens/
│   │   │   ├── home_screen.dart
│   │   │   ├── calendar_screen.dart
│   │   │   ├── achievements_screen.dart
│   │   │   ├── profile_screen.dart
│   │   │   └── relapse_sheet.dart
│   │   │
│   │   └── widgets/
│   │       ├── streak_hero.dart
│   │       ├── progress_bar.dart
│   │       ├── check_in_card.dart
│   │       ├── tag_chip.dart
│   │       └── primary_button.dart
│   │
│   └── providers/
│
├── assets/
│   └── (minimal - icons only)
│
└── pubspec.yaml
```

### Dependencies (Minimal)

```yaml
dependencies:
  flutter:
    sdk: flutter

  # State Management
  flutter_riverpod: ^2.4.9

  # Local Database
  sqflite: ^2.3.0
  path_provider: ^2.1.1

  # Animations (lightweight)
  flutter_animate: ^4.3.0

  # Icons
  lucide_icons: ^0.0.1        # Clean line icons

  # Utils
  intl: ^0.18.1
  uuid: ^4.2.1
  share_plus: ^7.2.1
```

---

## 10. Feature Implementation Order

### Phase 1: MVP (Woche 1-2)

| Tag | Task | Deliverable |
|-----|------|-------------|
| 1 | Flutter Setup + Clean Theme | Project compiles |
| 2 | Colors + Typography | Design system ready |
| 3 | Database + Models | Local storage |
| 4 | Home Screen (static) | Layout done |
| 5 | Streak Counter | Big number display |
| 6 | Progress Bar | XP visualization |
| 7 | Check-In Flow | Mood + Energy |
| 8 | Relapse Logger | Bottom sheet |
| 9 | Calendar | Simple dot grid |
| 10 | Achievements | Badge display |
| 11 | Profile + Export | Settings |
| 12 | Polish + Build | TestFlight ready |

---

## 11. Differenzierung (vs. Rest)

| | Fortify | Apex |
|--|---------|------|
| Background | Dark, blue | **White, clean** |
| Colors | Gradient madness | **Black + ONE orange** |
| Icons | Filled, emoji | **Line icons, minimal** |
| Animation | None | **Subtle, purposeful** |
| Feel | Clinical | **Apple-level clean** |

---

## 12. Nächste Schritte

1. ✅ Detailplan (clean design)
2. ⬜ GitHub Repo: `ApexApp`
3. ⬜ Flutter Projekt init
4. ⬜ Theme implementieren
5. ⬜ Build testen
6. ⬜ Core Features

---

*Letzte Änderung: 2026-05-14 14:25 UTC*
*Design Status: CLEAN & MINIMAL ✓*
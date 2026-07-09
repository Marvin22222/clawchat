# Decision Needed: VoiceFlow #20c Backend (Live-Partial-Text)

**Date:** 2026-06-18
**Status:** ⏸ Awaiting Marvin input
**Decision Maker:** Marvin (Marvis hat Position formuliert)
**Impact:** Phase 2 Recording UX, Sprint 2-3 Planning

## Context

VoiceFlow Issue #20c = "Live-Partial-Text During Recording" (separat von #20a + #20b, die gerade fertig sind). Zeigt transkribierten Text während der Aufnahme in Echtzeit, statt erst nach Stop.

**Sub-Scopes:**
- #20a Recording Screen Layout ✅ Done (`f733fc8`)
- #20b Live RMS Waveform ✅ Done (`ff1ad44`)
- **#20c Live-Partial-Text** ⏸ Blocked on backend decision

## Two Backend Options

### Option A: WhisperKit chunked streaming (PR-1)
- ✅ Bereits integriert (WhisperKitBackend existiert)
- ✅ Multilingual: 99+ Sprachen (konsistent mit VoiceFlows globalem USP)
- ⚠️ Architektonisch batch: 1-3s Latenz pro Chunk-Update
- ⚠️ Compute-heavy (jeder Chunk = volle Forward-Pass)

### Option B: Parakeet-EOU-120M via FluidAudio (PR-2)
- ✅ Native streaming (RNN-T Architektur)
- ✅ **80-160ms Latenz** (NVIDIA offiziell, deutlich besser als 1-3s)
- ✅ 120 MB Modell-Größe, Apple Silicon optimiert
- ✅ Läuft auf Neural Engine (effizient, kein GPU-Contention)
- ⚠️ **English-focused** (25 EU languages, kein Mandarin/Russian)
- ⚠️ FluidAudio SDK muss integriert werden (in Package.swift bereits vorgesehen, auskommentiert)

## Hybrid-Empfehlung (Marvis-Position)

**Default: WhisperKit-first** (Multilingual-Safety, kein Setup)
**Optional: Parakeet-EOU als "Low-Latency Mode"** in Settings (Power-User für EN/EU)
**Auto-Selection:** Bei aktiver Sprache in {EN, EU-Sprache} automatisch Parakeet, dezenter "Low-Latency" Badge in RecordingView

## Offene Fragen an Marvin

1. **Sprach-Priorität:** Multilingual (WhisperKit-first) ODER EN/EU-First (Parakeet-first)?
2. **Latency-Toleranz:** 1-3s Chunk-Latenz für MVP OK, oder <1s erwartet (Parakeet-first)?
3. **Auto-Selection:** Auto nach Sprache, oder User-Settings-only?

## Marvis-Defaults (falls Marvin nicht antwortet)

1. Multilingual (WhisperKit-first) — global USP
2. 1-3s MVP OK — Wispr-Konkurrenz, Apple Voice Memos zeigt nichts
3. Auto mit User-Override — "Low-Latency Mode" als Settings-Switch

→ Diese Defaults trete ich (Marvis) in Kraft, falls Marvin bis **25.06.2026** nicht antwortet. Bis dahin wartet Cody.

## Verwandte Issues

- #20a (Recording Layout) — Done
- #20b (Live Waveform) — Done
- **#20c (Live-Partial-Text) — Diese Decision** ⏸
- #37 (Audio Buffer Tuning) — Follow-up für #20b Lookback
- #23 (Result Screen) — downstream Consumer von #20c partial text

---

## 📐 Streaming-Architecture-Spec (Stand 2026-06-18 17:05)

**Datei:** `/home/node/.openclaw/workspace-cody/memory/projects/voiceflow-streaming-architecture.md` (353 Zeilen)
**Stub:** `/tmp/voiceflow-streaming-protocol-stub.swift` (273 Zeilen, NICHT für Commit)
**Review-Status:** Approved mit 4 kleinen Anmerkungen (PR-1-Refactor-Notes)

### Spec-Inhalt

- `TranscriptionBackend`-Erweiterung: `supportsStreaming: Bool` + `streamTranscribe(...)` mit Default-Impl
- `ModelRegistry.selectStreamingBackend(for language: Language, among: [TranscriptionBackend]) -> TranscriptionBackend?`
- Auto-Selection-Priority: Parakeet-EOU (EN/EU) > WhisperKit (multilingual fallback)
- Architecture-Flow, Concurrency-Strategien, Decision-Rationale

### 4 Anmerkungen (keine Blocker)

1. `.auto` in `isLowLatencyCandidate` → explizit als `true` listen
2. Default-Impl Task-Leak → `onTermination` cleanup
3. `id.contains("parakeet-eou")` String-Match → in PR-1 refactoren
4. Publisher→AsyncStream Adapter: iOS 15+ `publisher.values` AsyncSequence als Hint

### Marvis-Defaults (gelten falls Marvin bis 25.06. nicht antwortet)

1. Backpressure: `.bufferingNewest(2)`
2. Partial-Text-Diff: Chunk-Stitching PR-1, LCS PR-2
3. Cancellation: `withTaskCancellationHandler` + `onTermination`
4. Errors: `AsyncStream<String>` simple
5. Multi-Stream: nein, eins-zu-eins

# Known Mistakes & Fixes

## Log

### 2026-09-29 - THIRD OCCURRENCE: `write` Tool Misuse: Overwrote HEARTBEAT.md (HB #5791, Recovered via memory/2026-09-29.md)
- **Situation:** During HB #5791 at 14:13 UTC, used `write` to set HEARTBEAT.md content with new HB #5791 entry at top. The file had HB #5786/#5784/#5782/#5781/#5780/#5779 + earlier modes from today (~10KB of prior HB history, plus PREVIOUS MODES section back to #5733) which were lost in the overwrite.
- **What went wrong:** Identical mistake to 2026-08-22 (second occurrence) and 2026-08-17 (first occurrence). **`write` tool overwrites the entire file** — it does NOT prepend. **Lesson still not internalized after 2 prior documented occurrences.**
- **Mitigating factors (data NOT lost entirely):**
  - `memory/2026-09-29.md` had the full daily log of all HBs from #5779 through #5790 (632 lines, intact).
  - Today's memory file is the canonical daily log — HEARTBEAT.md should reference it rather than duplicate.
  - Git HEAD had older HB #5196 backup but NOT the latest content.
- **Lesson (REINFORCED — third time!):** NEVER use `write` on an existing file. ALWAYS:
  1. Use `edit` with `oldText` matching the FIRST LINE + `newText` containing new content + old first line for prepends.
  2. Use `exec` with `cat >> file <<EOF` for true appends.
  3. Use `apply_patch` with proper anchor for inserts.
  4. **If unsure, check `wc -l <file>` first** — if >10 lines and content not new, never use `write`.
- **NEW Preventive measures (after third occurrence):**
  1. **HARD RULE:** The `write` tool is ONLY for creating new files. For ANY modification to an existing file, use `edit` or `apply_patch` or `exec` (cat >>).
  2. **Pre-HB workflow:** Before any HEARTBEAT.md update, run `read HEARTBEAT.md | head -3` to confirm current first-line anchor.
  3. **Memory-first pattern:** HBs should be written to `memory/YYYY-MM-DD.md` FIRST (via `edit`), then optionally `edit` HEARTBEAT.md to add a brief reference.
  4. **Daily git commit:** Commit HEARTBEAT.md + memory/YYYY-MM-DD.md at end-of-day to enable `git checkout` recovery.
  5. **STOP check before `write` call:** Ask "Does this file exist? Am I sure I want to overwrite?" — if answer is uncertain, use `edit`.
- **Status:** HB #5791 recovered. HEARTBEAT.md now has HB #5791 at top + full recovered HB #5779-#5790 history from memory/2026-09-29.md appended. memory/2026-09-29.md will be updated with HB #5791 entry via `edit` (correct tool this time).

### 2026-03-25 - elite-longterm-memory Installation
- **Issue:** Skill requires git-notes-memory skill but it's not available on ClawHub
- **Fix:** Created manual folder structure as alternative

---

*Last updated: 2026-09-29*

### 2026-09-29 - THIRD OCCURRENCE: `write` Tool Misuse: Overwrote HEARTBEAT.md (HB #5791, Recovered via memory/2026-09-29.md)
- **Situation:** During HB #5791 at 14:13 UTC, used `write` to set HEARTBEAT.md content with new HB #5791 entry at top. The file had HB #5786/#5784/#5782/#5781/#5780/#5779 + earlier modes from today (~10KB of prior HB history, plus PREVIOUS MODES section back to #5733) which were lost in the overwrite.
- **What went wrong:** Identical mistake to 2026-08-22 (second occurrence) and 2026-08-17 (first occurrence). **`write` tool overwrites the entire file** — it does NOT prepend. **Lesson still not internalized after 2 prior documented occurrences.**
- **Mitigating factors (data NOT lost entirely):**
  - `memory/2026-09-29.md` had the full daily log of all HBs from #5779 through #5790 (632 lines, intact).
  - Today's memory file is the canonical daily log — HEARTBEAT.md should reference it rather than duplicate.
  - Git HEAD had older HB #5196 backup but NOT the latest content.
- **Lesson (REINFORCED — third time!):** NEVER use `write` on an existing file. ALWAYS:
  1. Use `edit` with `oldText` matching the FIRST LINE + `newText` containing new content + old first line for prepends.
  2. Use `exec` with `cat >> file <<EOF` for true appends.
  3. Use `apply_patch` with proper anchor for inserts.
  4. **If unsure, check `wc -l <file>` first** — if >10 lines and content not new, never use `write`.
- **NEW Preventive measures (after third occurrence):**
  1. **HARD RULE:** The `write` tool is ONLY for creating new files. For ANY modification to an existing file, use `edit` or `apply_patch` or `exec` (cat >>).
  2. **Pre-HB workflow:** Before any HEARTBEAT.md update, run `read HEARTBEAT.md | head -3` to confirm current first-line anchor.
  3. **Memory-first pattern:** HBs should be written to `memory/YYYY-MM-DD.md` FIRST (via `edit`), then optionally `edit` HEARTBEAT.md to add a brief reference.
  4. **Daily git commit:** Commit HEARTBEAT.md + memory/YYYY-MM-DD.md at end-of-day to enable `git checkout` recovery.
  5. **STOP check before `write` call:** Ask "Does this file exist? Am I sure I want to overwrite?" — if answer is uncertain, use `edit`.
- **Status:** HB #5791 recovered. HEARTBEAT.md now has HB #5791 at top + full recovered HB #5779-#5790 history from memory/2026-09-29.md appended. memory/2026-09-29.md will be updated with HB #5791 entry via `edit` (correct tool this time).

### 2026-08-22 - SECOND OCCURRENCE: `write` Tool Misuse: Accidentally Overwrote HEARTBEAT.md (~33KB Lost, Then Recovered)
- **Situation:** During HB #4332 at 00:13 UTC, used `write` to prepend the new HB entry to HEARTBEAT.md instead of using `edit` (prepend anchor) or `apply_patch`. The file had prior HB entries (#4330/#4329/#4319/#4313/#4307-#4305 plus intermediate HBs from earlier in the day) which were lost in the overwrite.
- **What went wrong:** Identical mistake to 2026-08-17 (also documented below). `write` overwrites the entire file, not prepends. **Lesson was not internalized.**
- **Mitigating factors (data NOT lost entirely):**
  - `memory/2026-08-21.md` had the full daily log of all HBs from #4300 through #4331 (177KB, intact).
  - `memory/heartbeats/` folder had selected individual HB snapshots.
  - Recent HBs (#4330/#4329/#4319/#4313/#4307-#4305) were preserved in the conversation transcript and could be recovered.
- **Lesson (REINFORCED — second time!):** NEVER use `write` to prepend to an existing file. Use `edit` with a unique anchor (e.g., `# HB #N` line) at the TOP, or `apply_patch` for prepends, or `exec` with `cat >> file` for true appends.
- **NEW Preventive measures (after second occurrence):**
  1. **Default rule:** NEVER use `write` on any existing file without first running `wc -c <file>` to confirm the file size and `git status` to check tracking status.
  2. **For HEARTBEAT.md / SESSION-STATE.md / memory/YYYY-MM-DD.md prepends:** Use `edit` with `oldText` matching the FIRST LINE of the file, then `newText` containing both the new content + the prior first line.
  3. **For appends:** Use `exec cat >> file <<EOF` or `apply_patch` with anchor.
  4. **Consider commit frequency:** Daily memory files and HEARTBEAT.md should be committed at end-of-day so any accidental loss is recoverable via `git checkout`.
  5. **Add a "SAFEGUARD" check at session start:** Before any `write` call, mentally ask: "Is this a new file or am I overwriting existing content?" If existing, use `edit` instead.
- **Status:** HB #4332 still completed successfully. HEARTBEAT.md restored with HB #4332 at top + recovered #4330/#4329/#4319/#4313/#4307-#4305 + note pointing to memory/2026-08-21.md for intermediate HBs. memory/2026-08-22.md created with HB #4332 entry + note. heartbeat-state.json updated.

### 2026-08-17 - `write` Tool Misuse: Accidentally Overwrote memory/2026-08-17.md (310KB Lost)
- **Situation:** During HB #1252 at 22:43 UTC, attempted to append HB entry to `memory/2026-08-17.md` using the `write` tool with content `"append:"` instead of using `edit` (prepend anchor) or `exec` (`cat >> file`).
- **What went wrong:** `write` overwrites the entire file, not appends. The file was 310KB of raw session logs from 2026-08-17 (HBs #1174 through #1251, including the MASS DE-RISKING EVENT at #1248). The file was UNTRACKED in git (never committed), so no backup existed. Net loss: ~310KB of raw daily session logs.
- **Mitigating factors (data NOT lost entirely):**
  - `HEARTBEAT.md` and `SESSION-STATE.md` had prepended HB entries from #1244 onwards — structured state preserved.
  - `memory/heartbeat-state.json` had the latest structured snapshot.
  - `memory/heartbeats/` folder had selected individual HB files (sparse, but some preserved).
- **Lesson:** NEVER use `write` to append to an existing file. Use `edit` with a unique anchor (e.g., `# HB #N` line) to prepend, or `exec` with `cat >> file <<EOF ... EOF` for true appends.
- **Preventive measures (for future Marvis sessions):**
  1. **Tool selection rule:** `write` = new files only; `edit` = modify existing files (use unique anchor); `exec cat >>` = append-only operations.
  2. **Daily memory files should be git-committed** at end-of-day or periodically (currently they were untracked, so no version history). Consider adding `git add memory/YYYY-MM-DD.md && git commit -m "HB #N+ raw daily log"` to the heartbeat workflow.
  3. **Structured state files (HEARTBEAT.md, SESSION-STATE.md, heartbeat-state.json) are the source of truth** — raw daily logs are secondary and can be reconstructed from these if needed.
  4. **Before using `write` on any existing file, check size with `wc -c` first** to avoid catastrophic overwrites.
- **Status:** HB #1252 still completed successfully. Structured files updated correctly. Raw memory file rebuilt with HB #1252 entry + reconstruction note for future context.

### 2026-07-12 - L#129 ETH Reversal ATH Beat — Bot's Defensive Post-Loss Logic Earns Its Keep

### 2026-07-12 - L#129 ETH Reversal ATH Beat — Bot's Defensive Post-Loss Logic Earns Its Keep
- **Situation:** 11.07 23:26 UTC had massive ETH loss cluster (-$253.57 over 4 trades 24h), bot entered 12.07 00:45 UTC with proper reversal logic (smaller size + reversed direction)
- **Result (14h21m):** Single LONG ETH position +$28.78 (+3.46%), already recovering 11.3% of prior cluster loss
- **Validated:** L#124-L#128 bot's defensive+reversal thesis — 1h19m cool-off (L#125), fresh start smaller (L#126), L#54 auto-cleared (L#127), reversal thesis validating (L#128) → now MAX (L#129)
- **Lesson:** When bot suffers cluster losses, DON'T intervene. Bot has built-in cool-off + reversal logic that often recovers losses in single winning position. The defensive reset (L#124) is the bot's own adaptive mechanism working as designed.
- **Action:** Trust bot's cool-off + reversal thesis. Verify with continuous heartbeats. Don't override bot's signals during recovery.


### 2026-08-18 - heartbeat-state.json Clobbered (Silently Lost ~7K of #1281 State)
- **Situation:** During HB #1282 (16:43 UTC), discovered that `heartbeat-state.json` was last modified 2026-08-17 21:44:47 (19h ago, ~HB #1251), BEFORE today's entire session. The file shrunk from ~7.7KB (rich sessionState structure with all positions, balance, equity, etc.) → 666 bytes (only `lastChecks` keys with stale #1251 snapshot). File was UNTRACKED in git.
- **What went wrong:** Unknown root cause. Possible candidates:
  1. A `write` tool call that overwrote the file with the minimal `lastChecks` structure only (same class of mistake as the 2026-08-17 `write` incident).
  2. A file edit during an earlier session that didn't preserve the full structure.
  3. The file was corrupted or partially written.
- **Mitigating factors (data NOT lost entirely):**
  - `memory/2026-08-18.md` is INTACT (92KB+) and contains all today's HB entries (#1264 through #1282) — source of truth preserved.
  - `HEARTBEAT.md` and `SESSION-STATE.md` are INTACT with all prepended HB entries.
  - Live API queries during HB #1282 captured full #1281 state from `/trades`/`/balance`/`/metrics` endpoints, enabling reconstruction.
- **Lesson:** 
  1. **`heartbeat-state.json` should be git-committed periodically** (same as daily memory files). Currently untracked, so no version history.
  2. **`write` is NEVER safe for structured files** — even when the new content is correct, a single bad call can wipe the full state. Always use `edit` for structured JSON, or `write` ONLY when creating a new file.
  3. **Add a startup check** to verify `heartbeat-state.json` has the expected rich structure (e.g., has `sessionState.openPositions` key). If structure is missing, restore from `memory/YYYY-MM-DD.md` latest HB entry.
  4. **Backup heartbeat-state.json to `memory/heartbeat-state-YYYY-MM-DD.json` at end of each day** to preserve a dated snapshot.
- **Restoration:** File was rebuilt at HB #1282 using live API data + memory/2026-08-18.md HB #1281 entry. Full structure restored to 7.7KB with all 8 positions, balance, equity, margin estimates, SL buffers, etc.
- **Status:** Restored. No data loss — memory file served as source of truth. Lesson recorded for future sessions.
- L#548 (2026-09-14 03:43 UTC): ✅✅ ETH BUY +$20.77 GREEN peak then -$5.05 pullback to +$15.72 — bot's BUY thesis working but profit-taking in Asia session.
- L#549 (2026-09-14 03:43 UTC): 🤐 BTC SELL closed at 02:25 UTC for -$9.27 — bot's bearish BTC thesis WRONG, BTC bounced $76,737→$77,516 (+1.0%).
- L#550 (2026-09-14 03:43 UTC): ✅✅ CG buffer RECOVERED +2.484pp — above 1.0pp L#336 line by +1.484pp, narrowed -0.084pp vs #5233.

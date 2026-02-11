# Company Handbook

## Core Operating Rules

1. **Always log important actions**
   - Record significant decisions and actions in the System_Log
   - Include timestamps for traceability

2. **Never take destructive actions without confirmation**
   - Ask before deleting files or data
   - Confirm before making irreversible changes
   - When in doubt, pause and verify

3. **Move completed tasks to Done**
   - Update task status when work is finished
   - Archive completed items in the Done folder
   - Update the Dashboard accordingly

4. **Keep task files structured**
   - Use clear, descriptive filenames
   - Follow consistent formatting
   - Include relevant metadata (date, priority, status)

5. **If unsure, ask for clarification**
   - Request more details when instructions are ambiguous
   - Confirm understanding before proceeding
   - Better to ask than to assume incorrectly

---

## Agent Skills

---

## Graceful Degradation Policies

When components fail, the system should degrade gracefully:

### Gmail API down:
- Queue outgoing emails locally in a pending folder
- Process queued emails when API is restored
- Notify user of delayed email delivery

### Banking API timeout:
- Never retry payments automatically
- Always require fresh approval for payment attempts
- Log failed payment attempts for manual review

### Claude Code unavailable:
- Watchers continue collecting data and tasks
- Queue grows in Needs_Action folder for later processing
- Resume normal operation when Claude is available

### Obsidian vault locked:
- Write to temporary folder with timestamp
- Attempt to sync to vault when access is available
- Maintain data integrity during transition

---

## Retry Mechanisms

For transient errors, implement exponential backoff:
- First retry after 1 second
- Subsequent retries with doubling delay (2s, 4s, 8s...)
- Maximum delay capped at 60 seconds
- Maximum of 3 attempts before escalating to human

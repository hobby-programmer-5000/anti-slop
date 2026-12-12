# Evidence Ledger

Record claims and their evidence separately. The longer the task, the less you can trust memory, and the ledger stays. Attach the ledger to the deliverable, or copy only the key rows into the report.

## 1. Claim ledger

| ID | Claim | Source | How checked | Status | Notes |
|----|-------|--------|-------------|--------|-------|
| C1 |  |  |  | verified / unverified / false / stale-risk |  |
| C2 |  |  |  |  |  |

- Write **one status only**. There is no "almost verified".
- The source column holds a link, paper, file or command. Never write a source like "the internet".
- Two texts that cite the same original are not two sources.

## 2. Number ledger

| ID | Number | Source value | My calculation | Unit | Match |
|----|--------|--------------|----------------|------|-------|
| N1 |  |  |  |  | yes / no / unverified |

- If my calculation and the source value differ, write both and the reason for the difference.
- State any rounding.

## 3. Completion matrix

| # | Requirement | Status | Evidence | Remaining work |
|---|-------------|--------|----------|----------------|
| 1 |  | completed / partial / failed / not-started | command output, file, test, citation |  |

- Without evidence, it is not done.

## 4. Citation ledger

| ID | Citation | Does it exist? | Does it support the claim? | Accessed |
|----|----------|----------------|----------------------------|----------|
| R1 |  | yes / no / unverified | yes / no / partial |  |

- "It exists" and "it supports the claim" are separate. Check both.

## 5. Verification run log

| ID | What was checked | Command / method | Result | Output summary |
|----|------------------|------------------|--------|----------------|
| V1 |  |  | pass / fail / error |  |

- Do not record a check you did not run. If it is planned, write that it is planned.

## 6. Personal data and metadata check log

| File | PII in body | Metadata | Attachments / EXIF | Action | Checked |
|------|-------------|----------|--------------------|--------|---------|
|  |  |  |  | delete / mask / keep |  |

- For anything removed, write where the backup is.
- For metadata that must be kept, write why.

## 7. Open items and risks

| ID | Item | Why it could not be resolved | Risk | Next action |
|----|------|------------------------------|------|-------------|
| O1 |  |  | high / medium / low |  |

## 8. Rules of use

1. Before writing a claim, check that it has a row in the ledger. If not, add one or drop the claim.
2. Build the report's summary only from the ledger. A summary line that is not in the ledger is a new claim.
3. Filling in the ledger is not the goal. Filling empty rows with plausible text is itself slop.
4. At the end, re-read the ledger and update every row whose status changed.

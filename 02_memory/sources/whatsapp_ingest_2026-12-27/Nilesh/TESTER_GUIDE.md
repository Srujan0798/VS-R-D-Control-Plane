# ZEE Theme A (Contract OCR) — Hosted Tester Guide (`TA-V1.3`)

- **Public URL:** `https://afe7-2401-4900-8ff9-3e83-91f7-a223-fe0f-6d7a.ngrok-free.app`
- **Host:** VaultStack PC (`vaultstackai`, `100.105.243.101`, `127.0.0.1:8766` via shared ngrok agent tunnel `zee_theme_a`)
- **Access mode:** Gated (`ACCESS_KEY_FILE=/home/srujan/zee-theme-a/app/secrets/access.key`, mode `0600`)
- **Honest quality statement:** `correctness vs human gold: NOT MEASURED`

## How the Operator Reads the Access Key (Never Paste into Logs or URLs)

```bash
ssh -i ~/.ssh/vinay_ocr_rsa srujan@100.105.243.101 'cat /home/srujan/zee-theme-a/app/secrets/access.key'
```

## Reviewer Steps

1. Open `https://afe7-2401-4900-8ff9-3e83-91f7-a223-fe0f-6d7a.ngrok-free.app` in Chrome (or another browser).
2. Enter the access key on the access page once. Six wrong attempts within 60 seconds trigger a temporary HTTP `429` cooldown.
3. Confirm the 5 seeded synthetic contracts appear under **Previous runs**.
4. Open a seeded run (for example `TA-5B56FB4BC831259B` or navigate directly to `https://afe7-2401-4900-8ff9-3e83-91f7-a223-fe0f-6d7a.ngrok-free.app/runs/TA-5B56FB4BC831259B`) or upload a synthetic/test PDF.
5. Inspect the 14-row attribute table, click any field to jump to the cited PDF page and highlight overlay in the right-hand viewer, record a review decision, export JSON/CSV, and click **Log out**.

## Limits & What Is Not Claimed

- Hosted store contains **synthetic fixtures only** (`01`–`05`). Never upload confidential third-party contracts through the public tunnel (ngrok terminates TLS at its edge).
- At most 1 extraction runs at a time with up to 2 queued (`503 SERVER_BUSY` beyond that) and a 180-second server-side time budget (`504 EXTRACTION_TIMEOUT`).
- Sessions are stored in server memory and clear on service restart.
- `correctness vs human gold: NOT MEASURED` — no human-reviewed gold set exists for this release; every extracted value must be verified against the cited PDF region.

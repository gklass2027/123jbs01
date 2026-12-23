# ios-cloud-exploit-test

One-click test of the ZD-2026-001 WebKit/JIT chain in **real iOS Safari**
(booted iOS Simulator on a macOS GitHub runner, driven via safaridriver).
The page is served from the lab machine through a public Cloudflare tunnel;
the beacon POSTs back to the lab server and is recorded there.

Artifacts: `ios-test-results` (page log, real iOS UA, screenshot).

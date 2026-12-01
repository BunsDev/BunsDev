<h1 align="center">Val Alexander ✦</h1>
<p align="center">
 <a href="https://discord.gg/opencoven">Discord</a> ✦
 <a href="https://x.com/OpenCvn">@OpenCvn</a> ✦
 <a href="https://x.com/BunsDev">@BunsDev</a> ✦
 <a href="https://BunsDev.com">BunsDev.com</a> ✦
 <a href="https://opencoven.ai">OpenCoven</a>
</p>
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/coven-terminal.png">
  <source type="image/webp" srcset="./assets/coven-terminal.webp">
  <img src="./assets/coven-terminal.png" width="100%" alt="BunsDev — Val Alexander builds OpenCoven for portable AI familiars. A violet dragon with sparkling scales breathes rainbow fire. AI that can stay.">
</picture>

> I build tools for AI that can stay. Here’s how they think, work, and keep their receipts.

## Field notes · Selected work

### 01 / [Psyche](https://github.com/OpenCoven/psyche)
**I want to be able to ask what happened after the process is gone.**

[![Psyche operator demo diagram: a recorded request runs once. A trusted receipt verifies one request; a lost acknowledgment sends a separate request to reconciliation without replay.](assets/field-guide/01-psyche.svg)](https://github.com/OpenCoven/psyche/blob/070f8c74357c1d78bfbcc59745034c1b48b028ec/profiles/operator-demo/README.md)

In this pre-1.0 operator demo, a synthetic handler runs once and its acknowledgment never arrives. A fresh Psyche process reopens the record. The outcome needs reconciliation, and `redispatch=false`. In the separate, acknowledged example, Psyche verifies a trusted receipt. The demo shows why I keep **“did it run?”** separate from **“can we prove it?”**

[Read the operator demo ↗](https://github.com/OpenCoven/psyche/blob/070f8c74357c1d78bfbcc59745034c1b48b028ec/profiles/operator-demo/README.md) · [Protocol architecture](https://github.com/OpenCoven/psyche/blob/main/docs/ARCHITECTURE.md)

### 02 / [Psyche Build](https://github.com/OpenCoven/psyche-build)
**Parallel work should be visible before it becomes a merge.**

![Psyche Build workflow diagram. Two separate worktree lanes meet at diff review.](assets/field-guide/02-build.svg)

Give agents separate terminal lanes and Git worktrees. Compare the diffs before bringing anything together. The diagram shows the workflow; early macOS builds are available.

[macOS releases ↗](https://github.com/OpenCoven/psyche-build/releases) · [Try it from source](https://github.com/OpenCoven/psyche-build#quick-start)

### 03 / [Coven Cave](https://github.com/OpenCoven/coven-cave)
**A control room should tell you how fresh its information is.**

<a href="https://github.com/OpenCoven/coven-cave/blob/36e930793e2bb94f09c9fc7911b0454f637d6901/screenshots/home.png"><img src="assets/field-guide/03-cave-home.webp" width="760" alt="Detail from Cave’s Home screen: local connection status, refresh controls, and separate Needs you and Reported work sections."></a>

A detail from the v0.5.23 release tag. Home separates what needs you from the work it’s observed, and shows when it last heard from Coven. I walked through the dashboard change in the packaged app with VoiceOver.

[My dashboard walkthrough ↗](https://github.com/OpenCoven/coven-cave/issues/6403#issuecomment-7273862969) · [Desktop downloads](https://github.com/OpenCoven/coven-cave/releases)

### 04 / [Coven Chat](https://github.com/OpenCoven/chat)
**Give the conversation the room. Keep the familiar one glance away.**

![Coven Chat layout diagram: the familiar list and inspector flank the ongoing conversation.](assets/field-guide/04-chat.svg)

Each familiar gets one ongoing conversation. The transcript and composer stay central; the familiar list and inspector can tuck away. Chat uses the local Coven CLI and doesn’t need a Cave pairing.

[Desktop prereleases ↗](https://github.com/OpenCoven/chat/releases) · [First-run setup](https://github.com/OpenCoven/chat#first-run-setup)

### 05 / At the prompt

**[Coven](https://github.com/OpenCoven/coven) · Local runtime**  
Run `coven doctor` to see whether your local setup and harness are ready. Coven launches the coding-agent CLI you choose and records its sessions locally. [First recorded session ↗](https://docs.opencoven.ai/docs/guide/getting-started)

**[Coven Code](https://github.com/OpenCoven/coven-code) · Rust terminal UI**  
Use `coven engine install` to install Coven’s managed terminal engine. Try a second approach by branching a conversation, then inspect the changes in the diff viewer. Maintained by OpenCoven as a fork of [Claurst](https://github.com/Kuberwastaken/claurst). [Getting started ↗](https://github.com/OpenCoven/coven-code#getting-started)

**Earlier work:** [CastCodes](https://github.com/OpenCoven/cast-codes), an earlier local coding workspace.

---

## About the work

<details>
<summary>Why I build OpenCoven</summary>

<p><strong>The future is not given — it is made.</strong></p>
<p>Every tool we craft, every system we design, every line of code we commit is a small act of intention: a choice about what kind of world we want to inhabit. We choose one where technology extends human agency rather than replacing it, where power is distributed rather than concentrated, and where the things we build outlast the moment that produced them.
</p>

[**OpenCoven**](https://opencoven.ai) is that commitment in practice. An open ecosystem for persistent AI familiars — agents with names, memory, and purpose. Infrastructure you own, inspect, and extend. A workspace that accumulates power *alongside* you, not against you.

> *Bruxae extremae, cum familiaribus alis, initium radicis. Summon Dolls, not Marionnettes.*

</details>

### Let’s connect

[Personal site](https://BunsDev.com) · [OpenCoven](https://opencoven.ai) · [@BunsDev](https://x.com/BunsDev) · [Discord](https://discord.gg/opencoven)

<p align="center">
  <img src="assets/quote-banner.svg" alt="We build in the open. We hold ourselves accountable to outcomes, not just outputs. We build what we wish already existed — and in a way we won't be ashamed of later. — Val Alexander" width="100%" />
</p>

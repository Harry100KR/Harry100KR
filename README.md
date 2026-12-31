<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./banner.png">
  <img src="./banner.gif" alt="Harry100KR, DevOps engineer and technical lead. A chubby-cheeked pixel-art baby with a headset, a pacifier and a yellow walkie-talkie, next to a moving voice waveform and three checks turning green" width="100%">
</picture>

# Hi, I'm Harry 👋

**DevOps engineer and technical lead for test automation**, with deep roots in Android and mission-critical voice.

I lead a mobile test automation project: I own the architecture, shape the delivery pipeline and decide what gets merged.

My background is push-to-talk apps, where someone presses a button and has to be heard right away. That shaped how I think about delivery: a build is only done when it has been proven on a real device, and a failure is only fixed when the evidence says why it happened.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/on-air-dark.svg">
  <img src="./assets/on-air-light.svg" alt="My last 30 days of GitHub contributions, drawn as a push-to-talk voice waveform" width="100%">
</picture>

<sub>[![on-air](https://github.com/Harry100KR/Harry100KR/actions/workflows/on-air.yml/badge.svg)](https://github.com/Harry100KR/Harry100KR/actions/workflows/on-air.yml) This card redraws itself every morning. [The script](./scripts/on_air.py), [its tests](./tests/test_on_air.py) and [the workflow](./.github/workflows/on-air.yml) are all in this repository, and [a post](https://harry100kr.github.io/posts/on-air-card/) explains how it works.</sub>

## What I write

[**Harry100KR Notes**](https://harry100kr.github.io) is my blog about test automation, delivery pipelines and AI agents.

- [I gave AI 28 failed tests with known causes](https://harry100kr.github.io/posts/ai-test-failure-triage/): how often three models named the wrong cause, and what helped
- [Agents pushed every release fix to main until I wrote the rule down](https://harry100kr.github.io/posts/agent-rules-or-guard/): what 135 runs did with no rule, a written rule and a command guard
- [The mutation score stayed at 80% while the tests lost a bug](https://harry100kr.github.io/posts/mutation-score-gate/): why a score alone is a weak gate
- [Java's HttpClient can hide "Connection refused"](https://harry100kr.github.io/posts/java-httpclient-connection-refused/): what Java 17, 21 and 25 report instead, and how to check for it

[All posts](https://harry100kr.github.io/posts/)

## What I do

<table>
  <tr>
    <td width="72"><picture><img src="./icons/lead.png" alt="" width="48"></picture></td>
    <td><b>Technical leadership</b><br>Architecture, work breakdown, review standards and the final merge decision</td>
  </tr>
  <tr>
    <td width="72"><picture><img src="./icons/cicd.png" alt="" width="48"></picture></td>
    <td><b>CI/CD and quality gates</b><br>GitHub Actions workflows that build, test and gate every pull request, backed by <a href="https://harry100kr.github.io/posts/mutation-score-gate/">mutation testing</a>. <a href="https://github.com/Harry100KR/harry100kr.github.io/blob/main/.github/workflows/site.yml">A public example</a></td>
  </tr>
  <tr>
    <td width="72"><picture><img src="./icons/security.png" alt="" width="48"></picture></td>
    <td><b>Pipeline security</b><br>Secret and identifier scanning, pinned dependencies and <a href="https://harry100kr.github.io/posts/coding-agent-command-limits/">tightly limited agent permissions</a></td>
  </tr>
  <tr>
    <td width="72"><picture><img src="./icons/devices.png" alt="" width="48"></picture></td>
    <td><b>Real-device test automation</b><br>Call scenarios designed to run unattended on real Android phones and judged by fixed rules</td>
  </tr>
  <tr>
    <td width="72"><picture><img src="./icons/rca.png" alt="" width="48"></picture></td>
    <td><b>Protocol-level root cause analysis</b><br>Tracing failures through logcat, SIP and packet captures, checked against 3GPP specifications</td>
  </tr>
  <tr>
    <td width="72"><picture><img src="./icons/cert.png" alt="" width="48"></picture></td>
    <td><b>Certification readiness</b><br>Preparing mission-critical voice clients for GCF testing</td>
  </tr>
  <tr>
    <td width="72"><picture><img src="./icons/ai.png" alt="" width="48"></picture></td>
    <td><b>AI-assisted engineering</b><br>Coding agents that work inside clear rules, with people making the final call. <a href="https://harry100kr.github.io/posts/ai-test-failure-triage/">How I tested what they get wrong</a></td>
  </tr>
</table>

## How I like to ship

<picture><img src="./pipeline.png" alt="Delivery loop: pull request, build and unit tests, quality gates, review and merge, real-device run, evidence and report, and what we learned feeds the next pull request" width="100%"></picture>

## Toolbox

| Area | Tools |
|---|---|
| CI/CD | GitHub Actions, Git, Maven, PowerShell, gitleaks |
| Test automation | Appium, Cucumber, JUnit, Allure, ADB |
| Languages | Java, Python |
| Telecom | SIP, 3GPP MCPTT, Wireshark |
| Learning now | Docker, Kubernetes, cloud, infrastructure as code |

## Principles

1. **Evidence before conclusions.** Logs first, theories second.
2. **Flaky is a bug.** An inconclusive test gets investigated, not rerun until it passes.
3. **Automate the boring parts.** Keep people for the judgment calls.
4. **Small changes, clear gates.** They are easier to review and easier to undo.

## Let's talk about

Running tests on real devices in CI, taming flaky tests, debugging VoIP and SIP, or putting AI agents to work safely in a pipeline.

📫 **bhs9606@gmail.com**

<sub>Most of my work lives in private repositories, so you will see that activity here but not the code. The on-air card and [the blog](https://github.com/Harry100KR/harry100kr.github.io) are the parts you can read.</sub>

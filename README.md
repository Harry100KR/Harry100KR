<img src="./banner.png" alt="Harry100KR banner: a pixel-art baby with a headset, a pacifier and a yellow walkie-talkie" width="100%">

# Hi, I'm Harry 👋

**DevOps engineer focused on CI/CD and test automation**, with a background in Android and mission-critical voice.

I work on push-to-talk apps, where someone presses a button and has to be heard right away. That shaped how I think about delivery: a build is only done when it has been proven on a real device, and a failure is only fixed when the evidence says why it happened.

## What I do

- **CI/CD pipelines**: GitHub Actions workflows that build, test and gate every pull request before it reaches `main`
- **Real-device test automation**: call scenarios that run unattended across several Android phones, built with Appium and Cucumber
- **Quality gates**: automated checks and mutation testing, so a green build means something
- **Failure analysis**: tracing a failed run through logcat, SIP traces and packet captures to its root cause
- **AI-assisted engineering**: coding agents that work inside clear rules, with a human review before every merge

## How I like to ship

```mermaid
flowchart LR
    A[Pull request] --> B[Build and unit tests]
    B --> C[Quality gates]
    C --> D[Review and merge]
    D --> E[Real-device run]
    E --> F[Evidence and report]
    F -. what we learned .-> A
    F ~~~ G[" "]
    style G fill:none,stroke:none
```

## Toolbox

| Area | Tools |
|---|---|
| CI/CD | GitHub Actions, Git, Maven, PowerShell |
| Test automation | Appium, Cucumber, ADB |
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

<sub>Most of my work lives in private repositories, so you will see the activity here but not the code.</sub>

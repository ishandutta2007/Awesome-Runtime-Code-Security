# Awesome-Runtime-Code-Security

![Awesome Runtime Code Security Banner](assets/banner.svg)

<a href="https://github.com/ishandutta2007/Awesome-Awesome-Awesome"><img src="https://img.shields.io/badge/Awesome-%E2%9C%94-blueviolet?style=flat-square&logo=github" alt="Awesome"/></a><a href="https://discord.gg/jc4xtF58Ve"><img src="https://img.shields.io/badge/Discord-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Discord" /></a><a href="https://github.com/ishandutta2007"><img src="https://img.shields.io/github/followers/ishandutta2007?label=Follow" alt="GitHub followers" /></a>

## Top Runtime Code Security Ecosystem 🛡️


**Curated List of SaaS/Enterprise Platforms & Open-Source GitHub Projects**  

*Focused on Interactive Application Security Testing (IAST), Runtime Application Self-Protection (RASP), Code-to-Cloud Reachability, SAST/DAST Engines, Dynamic Code Instrumentation & AppSec Triage*  

**Last updated: December 2026**


This repository tracks notable **SaaS/enterprise platforms** and **open-source projects** for **Runtime Code Security**. These systems bridge application source code with live production execution—combining Runtime Application Self-Protection (RASP), Interactive Application Security Testing (IAST), code-level vulnerability reachability, eBPF/APM runtime instrumentation, and automated SAST/DAST verification to detect and block SQLi, RCE, SSRF, and deserialization exploits in real time.


**Examples** include Datadog Code Security, Snyk, Semgrep, SonarQube Cloud, Veracode, Checkmarx, Mend.io, Aikido Security, Contrast Security, and GitHub Advanced Security (the category leaders).


**Open-source emphasis**: Commercial IAST/RASP agents are specialized, so this section is heavily expanded with every major active project for open-source RASP & runtime firewalls, code-to-runtime reachability and SAST engines, dynamic DAST & fuzzing scanners, eBPF kernel-to-code sensors, and AppSec orchestration platforms — ideal for AppSec engineers, DevSecOps teams, security researchers, and backend developers.


Contributions welcome! Open a PR to add/update entries. Keep descriptions factual and link to official sites.


## Table of Contents 📋

- [Sector Overview & Market Dynamics](#sector-overview--market-dynamics)
- [SaaS/Hosted Platforms](#saashosted-platforms)
- [Open-Source GitHub Projects](#open-source-github-projects)
- [How to Contribute](#how-to-contribute)
- [Disclaimer](#disclaimer)
- [Star History](#star-history)
- [Support](#support)


## Sector Overview & Market Dynamics 📊

> **Market Size**: The global Application Security (AppSec) market is estimated at **$8.5–10.2B in 2024**, projected to reach **$18–22B by 2029** (CAGR ~16–18%). Runtime security (RASP/IAST/eBPF) represents the fastest-growing segment at ~25% CAGR, driven by cloud-native adoption, API security demands, and regulatory pressure (SEC, DORA, NIS2).  
> **Market Structure**: **Moderately concentrated** — Top 5 vendors (Datadog, Snyk, GitHub/Microsoft, Palo Alto/Prisma, Cisco/AppDynamics) capture ~45–50% of enterprise spend. However, the **open-source & mid-market tier remains highly fragmented** with 20+ active OSS projects and 15+ SaaS challengers, preventing winner-take-all dynamics. Buyers typically adopt a **multi-layered stack** (SAST + SCA + RASP/IAST + runtime sensor) rather than single-vendor lock-in.


## SaaS/Hosted Platforms ☁️

| # | Platform | Pricing (Starting Tier) | Free Tier / Trial Limits | Company Size (Valuation/Revenue) | Key Capabilities |
|---|----------|------------------------|--------------------------|----------------------------------|------------------|
| 1 | **[GitHub Advanced Security (CodeQL)](https://github.com/features/security)** | **$49/user/mo** (GH Advanced Security add-on) | **Free for public repos**; Private: 30-day trial, then $49/user/mo | **$295B** (Microsoft market cap) / **$211B revenue** (FY24) | CodeQL SAST, Secret scanning, Dependabot, Supply chain, PR quality gates |
| 2 | **[Datadog Code Security](https://www.datadoghq.com/product/code-security/)** | **$31/host/mo** (APM + Code Security) | **14-day free trial**; Free tier: 5 hosts, 1M spans/mo | **$48B** market cap / **$2.13B revenue** (FY24) | IAST, RASP, SAST, SCA, APM tracing, Runtime vulnerability correlation |
| 3 | **[Snyk](https://snyk.io/)** | **$52/user/mo** (Team plan, annual) | **Free forever**: 200 tests/mo, 1 user, basic SAST/SCA | **$7.4B** valuation (2024) / **~$300M ARR** | SAST, SCA, Container, IaC, Reachability, AppRisk prioritization |
| 4 | **[Semgrep](https://semgrep.dev/)** | **$40/user/mo** (Team, annual) | **Free forever**: 10 private repos, 100k LOC, 5 users | **$1.2B** valuation (2024) / **~$50M ARR** | SAST, Reachability, Custom rules, Supply chain, Secrets |
| 5 | **[SonarQube Cloud](https://www.sonarsource.com/products/sonarcloud/)** | **$150/mo** (Team, 10 users, annual) | **Free forever**: Public repos unlimited; Private: 30-day trial | **$4.7B** valuation (2024) / **~$200M ARR** (SonarSource) | SAST, Taint analysis, Quality gates, 30+ languages, PR decoration |
| 6 | **[Checkmarx One](https://checkmarx.com/)** | **~$45,000/yr** (Starter, 5 apps) | **14-day free trial**; No free forever tier | **$1.15B** valuation (2023) / **~$180M ARR** | SAST, DAST, IAST, SCA, API Security, Supply chain, KICS IaC |
| 7 | **[Veracode](https://www.veracode.com/)** | **~$50,000/yr** (Base platform) | **14-day free trial**; No free forever tier | **$2.5B** valuation (CA Technologies) / **~$400M revenue** | SAST, DAST, SCA, Manual pen-test, AI remediation, Policy engine |
| 8 | **[Mend.io](https://www.mend.io/)** | **~$35,000/yr** (Team, 10 developers) | **Free forever**: 5 developers, basic SCA/SAST | **$1.1B** valuation (2023) / **~$100M ARR** | SAST, Reachability, Container, AI remediation, License compliance |
| 9 | **[Contrast Security](https://www.contrastsecurity.com/)** | **~$40,000/yr** (Assess + Protect) | **30-day free trial**; No free forever tier | **$500M** valuation (2023) / **~$80M ARR** | IAST, RASP, SCA, Runtime attack prevention, Observability |
| 10 | **[Aikido Security](https://aikido.dev/)** | **$349/mo** (Team, 10 developers, annual) | **Free forever**: 5 developers, 3 repos, basic SAST/SCA/DAST | **$100M** valuation (2024) / **~$10M ARR** | SAST, DAST, RASP (Zen), Reachability, Secrets, Noise reduction |

> **Notes**: Pricing reflects **publicly listed starting tiers** (annual billing where noted) as of Dec 2026. Enterprise contracts vary significantly (volume discounts, multi-year, bundled modules). "Free forever" tiers are perpetual; "trial" tiers expire. Valuation/revenue from latest public filings, funding announcements, or credible estimates (PitchBook, TechCrunch, Sacra, The Information).


## Open-Source GitHub Projects 🔓

| GitHub_Stars | Project | Description | Language |
|-------|---------|-------------|----------|
| [![corazawaf/coraza](https://img.shields.io/github/stars/corazawaf/coraza?style=social&color=white)](https://github.com/corazawaf/coraza/stargazers) | **[Coraza WAF (`corazawaf/coraza`)](https://github.com/corazawaf/coraza)** | Enterprise-grade, OWASP CRS-compatible open-source WAF in Go providing in-process middleware and proxy virtual patching for runtime code flaws. | Go |
| [![kubescape/kubescape](https://img.shields.io/github/stars/kubescape/kubescape?style=social&color=white)](https://github.com/kubescape/kubescape/stargazers) | **[Kubescape (`kubescape/kubescape`)](https://github.com/kubescape/kubescape)** | CNCF incubating Kubernetes security platform using eBPF runtime sensor to verify which packages/files are actually loaded and reachable in production. | Go |
| [![falcosecurity/falco](https://img.shields.io/github/stars/falcosecurity/falco?style=social&color=white)](https://github.com/falcosecurity/falco/stargazers) | **[Falco (`falcosecurity/falco`)](https://github.com/falcosecurity/falco)** | CNCF graduated runtime threat detection engine monitoring Linux syscalls and eBPF events to catch active runtime code exploitation and container escapes. | C++ |
| [![projectdiscovery/nuclei](https://img.shields.io/github/stars/projectdiscovery/nuclei?style=social&color=white)](https://github.com/projectdiscovery/nuclei/stargazers) | **[Nuclei (`projectdiscovery/nuclei`)](https://github.com/projectdiscovery/nuclei)** | Fast, template-driven vulnerability scanner powered by thousands of YAML templates for verifying live exploitable flaws across running web apps and APIs. | Go |
| [![cilium/tetragon](https://img.shields.io/github/stars/cilium/tetragon?style=social&color=white)](https://github.com/cilium/tetragon/stargazers) | **[Tetragon (`cilium/tetragon`)](https://github.com/cilium/tetragon)** | eBPF-based security observability and real-time runtime enforcement engine blocking unexpected child process spawns (RCE), file reads, and network sockets. | Go/C |
| [![github/codeql](https://img.shields.io/github/stars/github/codeql?style=social&color=white)](https://github.com/github/codeql/stargazers) | **[CodeQL (`github/codeql`)](https://github.com/github/codeql)** | GitHub's semantic code analysis engine and query library treating code as queryable data to uncover deep interprocedural data-flow and taint vulnerabilities. | QL/Java |
| [![semgrep/semgrep](https://img.shields.io/github/stars/semgrep/semgrep?style=social&color=white)](https://github.com/semgrep/semgrep/stargazers) | **[Semgrep OSS (`semgrep/semgrep`)](https://github.com/semgrep/semgrep)** | Fast, open-source static analysis engine supporting thousands of community taint-tracking and security rules across 30+ languages without requiring full builds. | OCaml |
| [![zaproxy/zaproxy](https://img.shields.io/github/stars/zaproxy/zaproxy?style=social&color=white)](https://github.com/zaproxy/zaproxy/stargazers) | **[OWASP ZAP (`zaproxy/zaproxy`)](https://github.com/zaproxy/zaproxy)** | World's most widely deployed open-source DAST scanner actively probing running web applications and APIs for runtime code vulnerabilities. | Java |
| [![baidu/openrasp](https://img.shields.io/github/stars/baidu/openrasp?style=social&color=white)](https://github.com/baidu/openrasp/stargazers) | **[OpenRASP (`baidu/openrasp`)](https://github.com/baidu/openrasp)** | Flagship open-source RASP engine hooking directly into Java (JVM) and PHP runtimes to detect and block SQLi, RCE, and deserialization attacks in memory. | Java/C++ |
| [![DefectDojo/django-DefectDojo](https://img.shields.io/github/stars/DefectDojo/django-DefectDojo?style=social&color=white)](https://github.com/DefectDojo/django-DefectDojo/stargazers) | **[DefectDojo (`DefectDojo/django-DefectDojo`)](https://github.com/DefectDojo/django-DefectDojo)** | Leading open-source ASPM platform deduplicating findings from Semgrep, CodeQL, ZAP, Trivy, and runtime scanners into unified SLA workflows. | Python |
| [![joernio/joern](https://img.shields.io/github/stars/joernio/joern?style=social&color=white)](https://github.com/joernio/joern/stargazers) | **[Joern (`joernio/joern`)](https://github.com/joernio/joern)** | Open-source code analysis platform built on Code Property Graphs (CPG) enabling deep, multi-language taint analysis and custom vulnerability research. | Scala |
| [![SonarSource/sonarqube](https://img.shields.io/github/stars/SonarSource/sonarqube?style=social&color=white)](https://github.com/SonarSource/sonarqube/stargazers) | **[SonarQube Community Build (`SonarSource/sonarqube`)](https://github.com/SonarSource/sonarqube)** | Self-hosted open-source code quality and security platform providing automated bug, hotspot, and vulnerability detection across dozens of languages. | Java |
| [![Bearer/bearer](https://img.shields.io/github/stars/Bearer/bearer?style=social&color=white)](https://github.com/Bearer/bearer/stargazers) | **[Bearer (`Bearer/bearer`)](https://github.com/Bearer/bearer)** | Open-source code security and privacy SAST scanner performing data-flow analysis to map sensitive data (PII/PHI) exposure and OWASP Top 10 code risks. | TypeScript |
| [![PyCQA/bandit](https://img.shields.io/github/stars/PyCQA/bandit?style=social&color=white)](https://github.com/PyCQA/bandit/stargazers) | **[Bandit (`PyCQA/bandit`)](https://github.com/PyCQA/bandit)** | Standard open-source static security linter for Python ASTs detecting common insecure coding patterns, shell injections, and weak cryptography. | Python |
| [![securego/gosec](https://img.shields.io/github/stars/securego/gosec?style=social&color=white)](https://github.com/securego/gosec/stargazers) | **[Gosec (`securego/gosec`)](https://github.com/securego/gosec)** | Fast open-source Go security checker inspecting Go ASTs for SQLi, command injection, TLS misconfigurations, and unsafe memory usage. | Go |
| [![find-sec-bugs/find-sec-bugs](https://img.shields.io/github/stars/find-sec-bugs/find-sec-bugs?style=social&color=white)](https://github.com/find-sec-bugs/find-sec-bugs/stargazers) | **[SpotBugs + Find Security Bugs (`find-sec-bugs/find-sec-bugs`)](https://github.com/find-sec-bugs/find-sec-bugs)** | Comprehensive static analysis plugin for Java/Kotlin/Scala bytecode detecting 140+ vulnerability types including XXE, deserialization, and SQLi. | Java |
| [![golang/vuln](https://img.shields.io/github/stars/golang/vuln?style=social&color=white)](https://github.com/golang/vuln/stargazers) | **[govulncheck (`golang/vuln`)](https://github.com/golang/vuln)** | Official Go vulnerability scanner performing static call-graph reachability analysis to alert only when vulnerable functions are actually invoked. | Go |
| [![ZupIT/horusec](https://img.shields.io/github/stars/ZupIT/horusec?style=social&color=white)](https://github.com/ZupIT/horusec/stargazers) | **[Horusec (`ZupIT/horusec`)](https://github.com/ZupIT/horusec)** | Open-source security orchestration CLI uniting multiple SAST, secret, and dependency analyzers into a single CI/CD pipeline gate. | Go |
| [![jvm-rasp/jrasp-agent](https://img.shields.io/github/stars/jvm-rasp/jrasp-agent?style=social&color=white)](https://github.com/jvm-rasp/jrasp-agent/stargazers) | **[JRASP (`jvm-rasp/jrasp-agent`)](https://github.com/jvm-rasp/jrasp-agent)** | Modern, lightweight open-source Java RASP agent utilizing dynamic bytecode instrumentation to monitor sensitive sinks and runtime exploit attempts. | Java |
| [![presidentbeef/brakeman](https://img.shields.io/github/stars/presidentbeef/brakeman?style=social&color=white)](https://github.com/presidentbeef/brakeman/stargazers) | **[Brakeman (`presidentbeef/brakeman`)](https://github.com/presidentbeef/brakeman)** | Fast, zero-configuration static analysis security scanner built specifically for Ruby on Rails applications. | Ruby |
| [![vimeo/psalm](https://img.shields.io/github/stars/vimeo/psalm?style=social&color=white)](https://github.com/vimeo/psalm/stargazers) | **[Psalm (`vimeo/psalm`)](https://github.com/vimeo/psalm)** | Static analysis and taint-tracking security checks across modern PHP web codebases (complements PHPStan). | PHP |
| [![schemathesis/schemathesis](https://img.shields.io/github/stars/schemathesis/schemathesis?style=social&color=white)](https://github.com/schemathesis/schemathesis/stargazers) | **[Schemathesis (`schemathesis/schemathesis`)](https://github.com/schemathesis/schemathesis)** | Property-based API fuzzing that automatically tests running OpenAPI/GraphQL endpoints for runtime crashes and edge-case flaws. | Python |
| [![google/clusterfuzz](https://img.shields.io/github/stars/google/clusterfuzz?style=social&color=white)](https://github.com/google/clusterfuzz/stargazers) | **[OSS-Fuzz / ClusterFuzz (`google/clusterfuzz`)](https://github.com/google/clusterfuzz)** | Google's scalable continuous fuzzing infrastructure uncovering memory corruption and runtime logic bugs before release. | Python |
| [![owasp-modsecurity/ModSecurity](https://img.shields.io/github/stars/owasp-modsecurity/ModSecurity?style=social&color=white)](https://github.com/owasp-modsecurity/ModSecurity/stargazers) | **[ModSecurity (`owasp-modsecurity/ModSecurity`)](https://github.com/owasp-modsecurity/ModSecurity)** | Industry-standard open-source WAF engine protecting running HTTP applications against OWASP Top 10 runtime exploits via Envoy, NGINX, and Apache. | C++ |

> **Stars_Counts** fetched via GitHub API (Dec 2026). Badges link to each project's stargazers page. Table sorted by ⭐ descending.


### Additional Strong Open-Source Options

- **[Brakeman](https://github.com/presidentbeef/brakeman)** – Ruby on Rails specialist
- **[Psalm](https://github.com/vimeo/psalm) / [PHPStan](https://github.com/phpstan/phpstan)** – PHP taint tracking
- **[Schemathesis](https://github.com/schemathesis/schemathesis)** – API property-based fuzzing
- **[OSS-Fuzz / ClusterFuzz](https://github.com/google/clusterfuzz)** – Continuous fuzzing at scale


## How to Contribute 🤝

1. Fork the repository
2. Add your entry in the appropriate section (SaaS or Open-Source)
3. Keep descriptions factual, concise, and link to official sources
4. For SaaS: include pricing tier, free tier/trial details, and company valuation/revenue if available
5. For OSS: ensure Stars_Badge uses `style=social&color=white` and links to stargazers
6. Sort tables: SaaS by company size (desc), OSS by GitHub_Stars (desc)
7. Open a Pull Request


## Disclaimer ⚠️

This list is curated for informational purposes only. Inclusion does not imply endorsement. Pricing, features, and valuations change frequently—verify with vendors before making decisions. Open-source project activity levels vary; check commit frequency and issue response before adoption.


## Star History ⭐

[![Star History Chart](https://star-history.dera.page/svg?repos=ishandutta2007/Awesome-Runtime-Code-Security&type=date&legend=top-left)](https://star-history.dera.page/#ishandutta2007/Awesome-Runtime-Code-Security&type=date&legend=top-left)
[![Star History Chart](https://www.star-history.com/svg?repos=ishandutta2007/Awesome-Runtime-Code-Security&type=date&legend=top-left)](https://www.star-history.com/#ishandutta2007/Awesome-Runtime-Code-Security&type=date&legend=top-left)


## Support ☕

⭐ **If you find this list useful, please star the repo!** It helps others discover it.

🍴 **Fork** to customize for your team's AppSec stack.

🔗 **Share** with your DevSecOps / AppSec colleagues.

☕ **Buy me a coffee** — sponsorships keep this list updated and ad-free:

[![Sponsor](https://img.shields.io/badge/Sponsor-GitHub%20Sponsors-ea4aaa?style=for-the-badge&logo=github&logoColor=white)](https://github.com/sponsors/ishandutta2007)

Thank you for supporting open-source security! 🙏


---

*Curated with ❤️ by [ishandutta2007](https://github.com/ishandutta2007) — Part of the [Awesome-Awesome-Awesome](https://github.com/ishandutta2007/Awesome-Awesome-Awesome) collection.*

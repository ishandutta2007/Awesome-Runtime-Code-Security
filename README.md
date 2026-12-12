# Awesome-Runtime-Code-Security

# Top Runtime Code Security Ecosystem

**Curated List of SaaS/Enterprise Platforms & Open-Source GitHub Projects**  
*Focused on Interactive Application Security Testing (IAST), Runtime Application Self-Protection (RASP), Code-to-Cloud Reachability, SAST/DAST Engines, Dynamic Code Instrumentation & AppSec Triage*  
**Last updated: December 2026**

This repository tracks notable **SaaS/enterprise platforms** and **open-source projects** for **Runtime Code Security**. These systems bridge application source code with live production execution—combining Runtime Application Self-Protection (RASP), Interactive Application Security Testing (IAST), code-level vulnerability reachability, eBPF/APM runtime instrumentation, and automated SAST/DAST verification to detect and block SQLi, RCE, SSRF, and deserialization exploits in real time.

**Examples** include Datadog Code Security, Snyk, Semgrep, SonarQube Cloud, Veracode, Checkmarx, Mend.io, Aikido Security, Contrast Security, and GitHub Advanced Security (the category leaders).

**Open-source emphasis**: Commercial IAST/RASP agents are specialized, so this section is heavily expanded with every major active project for open-source RASP & runtime firewalls, code-to-runtime reachability and SAST engines, dynamic DAST & fuzzing scanners, eBPF kernel-to-code sensors, and AppSec orchestration platforms — ideal for AppSec engineers, DevSecOps teams, security researchers, and backend developers.

Contributions welcome! Open a PR to add/update entries. Keep descriptions factual and link to official sites.

## Table of Contents
- [SaaS/Hosted Platforms](#saashosted-platforms)
- [Open-Source GitHub Projects](#open-source-github-projects)
- [How to Contribute](#how-to-contribute)
- [Disclaimer](#disclaimer)

## SaaS/Hosted Platforms

- **[Datadog Code Security](https://datadoghq.com)**  
  Runtime-aware application security platform combining IAST, RASP, SAST, and SCA with live APM distributed tracing to detect and block code-level vulnerabilities in production.

- **[Snyk (Snyk Code & AppRisk)](https://snyk.io)**  
  Developer-first security platform uniting AI-powered SAST, dependency reachability analysis, and runtime container context to prioritize exploitable code flaws.

- **[Semgrep (Semgrep Code & Supply Chain)](https://semgrep.dev)**  
  Fast, customizable static analysis and reachability platform enabling AppSec teams to enforce custom security guardrails and verify whether vulnerable functions are called.

- **[SonarQube Cloud (formerly SonarCloud)](https://sonarsource.com)**  
  Cloud code quality and security platform offering deep taint analysis, SAST vulnerability detection, and automated pull-request quality gates across 30+ languages.

- **[Veracode](https://veracode.com)**  
  Enterprise application security suite unifying SAST, DAST, SCA, manual penetration testing, and automated AI-assisted security flaw remediation.

- **[Checkmarx One](https://checkmarx.com)**  
  Cloud-native Application Security Platform combining SAST, DAST, IAST, SCA, API security, and supply chain protection in one unified dashboard.

- **[Mend.io](https://mend.io)**  
  Enterprise AppSec platform integrating SAST, call-graph reachability analysis, container security, and AI-driven code remediation.

- **[Aikido Security](https://aikido.dev)**  
  All-in-one developer security platform featuring Zen in-app firewall/RASP protection, SAST, reachability filtering, DAST, and noise-reduced triage.

- **[Contrast Security](https://contrastsecurity.com)**  
  Pioneering IAST and RASP platform embedding instrumentation agents directly inside application runtimes to detect vulnerabilities during testing and block attacks in production.

- **[GitHub Advanced Security (CodeQL)](https://github.com)**  
  Native GitHub application security suite powered by semantic CodeQL taint-tracking queries, secret scanning push protection, and Dependabot alerts.

## Open-Source GitHub Projects

- **[OpenRASP (`baidu/openrasp`)](https://github.com)**  
  Flagship open-source Runtime Application Self-Protection (RASP) engine hooking directly into Java (JVM) and PHP runtimes to detect and block SQL injection, RCE, and deserialization attacks in memory.

- **[JRASP (`jvm-rasp/jrasp-agent`)](https://github.com)**  
  Modern, lightweight open-source Java RASP agent utilizing dynamic bytecode instrumentation to monitor sensitive sinks, native calls, and runtime exploit attempts with low overhead.

- **[Coraza WAF (`corazawaf/coraza`)](https://github.com)**  
  Enterprise-grade, OWASP Core Rule Set (CRS)-compatible open-source Web Application Firewall written in Go providing in-process middleware and proxy virtual patching for runtime code flaws.

- **[ModSecurity (`owasp-modsecurity/ModSecurity`)](https://github.com)**  
  Industry-standard open-source web application firewall engine protecting running HTTP applications against OWASP Top 10 runtime exploits via Envoy, NGINX, and Apache.

- **[Semgrep OSS (`semgrep/semgrep`)](https://github.com)**  
  Fast, open-source static code analysis engine supporting thousands of community taint-tracking and security rules across 30+ programming languages without requiring full builds.

- **[CodeQL (`github/codeql`)](https://github.com)**  
  GitHub's open-source semantic code analysis engine and query library treating code as queryable data to uncover deep interprocedural data-flow and taint vulnerabilities.

- **[Bearer (`Bearer/bearer`)](https://github.com)**  
  Open-source code security and privacy SAST scanner performing data-flow analysis to map sensitive data (PII/PHI) exposure and OWASP Top 10 code risks.

- **[Bandit (`PyCQA/bandit`)](https://github.com)**  
  Standard open-source static security linter for Python ASTs detecting common insecure coding patterns, shell injections, and weak cryptography.

- **[Gosec (`securego/gosec`)](https://github.com)**  
  Fast open-source Go security checker inspecting Go Abstract Syntax Trees (AST) for SQL injection, command injection, TLS misconfigurations, and unsafe memory usage.

- **[SpotBugs with Find Security Bugs (`find-sec-bugs/find-sec-bugs`)](https://github.com)**  
  Comprehensive open-source static analysis plugin for Java, Kotlin, and Scala bytecode detecting 140+ vulnerability types including XXE, deserialization, and SQLi.

- **[SonarQube Community Build (`SonarSource/sonarqube`)](https://github.com)**  
  Self-hosted open-source code quality and security platform providing automated bug, hotspot, and vulnerability detection across dozens of languages.

- **[Joern (`joernio/joern`)](https://github.com)**  
  Open-source code analysis platform built on Code Property Graphs (CPG) enabling deep, multi-language taint analysis and custom vulnerability research across C/C++, Java, Python, and JS.

- **[OWASP ZAP (`zaproxy/zaproxy`)](https://github.com)**  
  World's most widely deployed open-source Dynamic Application Security Testing (DAST) scanner actively probing running web applications and APIs for runtime code vulnerabilities.

- **[Nuclei (`projectdiscovery/nuclei`)](https://github.com)**  
  Fast, template-driven open-source vulnerability scanner powered by thousands of YAML templates for verifying live exploitable flaws across running web apps and APIs.

- **[Tetragon (`cilium/tetragon`)](https://github.com)**  
  eBPF-based security observability and real-time runtime enforcement engine from Cilium blocking unexpected child process spawns (RCE), file reads, and network sockets in the kernel.

- **[Falco (`falcosecurity/falco`)](https://github.com)**  
  CNCF graduated runtime threat detection engine monitoring Linux syscalls and eBPF events to catch active runtime code exploitation and container escapes.

- **[Kubescape (`kubescape/kubescape`)](https://github.com)**  
  CNCF incubating Kubernetes security platform using an eBPF runtime sensor to verify which packages and files in an application are actually loaded and reachable in production.

- **[govulncheck (`golang/vuln`)](https://github.com)**  
  Official open-source Go vulnerability scanner performing static call-graph reachability analysis to alert only when vulnerable functions are actually invoked in code paths.

- **[DefectDojo (`DefectDojo/django-DefectDojo`)](https://github.com)**  
  Leading open-source Application Security Posture Management (ASPM) platform deduplicating findings from Semgrep, CodeQL, ZAP, Trivy, and runtime scanners into unified SLA workflows.

- **[Horusec (`ZupIT/horusec`)](https://github.com)**  
  Open-source security orchestration CLI uniting multiple SAST, secret, and dependency analyzers into a single CI/CD pipeline gate.

### Additional Strong Open-Source Options

- **[Brakeman (`presidentbeef/brakeman`)](https://github.com)** for a fast, zero-configuration static analysis security scanner built specifically for Ruby on Rails applications.
- **[Psalm (`vimeo/psalm`) & PHPStan](https://github.com)** for static analysis and taint-tracking security checks across modern PHP web codebases.
- **[Schemathesis (`schemathesis/schemathesis`)](https://github.com)** for property-based API fuzzing that automatically tests running OpenAPI/GraphQL endpoints for runtime crashes and edge-case flaws.
- **[OSS-Fuzz / ClusterFuzz (`google/clusterfuzz`)](https://github.com)** for Google's scalable continuous fuzzing infrastructure uncovering memory corruption and runtime logic bugs before release.

# Awesome-Digital-Employee-Experience

## Top Digital Employee Experience (DEX) Platforms Ecosystem

**Curated List of SaaS Products & Open-Source GitHub Projects**  
*Focused on Endpoint Telemetry, Employee Experience Scoring, Proactive Remediation & Digital Workplace Visibility*  
**Last updated: August 2026**

This repository tracks notable **SaaS platforms** and **open-source projects** for **Digital Employee Experience (DEX)**. These tools continuously collect endpoint telemetry, measure application and device performance, correlate with employee sentiment, surface digital friction, and enable proactive or automated remediation to improve productivity and satisfaction across physical, virtual, and hybrid work environments.

**Examples** include Nexthink, ControlUp, Lakeside SysTrack, 1E, Tanium Experience, Omnissa Workspace ONE Experience, Aternity, Device42 Experience, SysTrack, and Login VSI (the category leaders).

**Open-source emphasis**: This section is heavily expanded with every major active project for self-hosting, endpoint visibility, real-time metrics, observability stacks, and custom digital experience tooling — ideal for IT operations, digital workplace teams, and engineers building transparent, vendor-independent DEX capabilities.

Contributions welcome! Open a PR to add/update entries. Keep descriptions factual and link to official sites.

## Table of Contents
- [SaaS/Hosted Platforms](#saas-hosted-platforms)
- [Open-Source GitHub Projects](#open-source-github-projects)
- [How to Contribute](#how-to-contribute)
- [Disclaimer](#disclaimer)

## SaaS/Hosted Platforms

| Platform | Description | Pricing | Size/Valuation |
|---|---|---|---|
| **[Tanium Experience](https://www.tanium.com/)** | Real-time endpoint visibility and experience capabilities built on Tanium’s linear-chain architecture for rapid data collection, security, and remediation at scale. | Custom / Contact Sales | $9B Valuation |
| **[Omnissa Workspace ONE Experience](https://www.omnissa.com/)** | DEX and experience management platform integrated with Workspace ONE UEM, delivering insights, playbooks, and optimization across devices and virtual workspaces. | Custom / Contact Sales | ~$3.8B Valuation |
| **[Nexthink](https://www.nexthink.com/)** | Pioneer DEX platform providing real-time endpoint telemetry, employee sentiment correlation, AI-driven insights, and autonomous remediation for digital workplace experience. | Custom / Contact Sales | $1.1B Valuation |
| **[Aternity (Riverbed)](https://www.aternity.com/)** | Digital experience and APM-focused platform that monitors end-user transactions, SaaS applications, and device performance with business activity correlation. | Custom / Contact Sales | ~$1B Revenue |
| **[ControlUp](https://www.controlup.com/)** | Real-time EUC and DEX platform specializing in VDI/DaaS, physical endpoints, unified communications monitoring, health scoring, and low-code automation. | Custom / Contact Sales | $500M+ Valuation |
| **[Lakeside SysTrack](https://www.lakesidesoftware.com/)** | High-fidelity endpoint intelligence platform collecting thousands of data points for deep diagnostics, historical analysis, capacity planning, and experience scoring. | Custom / Contact Sales | $100M+ Revenue |
| **[1E](https://www.1e.com/)** | Autonomous endpoint management and DEX solution with real-time querying (Tachyon), software optimization, and automated remediation across large estates. | Custom / Contact Sales | $50M+ Revenue |
| **[Device42](https://www.device42.com/)** | IT asset and discovery platform with experience and dependency insights that help teams understand infrastructure impact on employee digital workflows. | Custom / Contact Sales | $50M+ Revenue |
| **[Login VSI](https://www.loginvsi.com/)** | Performance testing and benchmarking platform for virtual desktops and applications, measuring and optimizing end-user experience in VDI environments. | Custom / Contact Sales | $20M+ Revenue |

## Open-Source GitHub Projects

- **[Osquery](https://github.com/osquery/osquery)**  
  Endpoint visibility framework that turns operating systems into relational databases, enabling SQL-based queries for processes, software, network, and system state across fleets.

- **[Netdata](https://github.com/netdata/netdata)**  
  Real-time performance and health monitoring for systems, containers, and applications with high-resolution metrics, low overhead, and beautiful dashboards.

- **[Prometheus + Grafana](https://github.com/prometheus/prometheus)**  
  Industry-standard open-source metrics collection, storage, alerting, and visualization stack widely used for endpoint and infrastructure observability.

- **[Zabbix](https://www.zabbix.com/)**  
  Full-featured open-source monitoring platform supporting agents, SNMP, auto-discovery, alerting, and dashboards for servers, endpoints, and networks.

- **[OneUptime](https://github.com/oneuptime/oneuptime)**  
  Complete open-source observability platform covering uptime, status pages, logs, APM, error tracking, and incident management in a single system.

- **[SigNoz](https://github.com/SigNoz/signoz)**  
  Open-source alternative to Datadog/New Relic providing metrics, traces, and logs with OpenTelemetry support for application and infrastructure visibility.

- **[Uptime Kuma](https://github.com/louislam/uptime-kuma)**  
  Self-hosted uptime monitoring tool with beautiful status pages, multi-protocol checks, and extensive notification integrations.

- **[Checkmk](https://github.com/Checkmk/checkmk)**  
  Powerful open-source IT monitoring platform with agent-based and agentless checks, auto-discovery, and comprehensive reporting.

- **[Icinga](https://github.com/Icinga/icinga2)**  
  Modern open-source monitoring system (Nagios-compatible) with distributed monitoring, powerful configuration, and flexible alerting.

- **[LibreNMS](https://github.com/librenms/librenms)**  
  Auto-discovering network and infrastructure monitoring system with strong SNMP support, graphs, and alerting.

- **[Glances](https://github.com/nicolargo/glances)**  
  Cross-platform system monitoring tool that provides a curses- or web-based overview of CPU, memory, disk, network, and processes.

- **[Cockpit](https://github.com/cockpit-project/cockpit)**  
  Web-based Linux server administration and monitoring interface offering real-time system metrics and management capabilities.

### Additional Strong Open-Source Options

- **OpenTelemetry collectors and exporters** for custom endpoint and application telemetry pipelines.
- **Telegraf + InfluxDB + Grafana** or **VictoriaMetrics** stacks for high-cardinality metrics.
- **osquery extensions and FleetDM / Kolide** community tooling for large-scale endpoint querying.
- **Node Exporter, Windows Exporter, and process exporters** for Prometheus-based host monitoring.
- **RMM-adjacent projects** and script-based remediation frameworks that can be combined with observability data.
- Many community **digital workplace dashboards**, **sentiment correlation notebooks**, and **automation playbooks**.

**Frameworks for building custom systems**: Combine **Osquery** or **Netdata** agents for endpoint telemetry, **Prometheus + Grafana** (or **SigNoz / OneUptime**) for storage and visualization, **Zabbix / Checkmk** for alerting and inventory, and scripting/automation layers for a self-hosted digital employee experience platform.

## How to Contribute

1. Fork the repo.
2. Add/edit entries in `README.md` (follow existing format).
3. Include: name, link, 1–2 sentence description, and whether it's SaaS or open-source.
4. Submit PR with a short explanation.

Star the repo if you find it useful!

## Disclaimer

- This is a **community-curated** list — not exhaustive and not an endorsement.
- Digital employee experience tools must respect privacy regulations and organizational policies regarding endpoint data collection.
- Self-hosted open-source solutions require proper security hardening, data retention controls, and operational reliability.

---

**Made for digital workplace leaders, IT operations teams, endpoint engineers, and employee experience practitioners.**  
Let's make digital employee experience more transparent, measurable, and improvable.

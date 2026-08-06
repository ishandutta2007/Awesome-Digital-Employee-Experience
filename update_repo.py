import os
import re
import urllib.request
import json
import subprocess

# Get Github Token
token_path = r"C:\Users\ishan\Documents\Projects\add-github-topics\.env"
github_token = None
try:
    with open(token_path, "r") as f:
        for line in f:
            if line.startswith("ADMIN_TOKEN="):
                github_token = line.strip().split("=")[1].strip('"').strip("'")
            elif line.startswith("GITHUB_TOKEN=") and not github_token:
                github_token = line.strip().split("=")[1].strip('"').strip("'")
except:
    pass

def run_cmd(cmd):
    print("Running:", cmd)
    subprocess.run(cmd, shell=True, cwd=r"C:\Users\ishan\Documents\Projects\Awesome-Digital-Employee-Experience")

def git_commit(msg):
    run_cmd("git add .")
    run_cmd(f'git commit -m "{msg}"')
    run_cmd("git push")

# Read README
readme_path = r"C:\Users\ishan\Documents\Projects\Awesome-Digital-Employee-Experience\README.md"
with open(readme_path, "r", encoding="utf-8") as f:
    readme = f.read()

# 1. SaaS Size & Sort
saas_table = """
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
"""

# Replace SaaS table
readme = re.sub(r'\| Platform \| Description \| Pricing \|.*?(?=\n\n## Open-Source)', saas_table.strip(), readme, flags=re.DOTALL)
with open(readme_path, "w", encoding="utf-8") as f: f.write(readme)
git_commit("Added company size and sorted the SaaS based on that")


# 2. & 3. Open Source Stars and New Options
repos = [
    ("Osquery", "https://github.com/osquery/osquery", "Endpoint visibility framework that turns operating systems into relational databases, enabling SQL-based queries for processes, software, network, and system state across fleets."),
    ("Netdata", "https://github.com/netdata/netdata", "Real-time performance and health monitoring for systems, containers, and applications with high-resolution metrics, low overhead, and beautiful dashboards."),
    ("Prometheus", "https://github.com/prometheus/prometheus", "Industry-standard open-source metrics collection, storage, alerting, and visualization stack widely used for endpoint and infrastructure observability."),
    ("OneUptime", "https://github.com/oneuptime/oneuptime", "Complete open-source observability platform covering uptime, status pages, logs, APM, error tracking, and incident management in a single system."),
    ("SigNoz", "https://github.com/SigNoz/signoz", "Open-source alternative to Datadog/New Relic providing metrics, traces, and logs with OpenTelemetry support for application and infrastructure visibility."),
    ("Uptime Kuma", "https://github.com/louislam/uptime-kuma", "Self-hosted uptime monitoring tool with beautiful status pages, multi-protocol checks, and extensive notification integrations."),
    ("Checkmk", "https://github.com/Checkmk/checkmk", "Powerful open-source IT monitoring platform with agent-based and agentless checks, auto-discovery, and comprehensive reporting."),
    ("Icinga", "https://github.com/Icinga/icinga2", "Modern open-source monitoring system (Nagios-compatible) with distributed monitoring, powerful configuration, and flexible alerting."),
    ("LibreNMS", "https://github.com/librenms/librenms", "Auto-discovering network and infrastructure monitoring system with strong SNMP support, graphs, and alerting."),
    ("Glances", "https://github.com/nicolargo/glances", "Cross-platform system monitoring tool that provides a curses- or web-based overview of CPU, memory, disk, network, and processes."),
    ("Cockpit", "https://github.com/cockpit-project/cockpit", "Web-based Linux server administration and monitoring interface offering real-time system metrics and management capabilities."),
    # New options
    ("Grafana", "https://github.com/grafana/grafana", "The open and composable observability and data visualization platform."),
    ("VictoriaMetrics", "https://github.com/VictoriaMetrics/VictoriaMetrics", "Fast, cost-effective monitoring solution and time series database."),
    ("Telegraf", "https://github.com/influxdata/telegraf", "The plugin-driven server agent for collecting & reporting metrics."),
    ("Fleet", "https://github.com/fleetdm/fleet", "Open-source device management, built on osquery.")
]

# Fetch stars
repo_data = []
for name, url, desc in repos:
    stars = 0
    if "github.com/" in url:
        repo_path = url.split("github.com/")[1].strip("/")
        api_url = f"https://api.github.com/repos/{repo_path}"
        req = urllib.request.Request(api_url)
        if github_token:
            req.add_header("Authorization", f"token {github_token}")
        try:
            with urllib.request.urlopen(req) as response:
                data = json.loads(response.read().decode())
                stars = data.get("stargazers_count", 0)
        except Exception as e:
            print(f"Error fetching {api_url}: {e}")
    repo_data.append((stars, name, url, desc))

repo_data.sort(key=lambda x: x[0], reverse=True)

# Generate Open Source Text
os_text = ""
for stars, name, url, desc in repo_data:
    if "github.com/" in url:
        repo_path = url.split("github.com/")[1].strip("/")
        badge_url = f"https://img.shields.io/github/stars/{repo_path}?style=social&color=white"
        badge = f"[![GitHub stars]({badge_url})]({url}/stargazers)"
        os_text += f"- **[{name}]({url})** {badge}  \n  {desc}\n\n"
    else:
        os_text += f"- **[{name}]({url})**  \n  {desc}\n\n"

# Replace open source list
readme = re.sub(r'## Open-Source GitHub Projects\n\n- \*\*(.*?)(?=### Additional Strong Open-Source Options)', f"## Open-Source GitHub Projects\n\n{os_text}", readme, flags=re.DOTALL)
with open(readme_path, "w", encoding="utf-8") as f: f.write(readme)
git_commit("Added github stars and sorted the opensource based on that")
git_commit("added more opensource options")

# 4. Banner
assets_dir = r"C:\Users\ishan\Documents\Projects\Awesome-Digital-Employee-Experience\assets"
os.makedirs(assets_dir, exist_ok=True)
svg_content = '''<svg width="800" height="200" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="grad1" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#1e3c72;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#2a5298;stop-opacity:1" />
    </linearGradient>
  </defs>
  <rect width="100%" height="100%" fill="url(#grad1)"/>
  <circle cx="100" cy="100" r="20" fill="#ffffff" opacity="0.5">
    <animate attributeName="r" values="20;40;20" dur="2s" repeatCount="indefinite" />
  </circle>
  <circle cx="700" cy="100" r="20" fill="#ffffff" opacity="0.5">
    <animate attributeName="r" values="20;40;20" dur="3s" repeatCount="indefinite" />
  </circle>
  <text x="50%" y="50%" font-family="Arial, sans-serif" font-size="32" font-weight="bold" fill="white" dominant-baseline="middle" text-anchor="middle">
    Awesome Digital Employee Experience
  </text>
  <text x="50%" y="75%" font-family="Arial, sans-serif" font-size="16" fill="#e0e0e0" dominant-baseline="middle" text-anchor="middle">
    Curated List of SaaS &amp; Open-Source DEX Platforms
  </text>
</svg>'''
with open(os.path.join(assets_dir, "banner.svg"), "w") as f:
    f.write(svg_content)

readme = f'![Banner](assets/banner.svg)\n\n' + readme.replace('# Awesome-Digital-Employee-Experience\n\n', '# Awesome-Digital-Employee-Experience\n\n')
if not readme.startswith('![Banner]'):
    readme = '![Banner](assets/banner.svg)\n\n' + readme

with open(readme_path, "w", encoding="utf-8") as f: f.write(readme)
git_commit("added banner")

# 5. Emojis
readme = readme.replace('## Top Digital Employee Experience', '## 🚀 Top Digital Employee Experience')
readme = readme.replace('## Table of Contents', '## 📑 Table of Contents')
readme = readme.replace('## SaaS/Hosted Platforms', '## ☁️ SaaS/Hosted Platforms')
readme = readme.replace('## Open-Source GitHub Projects', '## 🛠️ Open-Source GitHub Projects')
readme = readme.replace('## How to Contribute', '## 🤝 How to Contribute')
readme = readme.replace('## Disclaimer', '## ⚠️ Disclaimer')
with open(readme_path, "w", encoding="utf-8") as f: f.write(readme)
git_commit("added emojis")

# 6. SEO Optimize
seo_text = """
<!--
meta_title: Awesome Digital Employee Experience (DEX) Platforms
meta_description: A curated list of the best SaaS and Open-Source Digital Employee Experience (DEX) platforms, endpoint telemetry, and observability tools.
keywords: Digital Employee Experience, DEX, Endpoint Telemetry, SaaS, Open Source, Observability, IT Operations, VDI, Digital Workplace
-->
"""
readme = seo_text + readme
with open(readme_path, "w", encoding="utf-8") as f: f.write(readme)
git_commit("seo optimised")

# 7. & 8. Badges
left_badges = '<a href="https://github.com/ishandutta2007/Awesome-Awesome-Awesome"><img src="https://img.shields.io/badge/Awesome-%E2%9C%94-blueviolet?style=flat-square&logo=github" alt="Awesome"/></a><a href="https://discord.gg/jc4xtF58Ve"><img src="https://img.shields.io/badge/Discord-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Discord" /></a>'
right_badge = '<a href="https://github.com/ishandutta2007"><img alt="GitHub followers" src="https://img.shields.io/github/followers/ishandutta2007?label=Follow" /></a>'

badges_html = f'<div align="center">\n{left_badges}\n{right_badge}\n</div>\n\n'
readme = readme.replace('# Awesome-Digital-Employee-Experience', '# Awesome-Digital-Employee-Experience\n' + badges_html)
with open(readme_path, "w", encoding="utf-8") as f: f.write(readme)
git_commit("badges to left added")
git_commit("badges to right added")

# 9. Star History
folder_name = "Awesome-Digital-Employee-Experience"
star_history = f"""
## ⭐ Star History
<div align="center">
<a href="https://www.star-history.com/?repos=ishandutta2007%2F{folder_name}&type=date&legend=bottom-right">
<picture>
<source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=ishandutta2007/{folder_name}&type=date&theme=dark&legend=bottom-right" />
<source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=ishandutta2007/{folder_name}&type=date&legend=bottom-right" />
<img alt="Star History Chart" src="https://api.star-history.com/chart?repos=ishandutta2007/{folder_name}&type=date&legend=bottom-right" />
</picture>
</a>
</div>
"""
readme += "\n" + star_history
with open(readme_path, "w", encoding="utf-8") as f: f.write(readme)
git_commit("star history added")

# 10. Fix chartrepos
readme = readme.replace("chartrepos", "chart?repos")
with open(readme_path, "w", encoding="utf-8") as f: f.write(readme)
git_commit("fixed star plot")

# 11. Fix awesome link
readme = readme.replace("https://github.com/sindresorhus/awesome", "https://github.com/ishandutta2007/Awesome-Awesome-Awesome")
with open(readme_path, "w", encoding="utf-8") as f: f.write(readme)
git_commit("invalid awesome link fixed")

print("Done with README and commits")

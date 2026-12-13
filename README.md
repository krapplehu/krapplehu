<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg">
    <img alt="Krapple | Founder at pingless.org" src="./assets/hero-dark.svg" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://pingless.org"><img src="https://img.shields.io/badge/pingless.org-free%20forever%20hosting-059669?style=for-the-badge&logo=cloudflare&logoColor=white" alt="pingless.org"></a>
  <a href="https://ai.pingless.org/docs/api-reference"><img src="https://img.shields.io/badge/Pingless%20AI-Minecraft%20Plugins-0284c7?style=for-the-badge&logo=openai&logoColor=white" alt="Pingless AI"></a>
  <a href="https://blackcatapi.com"><img src="https://img.shields.io/badge/BlackCatAPI-Multi--Model%20Gateway-111827?style=for-the-badge&logo=typescript&logoColor=3178C6" alt="BlackCatAPI"></a>
</p>

I build free-forever game and cloud hosting at **[pingless.org](https://pingless.org)**, maintain TypeScript SDKs for AI tooling, and fix bugs in the open-source proxies, panels, collectors, and virtualization stacks I run in production.

### What I'm building

| Project | What it does | Stack |
| --- | --- | --- |
| **[pingless.org](https://pingless.org)** | Free-forever hosting infrastructure built on Proxmox VE, Docker, and custom edge tooling. | `Proxmox` `Docker` `Go` `Laravel` |
| **[PinglessAI-SDK](https://github.com/krapplehu/PinglessAI-SDK)** (`@pingless/sdk`) | Official TypeScript SDK and Discord bot for [Pingless AI](https://ai.pingless.org/docs/api-reference): turn plain English into working Minecraft plugins, Skript, and data packs. | `TypeScript` `Node.js` `Discord.js` |
| **[blackcatapi-sdk](https://github.com/krapplehu/blackcatapi-sdk)** (`@blackcatapi/sdk`) | Official TypeScript SDK for [BlackCatAPI](https://blackcatapi.com): one API key, one endpoint, automatic provider failover across Node.js, browsers, and edge runtimes. | `TypeScript` `Fetch API` `Edge` |
| **[cloudflare-custom-pages-nextjs-fork](https://github.com/krapplehu/cloudflare-custom-pages-nextjs-fork)** | Next.js custom error and interstitial pages for Cloudflare edge setups. | `Next.js` `TypeScript` `Cloudflare` |

### Live GitHub telemetry

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/stats-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/stats-light.svg">
    <img alt="Krapple Live GitHub Activity" src="./assets/stats-dark.svg" width="100%">
  </picture>
</p>

### Upstream open-source PRs

<!-- UPSTREAM_PRS:START -->
| Repository | Pull Request | Status |
| --- | --- | --- |
| `gin-gonic/gin` | [#4974: fix(render): pass r.Data instead of &r.Data to bson.Marshal](https://github.com/gin-gonic/gin/pull/4974) | ![Open](https://img.shields.io/badge/open-238636?style=flat-square) |
| `fatedier/frp` | [#5664: fix(vhost): run checkAuth before successHook](https://github.com/fatedier/frp/pull/5664) | ![Open](https://img.shields.io/badge/open-238636?style=flat-square) |
| `restic/restic` | [#22268: forget: map keep reasons by snapshot ID instead of list index](https://github.com/restic/restic/pull/22268) | ![Open](https://img.shields.io/badge/open-238636?style=flat-square) |
| `prometheus/alertmanager` | [#5852: notify/slack: return error when template rendering fails](https://github.com/prometheus/alertmanager/pull/5852) | ![Open](https://img.shields.io/badge/open-238636?style=flat-square) |
| `labstack/echo` | [#3275: fix(middleware): restore response writer after gzip compression](https://github.com/labstack/echo/pull/3275) | ![Open](https://img.shields.io/badge/open-238636?style=flat-square) |
| `goreleaser/goreleaser` | [#7409: fix(nfpm): preserve Goarm64 and Target on package artifacts](https://github.com/goreleaser/goreleaser/pull/7409) | ![Open](https://img.shields.io/badge/open-238636?style=flat-square) |
| `itzg/mc-router` | [#686: fix: clear default route on removal/reset and lock GetDefaultRoute](https://github.com/itzg/mc-router/pull/686) | ![Open](https://img.shields.io/badge/open-238636?style=flat-square) |
| `rclone/rclone` | [#10608: fs/accounting: fix data races on Transfer.acc](https://github.com/rclone/rclone/pull/10608) | ![Open](https://img.shields.io/badge/open-238636?style=flat-square) |
| `bpg/terraform-provider-proxmox` | [#3439: fix(file): detect source_file changes in fileRead](https://github.com/bpg/terraform-provider-proxmox/pull/3439) | ![Open](https://img.shields.io/badge/open-238636?style=flat-square) |
| `traefik/traefik` | [#14526: Replace full path in ingress-nginx rewrite-target middleware](https://github.com/traefik/traefik/pull/14526) | ![Open](https://img.shields.io/badge/open-238636?style=flat-square) |
| `influxdata/telegraf` | [#20422: fix(parsers.xpath): Parse fields_int values as 64-bit integers](https://github.com/influxdata/telegraf/pull/20422) | ![Open](https://img.shields.io/badge/open-238636?style=flat-square) |
| `pterodactyl/panel` | [#7344: fix(console): prevent browser translation crash in server stats](https://github.com/pterodactyl/panel/pull/7344) | ![Open](https://img.shields.io/badge/open-238636?style=flat-square) |
| `henrygd/beszel` | [#3036: fix(hub): reset failed ZFS fetch cooldown on WebSocket reconnect](https://github.com/henrygd/beszel/pull/3036) | ![Open](https://img.shields.io/badge/open-238636?style=flat-square) |
<!-- UPSTREAM_PRS:END -->

<sub>Synced daily via GitHub Actions from live GitHub API data.</sub>

### Stack & infrastructure

<p>
  <img src="https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white" alt="Go">
  <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white" alt="TypeScript">
  <img src="https://img.shields.io/badge/PHP-777BB4?style=flat-square&logo=php&logoColor=white" alt="PHP">
  <img src="https://img.shields.io/badge/Laravel-FF2D20?style=flat-square&logo=laravel&logoColor=white" alt="Laravel">
  <img src="https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB" alt="React">
  <img src="https://img.shields.io/badge/Next.js-000000?style=flat-square&logo=nextdotjs&logoColor=white" alt="Next.js">
  <img src="https://img.shields.io/badge/Bash-4EAA25?style=flat-square&logo=gnubash&logoColor=white" alt="Bash">
</p>

<p>
  <img src="https://img.shields.io/badge/Proxmox%20VE-E57000?style=flat-square&logo=proxmox&logoColor=white" alt="Proxmox VE">
  <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker">
  <img src="https://img.shields.io/badge/Terraform-7B42BC?style=flat-square&logo=terraform&logoColor=white" alt="Terraform">
  <img src="https://img.shields.io/badge/Traefik-24A1C1?style=flat-square&logo=traefikproxy&logoColor=white" alt="Traefik">
  <img src="https://img.shields.io/badge/Cloudflare-F38020?style=flat-square&logo=cloudflare&logoColor=white" alt="Cloudflare">
  <img src="https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black" alt="Linux">
  <img src="https://img.shields.io/badge/Prometheus-E6522C?style=flat-square&logo=prometheus&logoColor=white" alt="Prometheus">
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/footer-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/footer-light.svg">
    <img alt="pingless.org signal footer" src="./assets/footer-dark.svg" width="100%">
  </picture>
</p>

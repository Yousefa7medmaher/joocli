<p align="center"><img src="./.github/assets/header.svg" width="100%" alt="JooCLI. A terminal assistant in one Python file: AI chat plus Docker, Kubernetes and network helpers."/></p>

<div align="center">

```
     ██╗ ██████╗  ██████╗      ██████╗██╗     ██╗
     ██║██╔═══██╗██╔═══██╗    ██╔════╝██║     ██║
     ██║██║   ██║██║   ██║    ██║     ██║     ██║
██   ██║██║   ██║██║   ██║    ██║     ██║     ██║
╚█████╔╝╚██████╔╝╚██████╔╝    ╚██████╗███████╗██║
 ╚════╝  ╚═════╝  ╚═════╝      ╚═════╝╚══════╝╚═╝
```

**Smart Terminal Assistant — v5.0**

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green?logo=opensourceinitiative&logoColor=white)](LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-brightgreen)](https://github.com)
[![AI Streaming](https://img.shields.io/badge/AI-Streaming-purple?logo=anthropic)](https://anthropic.com)
[![DevOps Ready](https://img.shields.io/badge/DevOps-Ready-orange?logo=docker&logoColor=white)](https://docker.com)
[![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20macOS%20%7C%20WSL-lightgrey)](https://github.com)

AI-powered shell with streaming responses · auto error detection · Docker inspector · K8s tools · network toolkit

[Installation](#installation) • [AI Setup](#ai-setup) • [Commands](#commands) • [Network](#network-tools) • [Docker](#docker-inspector) • [FAQ](#faq) • [License](#license)

</div>

---

## <img src="./.github/assets/icon-overview.svg" width="30" align="top" alt=""/> Overview

JooCLI is an intelligent terminal shell that enhances your command-line experience with:

- **Streaming AI** - Claude, ChatGPT, Groq, or Gemini with real-time responses
- **Auto Error Detection** - Instant fixes for 24+ common error patterns
- **50+ Built-in Docs** - Complete command reference with examples
- **Network Toolkit** - Ping, traceroute, DNS, WHOIS, port scanning, ARP
- **Docker Inspector** - Containers, images, logs, stats, exec
- **Kubernetes Tools** - Pods, logs, exec, describe, context management
- **DevOps Ready** - JWT decoder, SSL inspector, benchmarking tools
- **Zero Dependencies** - Pure Python stdlib, no pip required

---

<a id="installation"></a>

## <img src="./.github/assets/icon-install.svg" width="30" align="top" alt=""/> Installation

### Option 1: Run Directly

```bash
# Fix Windows CRLF if on WSL
sed -i 's/\r//' joo_cli.py

python3 joo_cli.py
```

### Option 2: Install as Global Command (Recommended)

```bash
chmod +x joo_cli.py
sudo cp joo_cli.py /usr/local/bin/joo
joo
```

### Option 3: One-Line Install

```bash
sudo curl -fsSL https://raw.githubusercontent.com/Yousefa7medmaher/joocli/master/joo_cli.py \
  -o /usr/local/bin/joo && sudo chmod +x /usr/local/bin/joo && joo
```

**Requirements:** Python 3.8+ · Linux, macOS, or WSL2 · No pip packages needed

---

<a id="ai-setup"></a>

## <img src="./.github/assets/icon-ai.svg" width="30" align="top" alt=""/> AI Setup

JooCLI supports four AI providers. Choose one to get started.

| Provider | Speed | Best For | Get Key |
|----------|-------|----------|---------|
| **Groq / LLaMA** | Fastest | Quick answers, free tier | [console.groq.com](https://console.groq.com) |
| **Claude** | Smartest | Complex debugging | [console.anthropic.com](https://console.anthropic.com) |
| **ChatGPT** | Reliable | General use | [platform.openai.com](https://platform.openai.com) |
| **Gemini** | Free | Budget option | [aistudio.google.com](https://aistudio.google.com) |

### Configure API Key

Inside JooCLI shell:

```bash
:ai key groq gsk_xxxxxxxxxxxx
:ai key claude sk-ant-xxxxxxxxxxxx
```

Or use environment variables:

```bash
export GROQ_API_KEY="gsk_xxxxxxxxxxxx"
export ANTHROPIC_API_KEY="sk-ant-xxxxxxxxxxxx"
```

Switch between providers anytime:

```bash
:ai set groq
:ai set claude
:ai status
```

---

<a id="commands"></a>

## <img src="./.github/assets/icon-usage.svg" width="30" align="top" alt=""/> Commands

### AI Assistant

```bash
:ai why does my container keep restarting?
:ai fix the error above
:ai explain SIGKILL vs SIGTERM
:ai how do I forward port 5432 over SSH?
:ai explain              # Analyze last command output
:ai clear               # Reset conversation
:ai status              # Show configured providers
:ai set groq            # Switch provider
:ai models              # List available models
```

### Help & Documentation

```bash
:help grep              # All flags with real example
:help docker            # Container management
:help ssh               # SSH options
:help                   # List all 50+ documented commands
```

### Error Fixing

```bash
:fix                    # Re-analyze last error
:fix "permission denied"
:fix "address already in use"
:last                   # Show last error and full log
```

### Shell

```bash
ping google.com         # Run live commands
top                     # Interactive commands work normally
ls -lah /var/log        # Any command runs as expected
:history 20 docker      # Last 20 commands matching "docker"
:clear                  # Clear screen
exit                    # Exit JooCLI
```

---

<a id="network-tools"></a>

## <img src="./.github/assets/icon-network.svg" width="30" align="top" alt=""/> Network Tools

### Ping

```bash
:ping 8.8.8.8           # 4 packets (default)
:ping google.com 10     # 10 packets
```

### Traceroute

```bash
:trace 1.1.1.1          # Auto-selects mtr, traceroute, or tracepath
```

### DNS Lookup

```bash
:dns google.com         # A, AAAA, MX, NS, TXT records
:dns github.com MX      # Specific record type
:dns 8.8.8.8            # Reverse PTR lookup
```

### WHOIS

```bash
:whois google.com       # Domain registration info
:whois 8.8.8.8          # IP ownership and ASN
```

### ARP Table

```bash
:arp                    # Show all neighbors
```

### TCP Connectivity

```bash
:net check github.com:443       # TCP probe with HTTP status
:net check 192.168.1.1          # Check ports 22, 80, 443
:net scan 192.168.1.0/24        # Subnet scan (requires nmap)
```

### Network Overview

```bash
:net                    # Interfaces, routing, DNS, public IP
:ports                  # All listening ports with process names
```

---

<a id="docker-inspector"></a>

## <img src="./.github/assets/icon-docker.svg" width="30" align="top" alt=""/> Docker Inspector

```bash
:docker                          # Full report: containers, images, volumes
:docker logs myapp               # Last 50 log lines
:docker logs myapp 200           # Last 200 lines
:docker inspect myapp            # Ports, env vars, mounts, policy
:docker exec myapp bash          # Open shell in container
:docker stop myapp               # Stop container
:docker start myapp              # Start container
:docker restart myapp            # Restart container
:docker stats                    # Live resource usage
:docker rm myapp                 # Remove container
```

---

## <img src="./.github/assets/icon-kubernetes.svg" width="30" align="top" alt=""/> Kubernetes Tools

```bash
:k8s                            # Full cluster overview
:k8s pods [namespace]           # List pods with status
:k8s logs <pod> [namespace]     # Pod logs with fuzzy match
:k8s exec <pod> [namespace]     # Enter pod shell
:k8s describe <resource> [name] # Describe any resource
:k8s top [namespace]            # Pod resource usage
:k8s ctx                        # List and switch contexts
:k8s ns <namespace>             # Set default namespace
```

---

## <img src="./.github/assets/icon-usage.svg" width="30" align="top" alt=""/> DevOps Tools

```bash
:jwt <token>                    # Decode and inspect JWT
:ssl <host[:port]>              # TLS certificate inspector
:b64 <text>                     # Base64 encode
:b64 -d <encoded>               # Base64 decode
:hash <text> [algo]             # Hash (sha256/md5/sha1/sha512)
:url <text>                     # URL encode
:url -d <encoded>               # URL decode
:bench                          # Quick CPU + disk benchmark
:watch <cmd> [interval]         # Re-run command every N seconds
```

---

## <img src="./.github/assets/icon-docs.svg" width="30" align="top" alt=""/> Built-in Documentation

Run `:help COMMAND` for any of these 50+ commands:

**Files:** ls, cd, pwd, mkdir, rm, cp, mv, ln, touch, find, locate, stat, file

**View/Edit:** cat, less, head, tail, grep, awk, sed, sort, uniq, wc, cut, tr, tee

**Disk:** df, du, lsblk, mount, umount, chmod, chown

**Processes:** ps, top, htop, kill, pkill, killall, nice, nohup, jobs, bg, fg

**Network:** ping, traceroute, mtr, dig, nslookup, host, whois, curl, wget, ss, netstat, lsof, nmap, ip, arp, iptables, ufw, tcpdump

**SSH/Transfer:** ssh, scp, rsync, tar

**DevOps:** git, docker, kubectl, helm, terraform, aws, gcloud, az, systemctl, journalctl

---

## <img src="./.github/assets/icon-warning.svg" width="30" align="top" alt=""/> Error Auto-Detection

JooCLI automatically detects and provides fixes for 24+ common errors:

| Error | Instant Fix |
|-------|------------|
| command not found | Check spelling, install package, fix PATH |
| permission denied | Use sudo, check ls -la, fix with chmod |
| address already in use | lsof -i :PORT, kill -9 PID |
| connection refused | Check service status, check ports |
| no space left on device | df -h, du -sh, sort by size |
| name or service not known | DNS failure, check resolv.conf |
| SSL certificate | Check system clock, update-ca-certificates |
| authentication failed | Check SSH key permissions |
| host unreachable | ping, traceroute, check firewall |
| out of memory | free -h, kill processes, add swap |
| python3\r CRLF error | sed -i 's/\r//' yourfile.py |
| Docker OOMKilled | Increase memory limit |
| CrashLoopBackOff | Check logs, environment variables |

---

## <img src="./.github/assets/icon-config.svg" width="30" align="top" alt=""/> Configuration Files

| File | Purpose |
|------|---------|
| `joo_cli.py` | Main application (only file needed) |
| `~/.joocli_config.json` | Saved API keys and active provider |
| `~/.joocli_history` | JooCLI command history |
| `~/.joocli_errors.log` | Captured errors with timestamps |
| `~/.joocli/plugins/` | Custom plugin directory |
| `~/.joocli/snippets.json` | Saved command snippets |

---

## <img src="./.github/assets/icon-security.svg" width="30" align="top" alt=""/> API Key Prefixes

Ensure you're using the correct key for each provider:

| Provider | Prefix | Example |
|----------|--------|---------|
| Claude (Anthropic) | `sk-ant-` | sk-ant-api03-... |
| ChatGPT (OpenAI) | `sk-` | sk-proj-... |
| Groq | `gsk_` | gsk_Ks3x... |
| Gemini | `AIza` | AIzaSy... |

---

<a id="faq"></a>

## <img src="./.github/assets/icon-help.svg" width="30" align="top" alt=""/> FAQ

**Q: Ctrl-C crashes the shell?**
> Fixed in v4.0+. Ctrl-C now only interrupts the running command and never crashes the shell.

**Q: python3\r: No such file or directory?**
> Windows CRLF line endings in the script. Fix: `sed -i 's/\r//' joo_cli.py`

**Q: AI says "no provider configured"?**
> Set a key with `:ai key groq YOUR_KEY` or `export GROQ_API_KEY=...` (Groq has a free tier)

**Q: :trace says tool not found?**
> Install traceroute: `sudo apt install traceroute` or `brew install mtr` (macOS)

**Q: :net scan is slow?**
> nmap scans take time on large subnets. Use `:net check HOST:PORT` for quick connectivity test.

**Q: Does this work on macOS?**
> Yes. Install mtr with: `brew install mtr`. Ping syntax differs slightly but works the same way.

**Q: Can I use multiple AI keys?**
> Yes. Save all keys and switch between them: `:ai key <provider> <key>` then `:ai set <provider>`

**Q: How do I create custom snippets?**
> Use `:snippet save <name> <command>` then run with `:run <name>`

---

<a id="license"></a>

## <img src="./.github/assets/icon-license.svg" width="30" align="top" alt=""/> License

MIT License

Copyright (c) 2026 Yousef Ahmed Maher

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

---

## <img src="./.github/assets/icon-people.svg" width="30" align="top" alt=""/> Contributing

Contributions are welcome! Please feel free to open issues or submit pull requests.

## <img src="./.github/assets/icon-people.svg" width="30" align="top" alt=""/> Support

For issues, questions, or contributions, visit:
- GitHub: https://github.com/Yousefa7medmaher/joocli
- Homepage: https://joocli.vercel.app

---

<div align="center">

Built with Python · DevOps First · Zero Dependencies

Made as part of a DevOps learning journey

</div>

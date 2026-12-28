<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/assets/joocli-on-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset=".github/assets/joocli-on-light.svg">
    <img alt="JooCLI by Yousef Ahmed Maher" src=".github/assets/joocli-on-light.svg" height="150">
  </picture>
</p>

<p align="center">
  <strong>A DevOps terminal in one Python file: Docker, Kubernetes, network and TLS checks, with an AI assistant when you want one.</strong>
</p>

<p align="center">
  <a href="https://github.com/Yousefa7medmaher/joocli/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/Yousefa7medmaher/joocli/actions/workflows/ci.yml/badge.svg?branch=master"></a>
  <img alt="Python 3.9 or newer" src="https://img.shields.io/badge/python-3.9%2B-1F5FD6?style=flat-square">
  <img alt="Dependencies: none" src="https://img.shields.io/badge/dependencies-none-12A89F?style=flat-square">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-DE9A1A?style=flat-square"></a>
</p>

<p align="center">
  <a href="#installation">Install</a> &middot;
  <a href="#commands">Commands</a> &middot;
  <a href="#network-tools">Network</a> &middot;
  <a href="#docker-inspector">Docker</a> &middot;
  <a href="#ai-setup">AI setup</a> &middot;
  <a href="#security">Security</a> &middot;
  <a href="#faq">FAQ</a>
</p>

---

## <img src="./.github/assets/icon-overview.svg" width="30" align="top" alt=""/> Overview

JooCLI is a shell you can stay in all day. Normal commands work as usual, and commands that start with `:` answer the questions you ask while something is broken:

- **AI assistant** - Claude, ChatGPT, Groq, or Gemini, streamed into the terminal (optional)
- **Error detection** - A suggested fix for 22 common error patterns, with no AI needed
- **Built-in docs** - 53 commands with their main flags and an example
- **Network Toolkit** - Ping, traceroute, DNS, WHOIS, port scanning, ARP
- **Docker Inspector** - Containers, images, logs, stats, exec
- **Kubernetes Tools** - Pods, logs, exec, describe, context management
- **DevOps tools** - JWT decoder, TLS inspector, hashing, encoding, a quick benchmark
- **No dependencies** - Python standard library only

---

<a id="installation"></a>

## <img src="./.github/assets/icon-install.svg" width="30" align="top" alt=""/> Installation

### Option 1: Run Directly

```bash
git clone https://github.com/Yousefa7medmaher/joocli.git
cd joocli
python3 joo_cli.py
```

### Option 2: Install as Global Command (Recommended)

```bash
bash install.sh
joo
```

### Option 3: One-Line Install

```bash
sudo curl -fsSL https://raw.githubusercontent.com/Yousefa7medmaher/joocli/master/joo_cli.py \
  -o /usr/local/bin/joo && sudo chmod +x /usr/local/bin/joo && joo
```

### One command, no shell

Every command also runs on its own. The exit code of a normal command is kept, so it works in scripts:

```bash
joo :ssl example.com
joo :net check db.internal:5432
joo --version
```

**Requirements:** Python 3.9+ · Linux, macOS, or WSL2 · No pip packages needed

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
:help                   # List the documented commands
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
:net check github.com:443       # TCP probe with timing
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
:docker                          # Full report: containers, images, compose projects
:docker logs myapp               # Last 50 log lines
:docker logs myapp 200           # Last 200 lines
:docker inspect myapp            # Ports, env vars (secrets hidden), mounts, policy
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

Run `:help COMMAND` for any of these 53 commands. For anything else JooCLI falls back to the first line of its `man` page.

**Files:** ls, cd, pwd, mkdir, rm, cp, mv, find, tar

**View and edit:** cat, less, head, tail, grep, awk, sed, jq

**System:** ps, top, kill, pkill, free, df, du, chmod, chown, dmesg, strace, systemctl, journalctl

**Network:** ping, dig, curl, wget, ss, lsof, nmap, ip, iptables, ufw, tcpdump, openssl

**Transfer:** ssh, scp, rsync

**DevOps:** git, docker, kubectl, helm, terraform, aws, gcloud, az

---

## <img src="./.github/assets/icon-warning.svg" width="30" align="top" alt=""/> Error Auto-Detection

JooCLI automatically detects and suggests a fix for 22 common errors:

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
| network is unreachable | ip addr, ip route, ping 8.8.8.8 |
| out of memory | free -h, kill processes, add swap |
| python3\r CRLF error | sed -i 's/\r//' yourfile.py |
| Docker OOMKilled | Increase memory limit |
| CrashLoopBackOff | Check logs, environment variables |

---

## <img src="./.github/assets/icon-config.svg" width="30" align="top" alt=""/> Configuration Files

| File | Purpose |
|------|---------|
| `joo_cli.py` | Main application (only file needed) |
| `~/.joocli/config.json` | Active provider, namespace, and keys when there is no OS keyring |
| `~/.joocli/history` | JooCLI command history |
| `~/.joocli/errors.log` | Captured errors with timestamps |
| `~/.joocli/conversation.json` | The last 20 AI turns (`:ai clear` deletes it) |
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

<a id="security"></a>

## <img src="./.github/assets/icon-security.svg" width="30" align="top" alt=""/> Security

- **API keys** go to the OS keyring when the `keyring` package is installed. Without it they are saved in `~/.joocli/config.json`, readable only by you. That file is obfuscated, not encrypted: someone with your account can recover the keys. Environment variables avoid saving them at all.
- **What the AI sees:** your question, the conversation, and for `:ai explain` the last command's output. Nothing is sent until you use `:ai`.
- **Secrets on screen:** `:docker inspect` hides values whose names look like passwords, tokens or keys.
- **Confirmation:** `rm -rf`, `:docker rm`, `:k8s delete` and similar commands ask first. It is a guard against slips, not a sandbox.
- **`:net scan`** runs nmap. Scan only networks you are allowed to scan.

---

<a id="faq"></a>

## <img src="./.github/assets/icon-help.svg" width="30" align="top" alt=""/> FAQ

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

[MIT](LICENSE). Copyright (c) 2026 Yousef Ahmed Maher.

---

## <img src="./.github/assets/icon-people.svg" width="30" align="top" alt=""/> Contributing

Issues and pull requests are welcome. Run the tests before you open one:

```bash
python3 -m unittest discover tests
```

## <img src="./.github/assets/icon-people.svg" width="30" align="top" alt=""/> Support

For issues, questions, or contributions, visit:
- GitHub: https://github.com/Yousefa7medmaher/joocli
- Homepage: https://joocli.vercel.app

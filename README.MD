# JooCLI - Smart Terminal Assistant

AI-powered shell with streaming responses, auto error detection, network tools, and Docker inspector.

## Overview

JooCLI is an intelligent terminal shell that enhances your command-line experience with:

- Streaming AI responses from Claude, ChatGPT, Groq, or Gemini
- Automatic error detection and instant fixes
- 50+ built-in command documentation
- Complete network toolkit (ping, traceroute, DNS, WHOIS, ARP, port scanning)
- Docker container and image inspector
- Pure Python with zero external dependencies

## Requirements

- Python 3.8 or higher
- Linux, macOS, or WSL2
- No pip packages required

## Installation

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

## AI Setup

JooCLI supports four AI providers. Choose one to get started.

| Provider | Speed | Best For | Get Key |
|----------|-------|----------|---------|
| Groq/LLaMA | Fastest | Quick answers, free tier | console.groq.com |
| Claude | Smartest | Complex debugging | console.anthropic.com |
| ChatGPT | Reliable | General use | platform.openai.com |
| Gemini | Free | Budget option | aistudio.google.com |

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
```

## Core Commands

### AI Assistant

```
:ai why does my container keep restarting?
:ai fix the error above
:ai explain SIGKILL vs SIGTERM
:ai how do I forward port 5432 over SSH?
:ai status                      # Show configured providers
:ai set groq                    # Switch to Groq
:ai key claude sk-ant-xxx       # Save Claude key
:ai models                      # List available models
```

### Help and Documentation

```
:help grep          # All flags with real example
:help dig           # DNS lookup flags
:help docker        # Container management
:help ssh           # SSH options
:help               # List all 50+ documented commands
```

### Error Fixing

```
:fix                # Re-analyze last error
:fix "permission denied"
:fix "address already in use"
:last               # Show last error and full log
```

### Shell

```
ping google.com     # Run live commands
top                 # Interactive commands work normally
ls -lah /var/log    # Any command runs as expected
:history 20 docker  # Last 20 commands matching "docker"
:clear              # Clear screen
exit                # Exit JooCLI
```

## Network Tools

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
```

### Network Overview

```bash
:net                    # Interfaces, routing, DNS, public IP
:ports                  # All listening ports with process names
:net scan 192.168.1.0/24  # Subnet scan (requires nmap)
```

## Docker Inspector

```bash
:docker                          # Full report: containers, images, volumes
:docker logs myapp               # Last 50 log lines
:docker logs myapp 200           # Last 200 lines
:docker inspect myapp            # Ports, env vars, mounts, policy
:docker exec myapp bash          # Open shell in container
:docker stop myapp               # Stop container
:docker start myapp              # Start container
:docker restart myapp            # Restart container
:docker rm myapp                 # Remove container
```

## Built-in Command Documentation

Run `:help COMMAND` for any of these commands:

Files: ls, cd, pwd, mkdir, rm, cp, mv, ln, touch, find, locate, stat, file

View/Edit: cat, less, head, tail, grep, awk, sed, sort, uniq, wc, cut, tr, tee

Disk: df, du, lsblk, mount, umount, chmod, chown

Processes: ps, top, htop, kill, pkill, killall, nice, nohup, jobs, bg, fg

Network: ping, traceroute, mtr, dig, nslookup, host, whois, curl, wget, ss, netstat, lsof, nmap, ip, arp, iptables, ufw, tcpdump

SSH/Transfer: ssh, scp, rsync, tar

System: git, docker, systemctl, journalctl, cron, env, which, uname, free, dmesg, openssl, strace

## Error Auto-Detection

JooCLI automatically detects and provides fixes for common errors:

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

## Configuration Files

| File | Purpose |
|------|---------|
| joo_cli.py | Main application (only file needed) |
| ~/.joocli_config.json | Saved API keys and active provider |
| ~/.joocli_history | JooCLI command history |
| ~/.joocli_errors.log | Captured errors with timestamps |

## Frequently Asked Questions

Q: Ctrl-C crashes the shell?
A: Fixed in v4.0. Ctrl-C now only interrupts the running command.

Q: python3\r: No such file or directory?
A: Windows CRLF line endings. Fix with: sed -i 's/\r//' joo_cli.py

Q: AI says "no provider configured"?
A: Set a key with :ai key groq YOUR_KEY or export GROQ_API_KEY=...

Q: :trace says tool not found?
A: Install with: sudo apt install traceroute or sudo apt install mtr

Q: :net scan is slow?
A: nmap scans take time. Use :net check HOST:PORT for quick check.

Q: Does this work on macOS?
A: Yes. ping syntax differs slightly. Install mtr with: brew install mtr

Q: Can I use multiple AI keys?
A: Yes. Save all keys and switch between them with :ai set PROVIDER

## API Key Prefixes

| Provider | Prefix | Example |
|----------|--------|---------|
| Claude (Anthropic) | sk-ant- | sk-ant-api03-... |
| ChatGPT (OpenAI) | sk- | sk-proj-... |
| Groq | gsk_ | gsk_Ks3x... |
| Gemini | AIza | AIzaSy... |

## License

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

## Support

For issues, questions, or contributions, visit the GitHub repository:
https://github.com/Yousefa7medmaher/joocli

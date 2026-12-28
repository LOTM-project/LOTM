# Candidates

Tools that may meet the inclusion criteria but are not yet listed because the claim has not been checked against
primary documentation. Do not treat anything here as confirmed.

| Tool | Reported capability | Status |
| --- | --- | --- |
| Cursor | Cloud agents, remote desktop control of agent VMs | Runs in vendor cloud VMs, so probably out of scope (not the endpoint). Confirm. |
| Gemini CLI | `gemini --acp` | Vendor docs describe ACP as JSON-RPC over stdio for a local parent process. No official network or relay remote feature found, so not listed. Third-party wrappers (for example HAPI, AgentRQ) exist but are out of scope. |
| Ollama | `OLLAMA_HOST=0.0.0.0:11434`; FAQ documents ngrok and Cloudflare Tunnel use | The vendor FAQ confirms a 127.0.0.1:11434 default and the OLLAMA_HOST override. It is a model server, not an agent with a shell, so it does not meet criterion 2 and is not listed. Exposure matters for model abuse, which is a different threat. |
| Cline | Desktop SSH remote (helper copied to `~/.cline/remote/`, SSH tunnel); gRPC Cline Core; ACP | Search summaries only. No official CLI remote-control server found. The SSH feature is the user connecting out to a box. Recheck docs.cline.bot before ruling out. |
| Aider | `aider --browser` | Local browser UI. No documented host or remote option found, so not listed. |
| LM Studio | Not researched | Model server like Ollama, probably out of scope. |

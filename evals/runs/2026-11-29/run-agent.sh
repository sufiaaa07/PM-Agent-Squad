#!/usr/bin/env bash
IFS=$'\t' read -r case agent brief agentfile <<<"$1"
R="${R:-$(pwd)/live-run}"
mkdir -p "$R/out/$case" "$R/work/$case-$agent"
cd "$R/work/$case-$agent"
sys="$(sed '1,/^---$/{/^---$/!d}' "$agentfile" | sed '1,/^---$/d')"
prompt="Here is the brief you've been given. Produce your deliverable for it, following your instructions exactly. Output only the deliverable in Markdown.

$(cat "$brief")"
printf "%s" "$prompt" | timeout 600 claude -p --no-session-persistence --strict-mcp-config --mcp-config {\"mcpServers\":{}} --output-format json --system-prompt "$sys" --disallowedTools "Bash,Edit,Write,Read,Glob,Grep,WebSearch,WebFetch,Task,NotebookEdit" > "$R/raw/$case--$agent.json" 2>"$R/raw/$case--$agent.err"
python3 -I -c "import json,sys;d=json.load(open(sys.argv[1]));open(sys.argv[2],'w').write(d.get('result',''))" "$R/raw/$case--$agent.json" "$R/out/$case/$agent.md" && echo "done $case $agent"

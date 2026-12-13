#!/usr/bin/env bash
# Query Semantic Scholar for the topic.md search queries; compact TSV out.
cd ~/Documents/thesis_template
out=.agent/scratch/s2_results.tsv
: > "$out"
q() {
  local tier="$1" yf="$2" q="$3" j body
  for j in 1 2 3 4 5 6; do
    body=$(curl -s -m 20 -x http://127.0.0.1:1081 --get 'https://api.semanticscholar.org/graph/v1/paper/search' \
      --data-urlencode "query=$q" --data-urlencode "year=$yf" --data-urlencode "limit=6" \
      --data-urlencode 'fields=title,year,citationCount,venue,externalIds')
    echo "$body" | grep -q '"data"' && break
    sleep 6
  done
  echo "$body" | python3 -c "
import json,sys
try: d=json.load(sys.stdin)
except Exception as e: print('$tier\t\tQUERY FAILED', file=sys.stderr); sys.exit()
for p in d.get('data') or []:
    doi=(p.get('externalIds') or {}).get('DOI','')
    print('$tier\t%s\t%s\t%s\t%s\t%s' % (p.get('year'), p.get('citationCount'), p['title'][:90], (p.get('venue') or '')[:40], doi))
" >> "$out"
  echo "--- $q" >> "$out"
  sleep 2
}
q T1 2019- "appropriate reliance on AI advice human decision verification"
q T1 2020- "verification effort human AI collaboration time cost"
q T1 2021- "cognitive forcing function overreliance AI"
q T1 2020- "confidence gated adaptive AI assistance"
q T2 2022- "LLM code generation human trust overreliance study"
q T2 2018- "selective assistance machine learning uncertainty"
q T2 2022- "confidence calibration large language models code"
q T2 2022- "AI code assistants education student reliance"
q T3 2015- "trust in automation principles taxonomy"
q T3 2020- "explainable AI survey overreliance"
q T3 2015- "self-assessment metacognition programming students"
cat "$out"

#!/usr/bin/env bash
# Query OpenAlex for the topic.md search queries; compact TSV out.
out=/home/hedg/Documents/thesis_template/.agent/scratch/oa_results.tsv
: > "$out"
q() {
  local tier="$1" from="$2" q="$3"
  curl -s -m 25 -x http://127.0.0.1:1081 --get 'https://api.openalex.org/works' \
    --data-urlencode "search=$q" --data-urlencode 'per-page=8' \
    --data-urlencode "filter=from_publication_date:${from}-01-01" \
    --data-urlencode 'select=title,publication_year,cited_by_count,primary_location,doi' \
  | python3 -c "
import json,sys
try: d=json.load(sys.stdin)
except Exception: print('$tier\tQUERY FAILED'); sys.exit()
for w in d.get('results',[]) or []:
    v=((w.get('primary_location') or {}).get('source') or {}).get('display_name') or ''
    print('$tier\t%s\t%s\t%s\t%s\t%s' % (w.get('publication_year'), w.get('cited_by_count'), (w.get('title') or '')[:95], v[:45], (w.get('doi') or '').replace('https://doi.org/','')))
" >> "$out"
  echo "--- $tier | $q" >> "$out"
  sleep 1
}
q T1 2019 "appropriate reliance AI advice human decision"
q T1 2020 "verification effort human AI collaboration"
q T1 2021 "cognitive forcing function overreliance AI"
q T1 2020 "confidence adaptive AI assistance human"
q T2 2022 "LLM code generation trust overreliance human study"
q T2 2018 "selective assistance uncertainty machine learning"
q T2 2022 "confidence calibration large language models"
q T2 2022 "AI code assistants education student reliance"
q T3 2015 "trust in automation principles"
q T3 2020 "explainable AI overreliance survey"
q T3 2015 "self-assessment metacognition programming students"
cat "$out"

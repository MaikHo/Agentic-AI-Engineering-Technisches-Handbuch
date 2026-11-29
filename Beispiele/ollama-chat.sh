#!/bin/sh
set -eu
: "${MODEL:?Setze MODEL auf ein lokal installiertes Modell}"
# jq verhindert fehlerhafte JSON-Interpolation. Nur Loopback, kein Cloud-Fallback.
jq -n --arg model "$MODEL" '{model:$model,messages:[{role:"user",content:"Erkläre einen Agent Loop in zwei Sätzen."}],stream:false}' | curl --fail --silent --show-error --max-time 120 -H 'Content-Type: application/json' --data-binary @- http://127.0.0.1:11434/api/chat

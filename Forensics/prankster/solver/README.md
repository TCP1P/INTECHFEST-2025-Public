### Analyze Traffic
% sysdig -r challenge.scap -p"%proc.name" | uniq > proc.txt
% sysdig -X -r challenge.scap -p"%evt.args" proc.name=curl > curl.txt
% head curl.txt
% sysdig -A -r challenge.scap -p"%evt.args" proc.name=curl | head

### Deobs Script
... ; ______=echo ...

### Solve
% sysdig -A -r challenge.scap 'evt.args contains "chunk"'
% sysdig -A -r challenge.scap 'evt.args contains "chunk"' | grep -oP '"data":"\K[^"]+' | uniq | rev | tr -d '\n' | fold -w 60 | rev | tr -d '\n' | xxd -r -p | openssl enc -aes-256-cfb -d -K "$(head -c 64 private_key.hex)" -iv "$(tail -c 32 private_key.hex)"
### Analyze
sysdig -X -r 2-challenge-fix-banget.pcapng -p"%proc.name" | uniq > proc.txt
sysdig -X -r 2-challenge-fix-banget.pcapng proc.name=wget -p"%evt.args" | uniq > wget.txt

### Deobs
cmatrix = pyinstractor -> pycdc
utama = cannot/?
libutama.so = dont prefer to
just do dynamic analysis, and you will got full decrypted, supposed to be it on challenge.scap but i filter it:P

### 
sysdig -A -r 2-challenge-fix-banget.pcapng | grep gist
sysdig -A -r 2-challenge-fix-banget.pcapng | grep init.txt
sysdig -X -r 2-challenge-fix-banget.pcapng proc.name=tail
sysdig -X -r 2-challenge-fix-banget.pcapng proc.name=head
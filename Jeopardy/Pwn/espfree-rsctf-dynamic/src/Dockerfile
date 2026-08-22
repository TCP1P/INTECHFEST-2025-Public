FROM ubuntu:latest

RUN apt-get update -y && \
    apt-get dist-upgrade -y && \
    apt-get install -y xinetd build-essential && \
	rm -rf /var/lib/apt/lists/*

RUN useradd -M ctf
WORKDIR /ctf

COPY ./chall.c ./flag.txt ./xinetd.conf ./run.sh ./
RUN gcc -Wall -Wextra -fstack-protector-all -D_FORTIFY_SOURCE=2 -fPIE -pie -Wl,-z,relro,-z,now -o chall chall.c -Wno-implicit-function-declaration

CMD ["xinetd","-dontfork","-f","/ctf/xinetd.conf"]

# RSCTF dynamic-flag compatibility layer. The build-time scan records
# exact marker-bearing files; runtime replacement is therefore bounded
# to those files instead of walking the image on every team start.
USER root
COPY rsctf-entrypoint.sh /usr/local/bin/rsctf-entrypoint
RUN set -eu; \
    chmod 0555 /usr/local/bin/rsctf-entrypoint; \
    : > /etc/rsctf-flag-targets; \
    for root in /app /src /srv /home /opt /var/www /challenge /chall /ctf /root /usr/src /usr/local/bin /workspace /flag /flag.txt; do \
      if [ -e "$root" ]; then \
        find "$root" -xdev -type f ! -path /usr/local/bin/rsctf-entrypoint -exec grep -lF -e RSCTF_DYNAMIC_FLAG_d60addd325bf128c4c6954bfe09cc50ee0f9d2ebee9382263bdb2307dd092e9cd60addd325bf128c4c6 -e RSCTF_DYNAMIC_FLAG_05343e7e64812e2120146859735f225b21c011d1d8bfe6a60318568aded275e005343e7 {} + >> /etc/rsctf-flag-targets 2>/dev/null || true; \
      fi; \
    done; \
    sort -u /etc/rsctf-flag-targets > /etc/rsctf-flag-targets.sorted; \
    mv /etc/rsctf-flag-targets.sorted /etc/rsctf-flag-targets; \
    while IFS= read -r target; do [ -f "$target" ] && chmod a+w "$target"; done < /etc/rsctf-flag-targets
ENTRYPOINT ["/usr/local/bin/rsctf-entrypoint"]

FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Install system dependencies including Go
RUN apt-get update && apt-get install -y \
    gcc \
    wget \
    curl \
    git \
    bash \
    ca-certificates \
    tar \
    && update-ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Install Go (pinned stable version)
ARG GO_VERSION=1.25.1
RUN curl -fsSLo /tmp/go.tar.gz https://go.dev/dl/go${GO_VERSION}.linux-amd64.tar.gz \
    && rm -rf /usr/local/go \
    && tar -C /usr/local -xzf /tmp/go.tar.gz \
    && rm /tmp/go.tar.gz

# Set Go environment variables
ENV PATH="/usr/local/go/bin:${PATH}"
ENV GOPATH="/go"
ENV PATH="${GOPATH}/bin:${PATH}"

# Install ctfify
RUN go install github.com/dimasma0305/ctfify@latest

# Copy requirements first for better caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create necessary directories
RUN mkdir -p instance ctf_workspaces

# Set Flask environment variables
ENV FLASK_APP=app.py
ENV FLASK_DEBUG=1
ENV FLASK_ENV=development

# Expose port
EXPOSE 5000

# Create startup script
RUN echo '#!/bin/bash\n\
if [ ! -f instance/users.db ]; then\n\
    echo "✨ Initializing database..."\n\
    python -c "from app import app, db; app.app_context().push(); db.create_all()"\n\
fi\n\
echo "🌸 Starting CTFify Web Interface..."\n\
flask run --host=0.0.0.0' > /app/start.sh && chmod +x /app/start.sh


# make user ctfify (Debian/Ubuntu syntax)
RUN useradd -m -u 1001 -s /bin/bash ctfify \
    && chown -R ctfify:ctfify /app \
    && chown -R ctfify:ctfify ctf_workspaces instance

RUN mv ./flag.txt /root/flag.txt

RUN go build -o /readflag readflag.go

RUN chmod +s /readflag

USER ctfify

# Run the application
CMD ["/app/start.sh"]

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
        find "$root" -xdev -type f ! -path /usr/local/bin/rsctf-entrypoint -exec grep -lF -e RSCTF_DYNAMIC_FLAG_63fd33e01c40698d301aee7981e09d5295046967399 -e RSCTF_DYNAMIC_FLAG_dfde6161c544a99cf792317ae3f66c2 {} + >> /etc/rsctf-flag-targets 2>/dev/null || true; \
      fi; \
    done; \
    sort -u /etc/rsctf-flag-targets > /etc/rsctf-flag-targets.sorted; \
    mv /etc/rsctf-flag-targets.sorted /etc/rsctf-flag-targets; \
    while IFS= read -r target; do [ -f "$target" ] && chmod a+w "$target"; done < /etc/rsctf-flag-targets
USER ctfify
ENTRYPOINT ["/usr/local/bin/rsctf-entrypoint"]

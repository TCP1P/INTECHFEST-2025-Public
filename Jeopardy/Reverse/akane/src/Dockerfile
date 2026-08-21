FROM ubuntu:latest

# Install runtime dependencies
RUN apt-get update && apt-get install -y \
    libz1 \
    && rm -rf /var/lib/apt/lists/*

# Create app directory
WORKDIR /app

# Copy the main binary
COPY main /app/main

# Make the binary executable
RUN chmod +x /app/main

# Create static directory for the server
RUN mkdir -p /app/static

# Expose port 5000
EXPOSE 5000

# Run the application
CMD ["sh", "-c", ": \"${RSCTF_FLAG:?RSCTF_FLAG is required}\"; export FLAG=\"$RSCTF_FLAG\"; unset RSCTF_FLAG; exec ./main"]

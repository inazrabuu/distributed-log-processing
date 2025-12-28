# This is the Dockerfile for the application.
# You may need to modify this file to install the necessary packages, environment variables, etc.
FROM ubuntu:latest

# Set working directory
WORKDIR /app

# Copy the compiled Go binary from the build context
COPY app-linux-amd64 app
COPY entrypoint.sh entrypoint.sh

# Make sure the binary is executable (in case it's not)
RUN chmod +x ./app
RUN chmod +x entrypoint.sh

# Set entrypoint to run the app
ENTRYPOINT ["/app/entrypoint.sh"]
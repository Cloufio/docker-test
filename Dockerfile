# 1. Take a base image to use. You can use Ubuntu 18.04
FROM ubuntu:18.04

# Set a non-interactive frontend to avoid prompts during build
ARG DEBIAN_FRONTEND=noninteractive

# 2. Copy current directory into new image directory called app
COPY . /app

# 3. Set current working directory to /app
WORKDIR /app

# 4. Use pip to install application defined dependencies
# We first need to update ubuntu and install python3 and pip
RUN apt-get update && \
    apt-get install -y python3-pip && \
    pip3 install -r requirements.txt

# 5. Set entrypoint application as python3
ENTRYPOINT ["python3"]

# 6. Start application by running app.py
CMD ["app.py"]

# 7. Expose port 5000 services outside the container.
EXPOSE 5000
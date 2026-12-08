# Big Data Analytics course image: Python 3.12, Java 17, PySpark 4.2 with Delta Lake 4.4.1, DuckDB 2.0, Polars.
# The same image runs as a devcontainer in GitHub Codespaces and locally in Docker.
FROM mcr.microsoft.com/devcontainers/python:1-3.12-bookworm

# Java 17 (PySpark 4 and Delta Lake 4 need Java 17+). default-jdk-headless on Debian 12 is OpenJDK 17
# and gives a fixed path /usr/lib/jvm/default-java on any architecture (amd64 in Codespaces, arm64 on a Mac).
# The base image ships a Yarn apt source with an expired GPG key, which makes apt-get update fail;
# Yarn is not needed, so we remove that source.
RUN rm -f /etc/apt/sources.list.d/yarn.list \
    && apt-get update \
    && export DEBIAN_FRONTEND=noninteractive \
    && apt-get install -y --no-install-recommends default-jdk-headless procps \
    && rm -rf /var/lib/apt/lists/*
ENV JAVA_HOME=/usr/lib/jvm/default-java \
    PYSPARK_PYTHON=python \
    PYTHONUNBUFFERED=1

COPY requirements.txt /tmp/bda/requirements.txt
RUN pip install --no-cache-dir -r /tmp/bda/requirements.txt

# Download the Delta Lake jars (from Maven) and the DuckDB delta extension at build time,
# as the vscode user, so nothing has to be downloaded on first start in class.
COPY warm_cache.py /tmp/bda/warm_cache.py
USER vscode
RUN python /tmp/bda/warm_cache.py
USER root

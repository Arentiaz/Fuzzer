# Start from a default ubuntu image.
FROM ubuntu:22.04

ENV TERM=xterm-256color
ENV PYTHONUNBUFFERED=1

# Install basic dependencies
RUN apt-get update && apt-get install -y binutils \
    build-essential \
    python3 \
    python3-pip \
    grep \
    && rm -rf /var/lib/apt/lists/*

RUN pip3 install rich
    
COPY fuzzer.py /fuzzer.py
COPY fuzzyCSV.py /fuzzyCSV.py
COPY fuzzyJSON.py /fuzzyJSON.py
COPY fuzzyUtils.py /fuzzyUtils.py
COPY fuzzyBinary.py /fuzzyBinary.py
# COPY fuzzyXML.py /fuzzyXML.py
COPY fuzzyUI.py /fuzzyUI.py

# Run the fuzzer
CMD ["python3", "-u", "/fuzzer.py"]

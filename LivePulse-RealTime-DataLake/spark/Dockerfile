FROM openjdk:11-jre-slim
RUN apt-get update && apt-get install -y python3 python3-pip wget unzip && rm -rf /var/lib/apt/lists/*
RUN pip3 install kafka-python
# Install spark (lightweight binary)
ENV SPARK_VERSION=3.3.2
RUN wget -q https://archive.apache.org/dist/spark/spark-${SPARK_VERSION}/spark-${SPARK_VERSION}-bin-hadoop3.tgz -O /tmp/spark.tgz \
 && tar -xzf /tmp/spark.tgz -C /opt && rm /tmp/spark.tgz
ENV SPARK_HOME=/opt/spark-${SPARK_VERSION}-bin-hadoop3
ENV PATH=$PATH:$SPARK_HOME/bin:$SPARK_HOME/sbin
WORKDIR /opt
COPY submit.sh /opt/submit.sh
RUN chmod +x /opt/submit.sh

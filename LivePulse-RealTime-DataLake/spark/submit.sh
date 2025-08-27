#!/usr/bin/env bash
# Simple wrapper to run the Scala job (expects assembled jar or uses spark-shell style)
echo "Starting LivePulse Spark job (local mode)"
# For demo, run spark-submit in local mode against the jobs folder (user can adapt to jar)
$SPARK_HOME/bin/spark-submit --class LivePulseStreaming --master local[*] /opt/jobs/livepulse_streaming.jar

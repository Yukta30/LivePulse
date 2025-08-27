# Jobs folder
This folder contains the Scala streaming job. In a real setup you'd build a fat JAR (sbt/ Maven) and use spark-submit to run it. For this demo the Docker image includes Spark and expects a JAR at /opt/jobs/livepulse_streaming.jar. You can adapt the job to a pySpark script for easier local runs if desired.

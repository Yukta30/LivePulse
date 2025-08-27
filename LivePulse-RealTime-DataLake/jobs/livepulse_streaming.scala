import org.apache.spark.sql.SparkSession
import org.apache.spark.sql.functions._
import org.apache.spark.sql.types._
import io.delta.tables._

object LivePulseStreaming {
  def main(args: Array[String]): Unit = {
    val spark = SparkSession.builder()
      .appName("LivePulseStreaming")
      .master("local[*]")
      .config("spark.sql.shuffle.partitions", "1")
      .getOrCreate()

    import spark.implicits._

    val schema = new StructType()
      .add("device_id", StringType)
      .add("ts", StringType)
      .add("status", StringType) // "online" or "offline"
      .add("battery", DoubleType)

    val kafkaBootstrap = sys.env.getOrElse("KAFKA_BOOTSTRAP_SERVERS", "kafka:9092")
    val topic = sys.env.getOrElse("KAFKA_TOPIC", "device-events")

    val raw = spark.readStream
      .format("kafka")
      .option("kafka.bootstrap.servers", kafkaBootstrap)
      .option("subscribe", topic)
      .option("startingOffsets", "earliest")
      .load()

    val parsed = raw.selectExpr("CAST(value AS STRING) as json_str")
      .select(from_json(col("json_str"), schema).alias("data"))
      .select("data.*")
      .withColumn("ingest_ts", current_timestamp())

    // For demo purposes write to parquet as a stand-in for Delta files
    parsed.writeStream
      .format("parquet")
      .option("path", "/tmp/delta/livepulse")
      .option("checkpointLocation", "/tmp/checkpoints/livepulse")
      .outputMode("append")
      .start()

    spark.streams.awaitAnyTermination()
  }
}

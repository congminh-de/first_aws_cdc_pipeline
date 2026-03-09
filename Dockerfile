FROM quay.io/debezium/connect:2.4


USER root
RUN mkdir -p /kafka/connect/confluentinc-kafka-connect-s3-10.5.1


COPY confluentinc-kafka-connect-s3-10.5.1 /kafka/connect/confluentinc-kafka-connect-s3-10.5.1


USER kafka

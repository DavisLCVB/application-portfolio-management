FROM eclipse-temurin:17-jre-alpine
WORKDIR /app
COPY target/scg-core.jar app.jar
ENTRYPOINT ["java", "-jar", "app.jar"]

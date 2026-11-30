FROM eclipse-temurin:17-jre-alpine
WORKDIR /app
COPY target/catastro-digital.jar app.jar
ENTRYPOINT ["java", "-jar", "app.jar"]

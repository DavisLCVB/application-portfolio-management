FROM eclipse-temurin:17-jre-alpine
WORKDIR /app
COPY target/portal-proveedores-v1.jar app.jar
ENTRYPOINT ["java", "-jar", "app.jar"]

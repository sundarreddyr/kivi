FROM maven:3.9.12-eclipse-temurin-25@sha256:4f82a03a7d6679281952d628131299b1be88d7030a49c6a2b7d2ba2642e44e3e AS build
WORKDIR /src
COPY . .
RUN mvn -B -ntp -Dquarkus.analytics.disabled=true -DskipTests package

FROM eclipse-temurin:25-jre@sha256:daac5882d913911e9e6a8636545b89fa774963a97a2f18f57825d288246ff15a
WORKDIR /app
COPY --from=build /src/app/target/quarkus-app/ ./
ENV KIVI_HTTP_HOST=0.0.0.0
EXPOSE 8080
USER 10001:10001
ENTRYPOINT ["java", "-jar", "quarkus-run.jar"]

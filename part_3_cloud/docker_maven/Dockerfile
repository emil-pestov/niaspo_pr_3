FROM maven:3.9-eclipse-temurin-17-alpine
WORKDIR /app
RUN mvn archetype:generate -DgroupId=com.example -DartifactId=demo \
    -DarchetypeArtifactId=maven-archetype-quickstart -DinteractiveMode=false && \
    cd demo && mvn package
EXPOSE 8080
CMD ["sh", "-c", "while true; do printf 'HTTP/1.1 200 OK\r\n\r\nMaven build succeeded! Artifact: demo-1.0-SNAPSHOT.jar\n' | nc -l -p ${PORT:-8080}; done"]

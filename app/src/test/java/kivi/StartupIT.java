package kivi;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.io.IOException;
import java.net.InetAddress;
import java.net.ServerSocket;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.file.DirectoryStream;
import java.nio.file.Files;
import java.nio.file.Path;
import java.time.Duration;
import java.time.Instant;
import java.util.concurrent.TimeUnit;
import java.util.jar.Attributes;
import java.util.jar.JarFile;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;

class StartupIT {
  @TempDir Path temporaryDirectory;

  @Test
  void packagedApplicationStartsOnLoopbackAndStopsCleanly() throws Exception {
    assertOnlyAppIsRunnable();
    assertStartup("127.0.0.1", 8080, false);
  }

  @Test
  void deploymentCanOptIntoExternalBindingAndPort() throws Exception {
    int port;
    try (ServerSocket socket = new ServerSocket(0, 0, InetAddress.getByName("127.0.0.1"))) {
      port = socket.getLocalPort();
    }
    assertStartup("0.0.0.0", port, true);
  }

  private void assertOnlyAppIsRunnable() throws IOException {
    assertTrue(Files.isRegularFile(Path.of("target/quarkus-app/quarkus-run.jar")));
    for (String module : new String[] {"core", "kitchen", "wardrobe", "shopping", "capture"}) {
      assertFalse(Files.exists(Path.of("..", module, "target", "quarkus-app")), module);
      try (DirectoryStream<Path> jars =
          Files.newDirectoryStream(
              Path.of("target/quarkus-app/lib/main"), "dev.kivi." + module + "-*.jar")) {
        var matches = jars.iterator();
        assertTrue(matches.hasNext(), "Missing composed module: " + module);
        try (JarFile jar = new JarFile(matches.next().toFile())) {
          var manifest = jar.getManifest();
          if (manifest != null) {
            assertNull(manifest.getMainAttributes().getValue(Attributes.Name.MAIN_CLASS), module);
          }
        }
        assertFalse(matches.hasNext(), "Duplicate composed module: " + module);
      }
    }
  }

  private void assertStartup(String host, int port, boolean externalBinding) throws Exception {
    Path log = temporaryDirectory.resolve("startup.log");
    Path executable = Path.of(System.getProperty("java.home"), "bin", "java");
    Path application = Path.of("target/quarkus-app/quarkus-run.jar").toAbsolutePath();
    ProcessBuilder builder =
        new ProcessBuilder(executable.toString(), "-Xmx128m", "-jar", application.toString())
            .directory(temporaryDirectory.toFile())
            .redirectErrorStream(true)
            .redirectOutput(log.toFile());
    for (String key :
        new String[] {"PORT", "KIVI_HTTP_HOST", "QUARKUS_HTTP_HOST", "QUARKUS_HTTP_PORT"}) {
      builder.environment().remove(key);
    }
    if (externalBinding) {
      builder.environment().put("PORT", Integer.toString(port));
      builder.environment().put("KIVI_HTTP_HOST", host);
    }
    Process process = builder.start();
    try {
      awaitListener(process, log, "Listening on: http://" + host + ":" + port);
      try (HttpClient client =
          HttpClient.newBuilder().connectTimeout(Duration.ofSeconds(5)).build()) {
        HttpRequest request =
            HttpRequest.newBuilder(URI.create("http://127.0.0.1:" + port + "/"))
                .timeout(Duration.ofSeconds(5))
                .build();
        HttpResponse<Void> response = client.send(request, HttpResponse.BodyHandlers.discarding());
        assertEquals(404, response.statusCode());
      }
      process.destroy();
      assertTrue(process.waitFor(15, TimeUnit.SECONDS), "Application did not stop gracefully");
      assertTrue(Files.readString(log).contains("stopped in"), Files.readString(log));
    } finally {
      if (process.isAlive()) {
        process.destroyForcibly();
        assertTrue(process.waitFor(10, TimeUnit.SECONDS), "Application process survived cleanup");
      }
    }
  }

  private void awaitListener(Process process, Path log, String listener)
      throws IOException, InterruptedException {
    Instant deadline = Instant.now().plusSeconds(60);
    while (process.isAlive() && Instant.now().isBefore(deadline)) {
      String output = Files.readString(log);
      if (output.contains("Listening on:")) {
        assertTrue(output.contains(listener), output);
        return;
      }
      Thread.sleep(100);
    }
    assertTrue(Files.readString(log).contains(listener), Files.readString(log));
  }
}

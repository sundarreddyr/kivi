/*
 * created_at: 2026-11-16T18:03:35+05:30
 * created_by: Codex / minimal-Quarkus-startup session
 * updated_at: 2026-11-30T08:00:38+05:30
 * updated_by: Codex / modular-monolith-restructure session
 */
package ai.kivi.common;

import io.quarkus.runtime.Quarkus;
import io.quarkus.runtime.annotations.QuarkusMain;

@QuarkusMain
public class KiviApplication {
  public static void main(String... args) {
    Quarkus.run(args);
  }
}

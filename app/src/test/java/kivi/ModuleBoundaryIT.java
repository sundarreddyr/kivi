package kivi;

import static org.junit.jupiter.api.Assertions.assertTrue;

import com.sun.source.tree.CompilationUnitTree;
import com.sun.source.tree.IdentifierTree;
import com.sun.source.tree.ImportTree;
import com.sun.source.tree.MemberReferenceTree;
import com.sun.source.tree.MemberSelectTree;
import com.sun.source.util.JavacTask;
import com.sun.source.util.TreePath;
import com.sun.source.util.TreePathScanner;
import com.sun.source.util.Trees;
import java.io.File;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.Set;
import java.util.regex.Pattern;
import java.util.stream.Stream;
import javax.lang.model.element.Element;
import javax.lang.model.element.PackageElement;
import javax.lang.model.util.Elements;
import javax.tools.Diagnostic;
import javax.tools.DiagnosticCollector;
import javax.tools.JavaFileObject;
import javax.tools.StandardLocation;
import javax.tools.ToolProvider;
import org.junit.jupiter.api.Test;

class ModuleBoundaryIT {
  private static final Path ROOT = Path.of("..").toAbsolutePath().normalize();
  private static final String GROUP = "dev.kivi";
  private static final List<String> DOMAINS =
      List.of("core", "kitchen", "wardrobe", "shopping", "capture");
  private static final List<String> MODULES =
      Stream.concat(DOMAINS.stream(), Stream.of("app")).toList();

  @Test
  void onlyAllowedProjectArtifactsAreReachable() throws IOException {
    List<String> violations = new ArrayList<>();
    checkGraph("kivi", ROOT, Set.of(), violations);
    for (String module : MODULES) {
      Set<String> allowed =
          switch (module) {
            case "core" -> Set.of();
            case "app" -> Set.copyOf(DOMAINS);
            default -> Set.of("core");
          };
      checkGraph(module, ROOT.resolve(module), allowed, violations);
    }
    assertTrue(violations.isEmpty(), () -> String.join("\n", violations));
  }

  private static void checkGraph(
      String consumer, Path directory, Set<String> allowed, List<String> violations)
      throws IOException {
    Path graph = directory.resolve("target/dependency-tree.tgf");
    // TGF lists reachable nodes first, then a '#' separator and the edges.
    List<String> lines = Files.readAllLines(graph);
    int separator = lines.indexOf("#");
    assertTrue(separator > 0, () -> "Missing dependency-tree nodes: " + graph);
    String[] project = coordinates(lines.getFirst(), graph);
    assertTrue(
        GROUP.equals(project[0]) && consumer.equals(project[1]),
        () -> "Unexpected dependency-tree root for " + consumer + ": " + lines.getFirst());
    for (String node : lines.subList(1, separator)) {
      String[] dependency = coordinates(node, graph);
      if (GROUP.equals(dependency[0]) && !allowed.contains(dependency[1])) {
        violations.add(consumer + " -> " + dependency[1] + ": forbidden Maven dependency");
      }
    }
  }

  private static String[] coordinates(String node, Path graph) {
    String[] fields = node.split(" ", 2);
    assertTrue(fields.length == 2, () -> "Invalid dependency-tree node in " + graph + ": " + node);
    String[] gav = fields[1].split(":");
    assertTrue(gav.length >= 4, () -> "Invalid Maven coordinates in " + graph + ": " + node);
    return gav;
  }

  @Test
  void javaSourcesUseOnlyPublishedCrossModuleContracts() throws IOException {
    List<String> violations = new ArrayList<>();
    for (String module : MODULES) {
      checkSources(module, "main", violations);
      checkSources(module, "test", violations);
    }
    assertTrue(violations.isEmpty(), () -> String.join("\n", violations));
  }

  private static void checkSources(String module, String sourceSet, List<String> violations)
      throws IOException {
    Path directory = ROOT.resolve(module).resolve(Path.of("src", sourceSet, "java"));
    if (!Files.isDirectory(directory)) {
      return;
    }
    List<Path> sources;
    try (Stream<Path> files = Files.walk(directory)) {
      sources = files.filter(path -> path.toString().endsWith(".java")).sorted().toList();
    }
    if (sources.isEmpty()) {
      return;
    }
    var compiler = ToolProvider.getSystemJavaCompiler();
    var diagnostics = new DiagnosticCollector<JavaFileObject>();
    try (var files = compiler.getStandardFileManager(diagnostics, null, StandardCharsets.UTF_8)) {
      files.setLocationFromPaths(StandardLocation.CLASS_PATH, classpath(module, sourceSet));
      files.setLocationFromPaths(StandardLocation.SOURCE_PATH, List.of());
      JavacTask task =
          (JavacTask)
              compiler.getTask(
                  null, files, diagnostics, List.of("-proc:none"), null,
                  files.getJavaFileObjectsFromPaths(sources));
      Iterable<? extends CompilationUnitTree> units = task.parse();
      task.analyze();
      // Never treat javac's missing/error symbols as evidence that a reference is allowed.
      for (var diagnostic : diagnostics.getDiagnostics()) {
        if (diagnostic.getKind() == Diagnostic.Kind.ERROR) {
          violations.add(
              module + " " + sourceSet + ": unable to resolve Java sources: " + diagnostic);
        }
      }
      for (CompilationUnitTree unit : units) {
        checkSource(module, sourceSet, unit, Trees.instance(task), task.getElements(), violations);
      }
    }
  }

  private static List<Path> classpath(String module, String sourceSet) throws IOException {
    Path target = ROOT.resolve(module).resolve("target");
    List<Path> paths = new ArrayList<>();
    if (sourceSet.equals("test")) {
      paths.add(target.resolve("test-classes"));
    }
    paths.add(target.resolve("classes"));
    String dependencies = Files.readString(target.resolve("boundary-" + sourceSet + ".classpath"));
    if (!dependencies.isEmpty()) {
      for (String entry : dependencies.split(Pattern.quote(File.pathSeparator))) {
        Path dependency = Path.of(entry);
        assertTrue(
            Files.exists(dependency), () -> module + ": missing classpath entry " + dependency);
        paths.add(dependency);
      }
    }
    return paths;
  }

  private static void checkSource(
      String module,
      String sourceSet,
      CompilationUnitTree unit,
      Trees trees,
      Elements elements,
      List<String> violations) {
    Path path = ROOT.relativize(Path.of(unit.getSourceFile().toUri()));
    String packageName = unit.getPackageName() == null ? "" : unit.getPackageName().toString();
    String ownPackage = "kivi." + module;
    boolean appTest =
        module.equals("app") && sourceSet.equals("test") && packageName.equals("kivi");
    if (!appTest && !packageName.equals(ownPackage) && !packageName.startsWith(ownPackage + ".")) {
      violations.add(
          path + ": " + module + " sources must use package " + ownPackage + " or a subpackage");
    }
    new TreePathScanner<Void, Void>() {
      @Override
      public Void visitImport(ImportTree node, Void unused) {
        if (node.getQualifiedIdentifier() instanceof MemberSelectTree select
            && (node.isStatic() || select.getIdentifier().contentEquals("*"))) {
          // The last component of a static or on-demand import need not name one symbol.
          // Check its type/package qualifier even when none of its members are used.
          TreePath name = new TreePath(getCurrentPath(), select);
          TreePath qualifier = new TreePath(name, select.getExpression());
          reportIfForbidden(name, trees.getElement(qualifier));
          return null;
        }
        return super.visitImport(node, unused);
      }

      @Override
      public Void visitIdentifier(IdentifierTree node, Void unused) {
        checkReference();
        return super.visitIdentifier(node, unused);
      }

      @Override
      public Void visitMemberSelect(MemberSelectTree node, Void unused) {
        return checkReference() ? null : super.visitMemberSelect(node, unused);
      }

      @Override
      public Void visitMemberReference(MemberReferenceTree node, Void unused) {
        return checkReference() ? null : super.visitMemberReference(node, unused);
      }

      private boolean checkReference() {
        TreePath reference = getCurrentPath();
        Element symbol = trees.getElement(reference);
        // Package prefixes of a type reference do not count as separate uses.
        return !(symbol instanceof PackageElement) && reportIfForbidden(reference, symbol);
      }

      private boolean reportIfForbidden(TreePath reference, Element symbol) {
        // Javac also inserts synthetic nodes, e.g. an implicit super() call.
        if (symbol == null
            || trees.getSourcePositions().getEndPosition(unit, reference.getLeaf()) < 0) {
          return false;
        }
        PackageElement owner = elements.getPackageOf(symbol);
        if (owner == null) {
          return false;
        }
        String declaredPackage = owner.getQualifiedName().toString();
        if (!forbiddenPackage(module, declaredPackage)) {
          return false;
        }
        long offset = trees.getSourcePositions().getStartPosition(unit, reference.getLeaf());
        violations.add(
            path + ":" + unit.getLineMap().getLineNumber(offset) + ": " + module
                + " forbidden Java reference to " + reference.getLeaf()
                + " (declared in " + declaredPackage + ")");
        return true;
      }
    }.scan(unit, null);
  }

  private static boolean forbiddenPackage(String consumer, String packageName) {
    for (String provider : MODULES) {
      if (!provider.equals(consumer) && inPackage(packageName, "kivi." + provider)) {
        return !provider.equals("core") || !inPackage(packageName, "kivi.core.api");
      }
    }
    return false;
  }

  private static boolean inPackage(String actual, String prefix) {
    return actual.equals(prefix) || actual.startsWith(prefix + ".");
  }
}

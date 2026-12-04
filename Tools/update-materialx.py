#!/usr/bin/env python3
# brings an upstream materialx release into this package
#
#   Tools/update-materialx.py <upstream materialx checkout or archive>
#
# headers keep upstream's include paths (MaterialXCore/Document.h) so any code written against
# vanilla materialx builds unchanged, the flat names earlier releases of this package used
# (MaterialX/MXCoreDocument.h) remain as one line headers that forward to them

import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TARGET = os.path.join(ROOT, "Sources", "MaterialX")
RESOURCES = os.path.join(ROOT, "Sources", "MXResources")

# the libraries a vanilla openusd build of materialx installs, plus the header only tracer they use
LIBRARIES = [
  "MaterialXCore", "MaterialXFormat", "MaterialXGenShader", "MaterialXGenHw", "MaterialXGenGlsl",
  "MaterialXGenMdl", "MaterialXGenMsl", "MaterialXGenOsl", "MaterialXGenSlang", "MaterialXRender",
  "MaterialXRenderGlsl", "MaterialXRenderHw", "MaterialXRenderMsl", "MaterialXRenderOsl",
  "MaterialXTrace",
]

# bundled third party headers keep short names of their own
EXTERNAL = {
  "MaterialXFormat/External/PugiXML/pugiconfig.hpp": "PugiConfig.hpp",
  "MaterialXFormat/External/PugiXML/pugixml.hpp": "PugiXML.hpp",
  "MaterialXRender/External/Cgltf/cgltf.h": "Cgltf.h",
  "MaterialXRender/External/StbImage/stb_image.h": "StbImage.h",
  "MaterialXRender/External/StbImage/stb_image_write.h": "StbImageWrite.h",
  "MaterialXRender/External/TinyObjLoader/tiny_obj_loader.h": "TinyObjLoader.h",
  "MaterialXRenderGlsl/External/Glad/glad.h": "Glad.h",
  "MaterialXRenderGlsl/External/Glad/khrplatform.h": "KHRPlatform.h",
}

HEADER = (".h", ".hpp", ".inl")
SOURCE = (".cpp", ".c", ".mm", ".m")

# headers only some platforms can compile, guarded in the umbrella header
APPLE_ONLY = ("MXGenMsl", "MXRenderMsl", "MXRenderGlslGLCocoaWrappers", "MXRenderHwWindowCocoaWrappers")

# libraries only some platforms can compile, a mac also builds this package for android so the manifest
# cannot exclude them, android has no metal and none of the x11 or desktop opengl the others draw with
# and ios has no desktop opengl either
GUARDS = {
  "MaterialXRenderMsl": "defined(__APPLE__)",
  "MaterialXRenderGlsl": "!defined(__ANDROID__) && !TARGET_OS_IPHONE",
  "MaterialXRenderHw": "!defined(__ANDROID__)",
}


# the osl renderer starts programs of its own, which an ios app can not do
RUN_COMMAND = """#include <cstdlib>
#include <fstream>

#if defined(__APPLE__)
    #include <TargetConditionals.h>
#endif

MATERIALX_NAMESPACE_BEGIN

namespace
{

// an app can only start other programs on a desktop, anywhere else the render reports an error
int runCommand([[maybe_unused]] const string& command)
{
#if defined(__APPLE__) && TARGET_OS_IPHONE
    return -1;
#else
    return std::system(command.c_str());
#endif
}

} // anonymous namespace
"""


def run_command(text):
  """sends the calls to system through one function that reports an error on ios"""
  text = text.replace("std::system(command.c_str())", "runCommand(command)")
  return text.replace("#include <fstream>\n\nMATERIALX_NAMESPACE_BEGIN\n", RUN_COMMAND, 1)


def guard(text, condition):
  """compiles a whole source to nothing where the condition does not hold"""
  return f"#if {condition}\n\n" + text.rstrip("\n") + "\n\n#endif\n"


def flat_name(path):
  """MaterialXGenGlsl/Nodes/GlslSyntax.h becomes MXGenGlslSyntax.h"""
  if path in EXTERNAL:
    return EXTERNAL[path]
  parts = path.split("/")
  library = parts[0][len("MaterialX"):]
  base = parts[-1]
  # a name that repeats the library's last word drops it, GenShader/ShaderNode.h is MXGenShaderNode.h
  # render glsl kept the repeat when this package was first made, MXRenderGlslGlslProgram.h
  words = re.findall(r"[A-Z][a-z0-9]*", library)
  if library != "RenderGlsl" and words and base.startswith(words[-1]) and (len(base) == len(words[-1]) + 2 or base[len(words[-1])].isupper() or base[len(words[-1]):].startswith(".")):
    base = base[len(words[-1]):]
  return "MX" + library + base


def collect(upstream):
  source = os.path.join(upstream, "source")
  headers, sources = {}, []
  for library in LIBRARIES:
    for folder, _, files in os.walk(os.path.join(source, library)):
      for name in files:
        path = os.path.relpath(os.path.join(folder, name), source)
        if name.endswith(HEADER):
          if "/External/" in path and path not in EXTERNAL:
            sys.exit(f"unknown bundled header {path}, give it a name in EXTERNAL")
          flat = flat_name(path)
          if flat in headers.values():
            sys.exit(f"{path} and another header both become {flat}")
          headers[path] = flat
        elif name.endswith(SOURCE) or "/mdl/" in path:
          sources.append(path)
  return headers, sources


def rewrite(text, here, headers):
  """spells relative includes with their full upstream path, headers no longer sit beside sources"""
  def replace(match):
    path = match.group(3)
    if path in headers:
      return match.group(0)
    candidate = os.path.normpath(os.path.join(here, path))
    if candidate in headers:
      return f"{match.group(1)}<{candidate}>"
    return match.group(0)
  return re.sub(r'(#\s*(?:include|import)\s*)(["<])([^">]+)[">]', replace, text)


def forwarder(path):
  guard = "MATERIALX_FORWARD_" + re.sub(r"\W", "_", path).upper()
  return f"#ifndef {guard}\n#define {guard}\n\n#include <{path}>\n\n#endif\n"


def generated(upstream):
  cmake = open(os.path.join(upstream, "CMakeLists.txt")).read()
  major, minor, build = (re.search(r"set\(MATERIALX_%s_VERSION\s+(\d+)\)" % part, cmake).group(1)
                         for part in ("MAJOR", "MINOR", "BUILD"))
  namespace = f"MaterialX_v{major}_{minor}_{build}"
  text = open(os.path.join(upstream, "source", "MaterialXCore", "Generated.h.in")).read()
  text = (text.replace("@MATERIALX_MAJOR_VERSION@", major)
              .replace("@MATERIALX_MINOR_VERSION@", minor)
              .replace("@MATERIALX_BUILD_VERSION@", build)
              .replace("@MATERIALX_NAMESPACE@", namespace)
              .replace("#cmakedefine MATERIALX_BUILD_SHARED_LIBS", "/* #undef MATERIALX_BUILD_SHARED_LIBS */"))
  return text, f"{major}.{minor}.{build}"


def umbrella(headers):
  lines = ["#ifndef __MATERIALX_H__", "#define __MATERIALX_H__", ""]
  for path, flat in sorted(headers.items(), key=lambda item: item[1]):
    if path.endswith(".inl") or "/External/" in path or "Perfetto" in path:
      continue
    include = f"#include <{path}>"
    if flat.startswith(APPLE_ONLY):
      include = f"#if defined(__APPLE__)\n{include}\n#endif"
    elif path.split("/")[0] in GUARDS:
      include = f"#if {GUARDS[path.split('/')[0]]}\n{include}\n#endif"
    lines.append(include)
  lines += ["", "#endif  // __MATERIALX_H__", ""]
  return "\n".join(lines)


def main():
  upstream = os.path.abspath(sys.argv[1])
  headers, sources = collect(upstream)

  include = os.path.join(TARGET, "include")
  shutil.rmtree(include, ignore_errors=True)
  os.makedirs(os.path.join(include, "MaterialX"))
  source_root = os.path.join(TARGET, "source")
  for library in LIBRARIES + ["MaterialXGraphEditor"]:
    shutil.rmtree(os.path.join(source_root, library), ignore_errors=True)

  for path, flat in headers.items():
    text = open(os.path.join(upstream, "source", path), errors="surrogateescape").read()
    destination = os.path.join(include, path)
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    with open(destination, "w", errors="surrogateescape") as f:
      f.write(rewrite(text, os.path.dirname(path), headers))
    with open(os.path.join(include, "MaterialX", flat), "w") as f:
      f.write(forwarder(path))

  for path in sources:
    destination = os.path.join(source_root, path)
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    if path.endswith(SOURCE):
      text = open(os.path.join(upstream, "source", path), errors="surrogateescape").read()
      with open(destination, "w", errors="surrogateescape") as f:
        f.write(rewrite(text, os.path.dirname(path), headers))
    else:
      shutil.copy2(os.path.join(upstream, "source", path), destination)

  text, version = generated(upstream)
  with open(os.path.join(include, "MaterialXCore", "Generated.h"), "w") as f:
    f.write(text)
  with open(os.path.join(include, "MaterialX", "MXCoreGenerated.h"), "w") as f:
    f.write(forwarder("MaterialXCore/Generated.h"))
  headers["MaterialXCore/Generated.h"] = "MXCoreGenerated.h"
  with open(os.path.join(include, "MaterialX", "MaterialX.h"), "w") as f:
    f.write(umbrella(headers))
  # one module over every library folder, swiftpm only infers one for a single header folder
  with open(os.path.join(include, "module.modulemap"), "w") as f:
    f.write('module MaterialX {\n  umbrella header "MaterialX/MaterialX.h"\n  export *\n}\n')

  # the data library and the sample resources ship as package resources
  shutil.rmtree(os.path.join(RESOURCES, "libraries"), ignore_errors=True)
  shutil.copytree(os.path.join(upstream, "libraries"), os.path.join(RESOURCES, "libraries"))
  for folder in ("Geometry", "Images", "Lights", "Materials"):
    destination = os.path.join(RESOURCES, "Resources", folder)
    shutil.rmtree(destination, ignore_errors=True)
    shutil.copytree(os.path.join(upstream, "resources", folder), destination)

  # swiftpm builds objective-c with arc, upstream's metal renderer is written without it
  arcify = os.environ.get("ARCIFY") or shutil.which("arcify")
  if not arcify:
    sys.exit("arcify is needed, https://github.com/furbytm/arcify or set ARCIFY to its path")
  for library in ("MaterialXRenderMsl", "MaterialXRenderHw", "MaterialXRenderGlsl"):
    for folder in (os.path.join(source_root, library), os.path.join(include, library)):
      subprocess.run([arcify, folder], check=True, stdout=subprocess.DEVNULL)

  # the cocoa wrappers hand objects to c as void*, which needs ownership arcify cannot infer,
  # so they come from Tools/arc instead, check them against upstream's when it changes them
  overlay = os.path.join(ROOT, "Tools", "arc")
  for folder, _, files in os.walk(overlay):
    for name in files:
      path = os.path.relpath(os.path.join(folder, name), overlay)
      shutil.copy2(os.path.join(overlay, path), os.path.join(source_root, path))

  renderer = os.path.join(source_root, "MaterialXRenderOsl", "OslRenderer.cpp")
  text = open(renderer).read()
  with open(renderer, "w") as f:
    f.write(run_command(text))

  for library, condition in GUARDS.items():
    for folder, _, files in os.walk(os.path.join(source_root, library)):
      for name in files:
        if name.endswith(SOURCE):
          path = os.path.join(folder, name)
          text = open(path, errors="surrogateescape").read()
          with open(path, "w", errors="surrogateescape") as f:
            f.write(guard(text, condition))

  for name in ("CHANGELOG.md", "LICENSE", "README.md", "THIRD-PARTY.md", "SECURITY.md",
               "CONTRIBUTING.md", "GOVERNANCE.md"):
    if os.path.exists(os.path.join(upstream, name)):
      shutil.copy2(os.path.join(upstream, name), os.path.join(TARGET, name))

  print(f"materialx {version}: {len(headers)} headers, {len([s for s in sources if s.endswith(SOURCE)])} sources")


if __name__ == "__main__":
  main()

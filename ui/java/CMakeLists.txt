cmake_minimum_required(VERSION 3.20...3.27)

project(chat)

find_package(Java COMPONENTS Development)
include(UseJava)

file(GLOB_RECURSE sources CONFIGURE_DEPENDS "*.java")
scapix_get_java_sources(chatlib_sources chatlib PROGUARD_RULES chatlib_proguard_rules)

add_jar(chat
  SOURCES
    ${sources}
    ${chatlib_sources}
  RESOURCES NAMESPACE "META-INF/proguard"
    ${chatlib_proguard_rules}
  MANIFEST
    ${CMAKE_CURRENT_SOURCE_DIR}/MANIFEST.MF
)

add_dependencies(chat chatlib)

add_custom_target(run ALL
  COMMAND ${Java_JAVA_EXECUTABLE} -Djava.library.path=$<TARGET_FILE_DIR:chatlib> -jar $<TARGET_PROPERTY:chat,JAR_FILE>
  VERBATIM
)

add_dependencies(run chat)

cmake_minimum_required(VERSION 3.20...3.27)

project(chat)

find_package(Java COMPONENTS Development)
include(UseJava)

scapix_fix_sources(chatlib)

file(GLOB_RECURSE sources CONFIGURE_DEPENDS "*.java")
get_target_property(generated_sources chatlib INTERFACE_SOURCES)
get_target_property(scapix_jni_sources scapix::jni SCAPIX_JNI_JAVA_SOURCES)
get_target_property(scapix_jni_proguard_rules scapix::jni SCAPIX_JNI_PROGUARD_RULES)

add_jar(chat
  SOURCES
    ${sources}
    ${generated_sources}
    ${scapix_jni_sources}
  RESOURCES NAMESPACE "META-INF/proguard"
    ${scapix_jni_proguard_rules}
  MANIFEST
    ${CMAKE_CURRENT_SOURCE_DIR}/MANIFEST.MF
)

add_dependencies(chat chatlib)

add_custom_target(run ALL
  COMMAND ${Java_JAVA_EXECUTABLE} -Djava.library.path=$<TARGET_FILE_DIR:chatlib> -jar $<TARGET_PROPERTY:chat,JAR_FILE>
  VERBATIM
)

add_dependencies(run chat)

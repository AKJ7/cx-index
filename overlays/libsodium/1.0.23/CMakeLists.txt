# Upstream has only Autotools. This builds the portable C code, as its build for Visual Studio does.
cmake_minimum_required(VERSION 3.16)
project(libsodium LANGUAGES C)
find_package(Threads REQUIRED)
file(GLOB_RECURSE sources CONFIGURE_DEPENDS "${CMAKE_CURRENT_SOURCE_DIR}/src/libsodium/*.c")
configure_file(builds/msvc/version.h "${CMAKE_CURRENT_BINARY_DIR}/include/sodium/version.h" COPYONLY)
add_library(libsodium STATIC ${sources})
add_library(libsodium::libsodium ALIAS libsodium)
target_include_directories(libsodium PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/src/libsodium/include" PRIVATE "${CMAKE_CURRENT_SOURCE_DIR}/src/libsodium/include/sodium")
target_compile_definitions(libsodium PUBLIC SODIUM_STATIC)
target_link_libraries(libsodium PUBLIC Threads::Threads $<$<PLATFORM_ID:Windows>:advapi32>)
target_include_directories(libsodium PUBLIC "${CMAKE_CURRENT_BINARY_DIR}/include" "${CMAKE_CURRENT_SOURCE_DIR}/src/libsodium/include/sodium"
    PRIVATE "${CMAKE_CURRENT_BINARY_DIR}/include/sodium")

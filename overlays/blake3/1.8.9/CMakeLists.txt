# Upstream's CMake project is in a subdirectory, and its C target can't be linked by a project that is only C++. This builds the
# portable code, without the SIMD variants.
cmake_minimum_required(VERSION 3.16)
project(blake3 LANGUAGES C)
add_library(blake3 STATIC c/blake3.c c/blake3_dispatch.c c/blake3_portable.c)
add_library(BLAKE3::blake3 ALIAS blake3)
target_include_directories(blake3 PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/c")
target_compile_definitions(blake3 PRIVATE BLAKE3_NO_SSE2 BLAKE3_NO_SSE41 BLAKE3_NO_AVX2 BLAKE3_NO_AVX512 BLAKE3_USE_NEON=0)

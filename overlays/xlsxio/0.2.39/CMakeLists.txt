# Upstream's CMake looks for its dependencies with find_package, which finds the system's instead of the index's.
cmake_minimum_required(VERSION 3.16)
project(xlsxio LANGUAGES C)
find_package(Threads REQUIRED)
add_library(xlsxio STATIC lib/xlsxio_read.c lib/xlsxio_read_sharedstrings.c lib/xlsxio_write.c)
add_library(xlsxio::xlsxio ALIAS xlsxio)
target_include_directories(xlsxio PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/include")
target_compile_definitions(xlsxio PUBLIC BUILD_XLSXIO_STATIC PRIVATE USE_LIBZIP)
target_link_libraries(xlsxio PUBLIC libzip::zip expat Threads::Threads)

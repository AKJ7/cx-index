# Upstream's own CMake looks for zlib with find_package, which finds the system's instead of the index's.
# This builds the portable C code with upstream's standard settings, without the SIMD variants.
cmake_minimum_required(VERSION 3.16)
project(libpng LANGUAGES C)
configure_file(scripts/pnglibconf.h.prebuilt "${CMAKE_CURRENT_BINARY_DIR}/pnglibconf.h" COPYONLY)
add_library(png STATIC png.c pngerror.c pngget.c pngmem.c pngpread.c pngread.c pngrio.c pngrtran.c pngrutil.c
    pngset.c pngtrans.c pngwio.c pngwrite.c pngwtran.c pngwutil.c)
add_library(PNG::PNG ALIAS png)
target_include_directories(png PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}" "${CMAKE_CURRENT_BINARY_DIR}")
target_compile_definitions(png PRIVATE PNG_ARM_NEON_OPT=0 PNG_INTEL_SSE_OPT=0 PNG_MIPS_MSA_OPT=0 PNG_MIPS_MMI_OPT=0
    PNG_POWERPC_VSX_OPT=0 PNG_LOONGARCH_LSX_OPT=0 PNG_RISCV_RVV_OPT=0)
target_link_libraries(png PUBLIC ZLIB::ZLIB)
if(UNIX)
    target_link_libraries(png PUBLIC m)
endif()

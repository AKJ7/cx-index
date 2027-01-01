# Upstream has only Makefiles. The programs lua and luac are left out.
cmake_minimum_required(VERSION 3.16)
project(lua LANGUAGES C)
add_library(lua STATIC 
    src/lapi.c src/lauxlib.c src/lbaselib.c src/lcode.c src/lcorolib.c src/lctype.c src/ldblib.c src/ldebug.c src/ldo.c
    src/ldump.c src/lfunc.c src/lgc.c src/linit.c src/liolib.c src/llex.c src/lmathlib.c src/lmem.c src/loadlib.c
    src/lobject.c src/lopcodes.c src/loslib.c src/lparser.c src/lstate.c src/lstring.c src/lstrlib.c src/ltable.c src/ltablib.c
    src/ltm.c src/lundump.c src/lutf8lib.c src/lvm.c src/lzio.c)
add_library(lua::lua ALIAS lua)
target_include_directories(lua PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/src")
if(APPLE)
    target_compile_definitions(lua PUBLIC LUA_USE_MACOSX)
elseif(UNIX)
    target_compile_definitions(lua PUBLIC LUA_USE_LINUX)
    target_link_libraries(lua PUBLIC m ${CMAKE_DL_LIBS})
endif()

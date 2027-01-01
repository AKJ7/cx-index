# Upstream's CMake looks for its dependencies with find_package, which finds the system's instead of the index's.
cmake_minimum_required(VERSION 3.16)
project(restclient-cpp LANGUAGES CXX)
file(WRITE "${CMAKE_CURRENT_BINARY_DIR}/include/restclient-cpp/version.h" "#define RESTCLIENT_VERSION \"0.5.3\"\n")
add_library(restclient-cpp STATIC source/connection.cc source/helpers.cc source/restclient.cc)
add_library(restclient-cpp::restclient-cpp ALIAS restclient-cpp)
target_include_directories(restclient-cpp PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/include" "${CMAKE_CURRENT_BINARY_DIR}/include")
target_compile_features(restclient-cpp PUBLIC cxx_std_11)
target_link_libraries(restclient-cpp PUBLIC CURL::libcurl)

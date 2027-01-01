# The index's zlib is part of the same build: CMake's search would find only an installed one.
set(ZLIB_FOUND TRUE)
set(ZLIB_LIBRARIES ZLIB::ZLIB)

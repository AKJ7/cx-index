# The index's zeromq is part of the same build: upstream's search would find only an installed one.
set(LIBZMQ_FOUND TRUE)
set(LIBZMQ_INCLUDE_DIRS "$<TARGET_PROPERTY:libzmq-static,INTERFACE_INCLUDE_DIRECTORIES>")
set(LIBZMQ_LIBRARIES libzmq-static)

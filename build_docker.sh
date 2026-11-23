#!/bin/sh
app="docker.test"
docker rm -f ${app} 2>/dev/null || true
never collides
docker build -t ${app} .
docker run -p 56733:8000 -d \
    --name=${app} \
    -v $PWD:/flask_app ${app}

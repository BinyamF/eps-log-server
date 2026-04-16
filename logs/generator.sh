#!/bin/bash
while true
do
  echo "EVENT $(date) | status=INFO | message=Hello from remote server" >> app.log
  sleep 10
done

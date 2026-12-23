#!/bin/bash
cd "$(dirname "$0")"; (python3 stalker.py; python3 fieldtech.py; python3 howitzer.py --all) > /tmp/mil1.log 2>&1 & (python3 strider.py; python3 siege.py defender; python3 siege.py elite) > /tmp/mil2.log 2>&1 & wait; echo done > /tmp/mil.done

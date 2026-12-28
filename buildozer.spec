name: Build Ping Monitor APK

on:
  workflow_dispatch:
  push:
    branches: [ "main" ]

permissions:
  contents: read

jobs:
  build:
    runs-on: ubuntu-22.04

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.10"

      - name: Set up JDK 17
        uses: actions/setup-java@v4
        with:
          distribution: "temurin"
          java-version: "17"

      - name: Install system dependencies
        run: |
          sudo apt-get update
          sudo apt-get install -y \
            git zip unzip openjdk-17-jdk autoconf libtool pkg-config \
            zlib1g-dev libncurses5-dev libncursesw5-dev libtinfo5 cmake \
            libffi-dev libssl-dev automake make gcc g++

      - name: Cache Buildozer & Android SDK/NDK
        uses: actions/cache@v4
        with:
          path: |
            ~/.buildozer
            ~/.gradle
          key: buildozer-cache-${{ runner.os }}-ubuntu22-java17-v1
          restore-keys: |
            buildozer-cache-${{ runner.os }}-ubuntu22-java17-
            buildozer-cache-${{ runner.os }}-

      - name: Install Buildozer & Cython
        run: |
          python -m pip install --upgrade pip wheel setuptools
          pip install --upgrade buildozer==1.5.0 cython==0.29.36

      - name: Build Android APK (save full log)
        id: buildozer_step
        run: |
          set -o pipefail
          buildozer -v android debug 2>&1 | tee build_full.log

      - name: Extract failure tail if build failed
        if: failure() && steps.buildozer_step.outcome == 'failure'
        run: |
          tail -n 120 build_full.log > fail_tail.log || true
          echo "=== LAST 60 LINES ==="
          tail -n 60 build_full.log || true

      - name: Upload APK artifact
        if: success()
        uses: actions/upload-artifact@v4
        with:
          name: ping-monitor-apk
          path: bin/*.apk
          if-no-files-found: ignore

      - name: Upload logs on failure
        if: failure()
        uses: actions/upload-artifact@v4
        with:
          name: build-failure-logs
          path: |
            build_full.log
            fail_tail.log
            .buildozer/logs/*.txt
          if-no-files-found: ignore

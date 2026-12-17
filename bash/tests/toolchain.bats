#!/usr/bin/env bats

@test "Bash 5 or newer is available" {
  [ "${BASH_VERSINFO[0]}" -ge 5 ]
}

@test "ShellCheck and shfmt are available" {
  command -v shellcheck
  command -v shfmt
}

@test "diagnostic and editing tools are available" {
  command -v git
  command -v curl
  command -v nano
}

@test "user files are writable without root privileges" {
  [ "$(id -u)" -ne 0 ]
  [ -w "${BATS_TEST_DIRNAME}/../scripts" ]
  [ -w /lab-data ]
}

#!/bin/sh
# Daruma DBS · opt-in mixed C and GNU Fortran builds (ODTS #164).
# SPDX-License-Identifier: Apache-2.0
set -eu

if [ "$#" -eq 1 ]; then
    case "$1" in
        -h|--help)
            echo "usage: $0 [-c] <specfile>"
            echo "Run dbs build with GNU Fortran statement buffering on standard streams."
            exit 0 ;;
    esac
fi

# Match libgfortran's first-character boolean syntax. Refuse conflicting
# choices instead of changing an explicit policy inherited from the caller.
case "${GFORTRAN_UNBUFFERED_ALL:-}" in
    ''|[0nN]*) ;;
    *) echo "Mixed I/O profile conflicts with GFORTRAN_UNBUFFERED_ALL." >&2
       exit 2 ;;
esac
case "${GFORTRAN_UNBUFFERED_PRECONNECTED:-}" in
    ''|[1yY]*) ;;
    *) echo "Mixed I/O profile conflicts with GFORTRAN_UNBUFFERED_PRECONNECTED." >&2
       exit 2 ;;
esac

export GFORTRAN_UNBUFFERED_PRECONNECTED=y
echo "DBS mixed I/O profile enabled (GFORTRAN_UNBUFFERED_PRECONNECTED=y)." >&2
exec /usr/local/bin/dbs build "$@"

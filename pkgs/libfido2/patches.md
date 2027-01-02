<p align="right"><a href="README.md">Package README ↑</a></p>

# Patch and packaging notes — libfido2

[Work task #565](https://github.com/Nijida-Studio/Daruma-Project/issues/565)

## Source patches

None.

## Daruma packaging and test harness

Select upstream Darwin IOKit/CoreFoundation HID backend with native libcbor, OpenSSL and zlib. Native hardware-specific setup is not attempted. Both library variants, tools, examples, manual pages and original regression tests are enabled. Upstream optional fuzz instrumentation is not enabled. The complete generated HTML manual tree moves under the canonical Daruma documentation directory. Manual-page aliases are packaged explicitly.

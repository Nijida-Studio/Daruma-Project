<p align="right"><a href="README.md">Package README ↑</a></p>

# Known errors and acceptance limits — ruby-asciidoctor 2.0.26-5

[Work task #482](https://github.com/Nijida-Studio/Daruma-Project/issues/482)

## Verification summary

2027-01-01. Exact original source comparison showed only the Minitest and Rake development requirements changed. Both patch checksums, both pinned original source checksums and all five unsigned source RPM digests verified. Offline isolated Bundler lock and activation of native Rake 13.4.2 verified. The regular `rpmbuild -ba` correctly stopped before build/test on 11 missing original test-provider names, exit 11. No original Asciidoctor regression assertions executed in this preparation.

## Known errors

Original Rake 12.3.3 failed its own unchanged suite on Ruby 4.1. Native bundled Rake 13.4.2 passed all 602 of its own original tests. Upstream Asciidoctor's subsequent Rake requirement `~>13.3.0` excludes 13.4.2, hence the documented narrow Daruma test-only range extension. No new runtime error established.

## Acceptance and limitations

### Local migration

No signed or installed binary RPM. Previous R3 supplemental staged native CLI/manpage and locales results remain historical. R5 only prepares the regression test harness; actual native Rake activation is verified in isolation, not yet within the complete Asciidoctor test bundle.

### Clean-guest acceptance

Pending [#397](https://github.com/Nijida-Studio/Daruma-Project/issues/397), [#444](https://github.com/Nijida-Studio/Daruma-Project/issues/444). The complete original `rake test:all` still needs the exact remaining providers: asciimath, coderay, concurrent-ruby, cucumber, erubi, haml, nokogiri, open-uri-cached, rouge, slim and tilt. All original assertions and test targets retained.

### Other limitations

No public release. The original published gem (runtime and language assets) remains unchanged. A source-only preparation is not test or installation acceptance.

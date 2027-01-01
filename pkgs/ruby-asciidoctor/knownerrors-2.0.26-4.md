<p align="right"><a href="README.md">Package README ↑</a></p>

# Known errors and acceptance limits — ruby-asciidoctor 2.0.26-4

[Work task #446](https://github.com/Nijida-Studio/Daruma-Project/issues/446)

## Verification summary

2027-01-01. The [upstream Minitest dependency backport](patches.md#minitest-526-compatibility-release-4) modifies exactly one development dependency and changes the matching RPM BuildRequires. Both original source archives and backport checksum were verified, patch applied with fuzz zero and no offset during actual RPM preparation, and the complete source-tree comparison showed exactly one changed line. An unsigned source-only RPM was generated; all five RPM6 digest checks passed. The ordinary `rpmbuild -ba` returned exit 11 on 14 missing test providers before any build or original test assertion. **No complete original regression-suite pass count is established.**

## Known errors

Minitest 5.22.x requires Ruby <4.0 and cannot resolve on Daruma Ruby 4.1. The upstream dependency change permits Minitest 5.26.2, not yet packaged or tested on this host. No upstream runtime error established. Prior release 3 stage verification remains historical; runtime gem, locale files and manifest are unchanged.

## Acceptance and limitations

### Local migration

No accepted, signed or installed binary package. Fresh runtime/locale staging and installation were not repeated for this test-dependency-only backport; [release 3](knownerrors-2.0.26-3.md) results remain valid historical evidence, not release 4 acceptance.

### Clean-guest acceptance

Pending [#397](https://github.com/Nijida-Studio/Daruma-Project/issues/397). All original regression tests, including `rake test:all`, and all other original test dependency ranges are retained. The candidate must be verified with the actual native compatible provider set; no test/requirement has been bypassed for an accepted build.

### Other limitations

The published original gem and runtime data remain unchanged. No full build or public release claimed.

# Known errors: ptyprocess 0.7.0-1

## Build and test

- **UB: obsolete upstream unittest API in test collection.** Python 3.13 removed
  `unittest.makeSuite`. The unmodified 0.7.0 suite aborts collection on Python
  3.15.3. Apply the official upstream backport
  [a44312974bd9084aa568d2e18ce5b2a7e0e45983](https://github.com/pexpect/ptyprocess/commit/a44312974bd9084aa568d2e18ce5b2a7e0e45983),
  which removes only an unused test-suite declaration. No test method,
  expectation or package runtime source is changed. The complete original
  suite remains the acceptance criterion.

- **Unresolved test stall (classification pending).** The complete native
  Python 3.15.3 test run discovers all 14 original tests after the upstream
  harness correction. Seven pass; the run stops making progress during the
  eighth test and is explicitly terminated after more than three minutes
  without progress. No complete result or confirmed runtime defect is claimed.
  The full suite remains a release blocker; no binary has been accepted.

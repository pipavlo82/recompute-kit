# Suggested clarification (not applied)

Replace claims that the substitution control proves a checker compares/enforces an identifier with:

“PINNED establishes that a declared running checker is sensitive to substitution of this exact hex value, after a passing baseline and repinning the declared vectors digest. It does not establish field-level enforcement, intended assertion execution, or the cause of a checker failure.”

For an unpinned value say “the substitution control did not establish sensitivity”, rather than “it is not compared”. Qualify the earlier exploratory five-hash count with exact inputs and the tested commit. Do not rewrite historical observations.

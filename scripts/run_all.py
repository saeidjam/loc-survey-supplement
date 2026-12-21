import sys

import check_search_and_corpus
import check_taxonomy
import derive_case_codes
import interrater
import reproduce_numbers
import test_coding_rules

if __name__ == "__main__":
    sys.argv = sys.argv[:1]
    results = [m.main() for m in (reproduce_numbers, derive_case_codes, test_coding_rules,
                                   check_taxonomy, check_search_and_corpus, interrater)]
    print("\nOVERALL:", "ALL CHECKS PASSED" if not any(results) else "SOME CHECKS FAILED")
    sys.exit(1 if any(results) else 0)

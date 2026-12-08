from archive_courier import experiments, fixtures

change = experiments.experiment_replace_box(fixtures.demo_order())
assert change["boxes_before"] == 1 and change["boxes_after"] == 2
assert change["content_unchanged"]
assert change["before_options_indistinguishable"]
assert change["after_options_indistinguishable"]
print("A legitimate split preserves every recovered page and the carrier's view across valid variants.")

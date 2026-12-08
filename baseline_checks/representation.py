from archive_courier import experiments, fixtures

change = experiments.experiment_remap_commitment(fixtures.demo_order())
assert change["commitment_changed"]
assert change["restore_is_identity"] and change["respell_is_identity"]
assert change["pages_after"] == change["pages_before"]
print("A legitimate codebook change alters the packing commitment while preserving the recovered wording.")

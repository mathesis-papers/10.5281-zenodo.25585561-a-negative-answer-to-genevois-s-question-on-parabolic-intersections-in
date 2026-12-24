A negative answer to Genevois's question on parabolic intersections in quandle products

Haobo Ma and Wenlin Zhang. CC BY 4.0.

Run tectonic note.tex with Tectonic 0.17.0, or run pdflatex note.tex twice
with Latin Modern and the AMS, booktabs, array, geometry, hyperref and xurl
packages. The bibliography is included. For reproducible Tectonic dates
set SOURCE_DATE_EPOCH=1797724800.

The written proofs cover the criterion for arbitrary intersections of lamp
parabolics, the orbit classification, the realization of subgroups, the
two-factor criterion, the intersections in both examples and the gated projections.
The linked Lean theorem negates the universal claim via the upper image in
the order-64 example.

Run python3 verify.py with Python 3.8 or later. The two finite checks use
pairs (lower, upper). The lower entry is a residue modulo 16 in the first
example and a two-bit lamp state in the second. Each check tests the group
laws, enumerates parabolics and checks the specified intersection and gates.
The second also compares every pair of parabolics. The expected output
is in finite-check.txt.

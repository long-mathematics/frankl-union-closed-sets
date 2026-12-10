# Frankl verification files

These files accompany [the mathematical note](frankl_restrictions.md). The small overlap proof is separate from the audit of the 13- and 14-point archives. Python 3.10 or later is required. Use ordinary integer assertions, without optimization. From this folder run

```sh
python3 -IB overlap.py
python3 -IB crosscheck.py
python3 -IB independent_rho.py
```

The first command regenerates the local certificates and checks both versions of the overlap result. The second independently checks the bounds on the weighted avoiding family. The third checks the small frequency inputs to the avoidance argument. All three use only the standard library.

## Replaying the external material

Obtain the original archives [13](https://github.com/Asaka-Astronage/frankl-union-closed/blob/f6c5304624a72fa9197aeb635c99405a8d496ed9/frankl-13-publication.zip) and [14](https://github.com/Asaka-Astronage/frankl-union-closed/blob/f6c5304624a72fa9197aeb635c99405a8d496ed9/frankl-14-publication.zip) at the linked revision. They are not redistributed here. Keep their filenames and put them together in a directory named `archives`. Check the hashes, then extract into fresh directories.

```sh
(cd archives && sha256sum -c ../archives.sha256)
unzip -q archives/frankl-13-publication.zip -d 13
unzip -q archives/frankl-14-publication.zip -d 14
python3 -IB replay.py 13/frankl-13 14
python3 -IB audit_avoid_four_14_15.py 14/*夜*/14点/avoid-four14.zip
```

The last command requires NumPy. These two programs only read data from the original archives. See [the detailed scope](replay_notes.md) of the first program. The second program checks the arithmetic and the interpretation of the exported rows under the mathematical assumptions in the note and the upstream avoidance documentation. It also checks a transfer to twelve exterior coordinates. Both programs were developed after inspecting the archived formats and checks. They are separate implementations, not blind replications or proof-assistant certificates.

### Original package checks

The commands below **execute third-party Python code**. Review it first. Use a disposable working directory and the hash-pinned inputs. The alternate 14-point checker runs the individual audit steps logged in `census.log`, `min5.log`, `bounds.log`, `triples.log`, `pure.log`, `minimum4.log` and `final.log`. Those steps were run separately for parallelism.

```bash
set -euo pipefail
(cd 13/frankl-13 && python3 -IB independent/referee_check.py && python3 -IB 13元*/certify13.py)
(cd 14/*夜*/14点 && python3 -IB audit_fourteen.py)
outside=(14/*外側*)
test "${#outside[@]}" = 1
cp -R 13/frankl-13/13元* "${outside[0]}/"
(
  cd "${outside[0]}"/14点*
  for k in 4 5 6
  do
    cap=114
    if [[ "$k" == 6 ]]; then cap=0; fi
    python3 -IB verify.py 14 "$k" "$cap" "n14_k${k}_m${cap}.json.gz"
  done
)
unzip -q 14/*3時間*.zip -d earlier
(
  cd earlier
  python3 -B verify_all.py
  python3 -B frequency/check_catalogs.py
  python3 -B frequency/reproduce.py --max-cap 13 --logs-only
)
```

The copy supplies a missing sibling module used by the upstream size-limited verifier. The alternate audit and the new data-only programs do not require this copy. No archived certificate was edited. The final command compares saved census logs. The original costly lattice generations were not repeated. They pertain to the broader older triple result. The 14-point manuscript uses a dedicated avoidance certificate and the small four-set branch. Our overlap proof uses none of these external checks.

## Reading the logs

- `overlap.log` gives the four local minima by cube count and purity, plus the plain and refined bounds by parity. The minimum slack is the smallest integer contradiction in the enumeration, not a bound on a real-valued optimization tolerance.
- `replay.log`, `rho.log` and `avoidance.log` are the new data-only runs. Their assumptions and the prior literature are in the accompanying notes.
- The remaining logs are from the archived checkers. The 13-point referee accepts some leaves with a recomputed positive margin different from the stored one. Both the positivity test and the separate replay of the linear cases passed. The 14-point alternate arithmetic checks matched all reported linear margins.
- Timings and internal ordering may vary. `SHA256SUMS` covers the distributed files other than itself.

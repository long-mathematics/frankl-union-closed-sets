# Independent checks of the marked-profile calculation

For every partition used at 17 and 18 points, `check_orbits.py` compares the program's rank counts with the coefficients of the product of the block polynomials. A star on $k$ points contributes $1+x(1+x)^{k-1}$. The check ensures that each orbit meeting the marked sets consists entirely of marked sets. At 4 through 10 points it also enumerates the filters directly as bit masks, checks each individual orbit multiplicity, and reconstructs the maximal filter avoiding each point. Run `python check_orbits.py` in an environment with the model's Python dependencies.

The second solver check uses the 17-point, 137-member, zero-triple case with two 2-point stars and 13 singletons, index 290 in the model's partition order. Gurobi found the first two relaxation stages feasible. The final stage had 1,481 variables and 8,357 rows. Gurobi and IBM ILOG CPLEX 22.2.0.0 both returned infeasible. This comparison concerns a single floating-point linear program. The combinatorial checks above apply to all 293 shapes on 17 points and all 381 shapes on 18 points.

To repeat the final-stage comparison, run the first command in a Gurobi Python environment and the second in a CPLEX Python environment. Both solves use one thread.

```sh
python replay_leaf.py export leaf.mps
python replay_leaf.py replay leaf.mps
```

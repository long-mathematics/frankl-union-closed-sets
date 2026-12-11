# Entropy from the exact number of preimages of small unions

Let $X,X'$ be independent and uniform on the $L$ residual rows and let $Z=X\cup X'$. For each possible output $U$ put $w(U)=|\{(A,B)\in\mathcal R^2:A\cup B=U\}|$. Then $H(Z)=2\log L-L^{-2}\sum_U w(U)\log w(U)$. Aggregating equal-rank outputs uses convexity and can lose information when individual union multiplicities differ.

In the triple-free applications here all marks have rank at least eight and all residual members have rank at least four. For a member $U$ of rank at most six, every nonempty selected subset of $U$ is residual. A four-point output has one ordered preimage. For a five- or six-point output let $f_4,f_5$ count its **proper** selected subsets of those ranks. Write $y_{44},y_{55}$ for the ordered proper same-rank pairs with union $U$ and $y_{45}$ for the number with the four-set first and five-set second. Then
$$
w(U)=1+2(f_4+f_5)+y_{44}+2y_{45}+y_{55}.
$$
The first term is $(U,U)$. The next term counts pairs with exactly one copy of $U$. All remaining preimages are pairs of proper subsets. At rank five, $f_5=0$ and $w=1+f_4(f_4+1)$. The existing local profile variables count how many outputs realize each tuple. Its contribution to the normalized entropy expression is exactly $w\log(w/L)/L^2$ times that profile count, a linear term. For larger outputs the model retains the existing rank-wise relative entropy cones. A true family realizes both encodings, including the equality between the sum of $w$ over a rank and the rank-pair variables for that output.

A direct labelled enumeration checks every allowed choice of four-sets and five-sets in each output, enforces the local caps and closure, and counts ordered pairs explicitly. It recovers all 5 triple-free profiles on five points (31 labelled configurations) and 181 on six points (73,878 labelled configurations). [Independent check](check_outputs.py) · [Linear weights and equations](output_entropy.py) · [Local profiles](../sixteen149/one-triple/output_profiles.py)

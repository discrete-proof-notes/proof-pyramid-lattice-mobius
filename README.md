# A linear-time bottom Möbius function for the pyramid lattice

[Original question / 原题](https://www.mat.univie.ac.at/~slc/wpapers/s89baril.pdf)

For the Dyck path order of Baril, Kirgizov and Naima, write μ(P)=μ((UD)^n,P). If P is a concatenation of r paths of the form U^k D^k, each starting at height zero, then μ(P)=(−1)^(n−r). For every other P, μ(P)=0. Testing whether each component between returns consists of a single ascent followed by a descent, and counting components, takes O(n) time and O(1) auxiliary space. This answers Question 5 as printed in §6. [Original paper, §6](https://www.mat.univie.ac.at/~slc/wpapers/s89baril.pdf#page=16)

Number up-steps in their left-to-right order 1,…,n. A cover moves one D from immediately before a pyramid U^k D^k to immediately after it. Consecutive up-steps that are adjacent stay adjacent in an upward move, since the D is inserted after a D. Each move weakly raises the path at every horizontal position. The atoms are the n−1 paths A_i obtained from the bottom alternating path by moving the (i+1)st UD across the preceding D, joining the ith and (i+1)st up-steps.

Choose any subset I of the indices 1,…,n−1. Cut the sequence 1,…,n into blocks by leaving i and i+1 together exactly for i in I. Form P_I by concatenating ground-level pyramids whose semilengths are these block lengths. Each A_i for i in I lies below P_I. Indeed its selected adjacent pair lies in one of the prescribed blocks, and its path returns to zero at all the prescribed boundaries. In each block every Dyck path lies below the single pyramid of that semilength, by the original paper's Proposition 1, and its upward moves can be performed inside the block. The join J of the chosen atoms therefore lies below P_I. By pointwise height dominance, J also returns to zero at every block boundary. Within a block, the up-steps indexed by each adjacent selected pair must touch in J by the persistence just proved. All up-steps in that component are thus consecutive, which forces exactly the pyramid. This proves J=P_I, including the empty selection with join the bottom element.

For completeness, assign to each lattice element P the sum of (−1)^|I| over all atom subsets whose join is P. The sum of these numbers over Q≤P equals the alternating sum over all subsets of the atoms below P. This is one at the bottom and zero everywhere else, since each nonbottom element of a finite lattice has an atom below it. The assigned numbers are therefore exactly μ(P). Distinct I produce distinct pyramid concatenations, and a concatenation with r blocks uses n−r indices. The formula follows. AI-assisted note for independent review.


## Reproduce

- `python batch4-pyramid-check.py`

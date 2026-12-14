male(ram).
male(amit).
female(sita).
female(neha).
parent(ram, amit).
parent(sita, amit).
parent(amit, neha).

father(X, Y) :- parent(X, Y), male(X).
mother(X, Y) :- parent(X, Y), female(X).
grandparent(X, Z) :- parent(X, Y), parent(Y, Z).

ancestor(X, Y) :- parent(X, Y).
ancestor(X, Y) :- parent(X, Z), ancestor(Z, Y).

square(N, S) :- S is N * N.

factorial(0, 1).
factorial(N, F) :- N > 0, M is N - 1, factorial(M, G), F is N * G.

total([], 0).
total([H|T], S) :- total(T, R), S is H + R.

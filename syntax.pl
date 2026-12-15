hello :- write('Hello Prolog'), nl.

add(X, Y, Z) :- Z is X + Y.
bigger(X, Y, X) :- X >= Y.
bigger(X, Y, Y) :- X < Y.
even(N) :- 0 is N mod 2.

fact(0, 1).
fact(N, F) :- N > 0, M is N - 1, fact(M, G), F is N * G.

fib(0, 0).
fib(1, 1).
fib(N, F) :- N > 1, A is N - 1, B is N - 2, fib(A, X), fib(B, Y), F is X + Y.

sum([], 0).
sum([H|T], S) :- sum(T, R), S is H + R.
len([], 0).
len([_|T], N) :- len(T, M), N is M + 1.
rev([], []).
rev([H|T], R) :- rev(T, RT), append(RT, [H], R).

grade(M, G) :- ( M >= 75 -> G = distinction ; M >= 40 -> G = pass ; G = fail ).

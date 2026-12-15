student(ravi).
student(neha).
student(amit).
teaches(sharma, ai).
teaches(patel, cn).
studies(ravi, ai).
studies(ravi, cn).
studies(neha, ai).
studies(amit, cn).
marks(ravi, ai, 85).
marks(ravi, cn, 70).
marks(neha, ai, 92).
marks(amit, cn, 55).

taught_by(S, T) :- studies(S, C), teaches(T, C).
classmates(A, B) :- studies(A, C), studies(B, C), A \= B.
topper(S, C) :- marks(S, C, M), M > 80.
passed(S, C) :- marks(S, C, M), M >= 40.

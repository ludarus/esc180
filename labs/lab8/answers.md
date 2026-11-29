# Lab 8 written answers

## q1a
- **Base case:** b = 0, so a × 0 = 0.
- **Recursive step:** a × b = a + a × (b − 1). Each call removes one copy of a until b hits 0.

## q1c

```
times(2, 3)                    returns 2 + 2 + 2 + 0 = 6
  |
  +-- times(2, 2)              returns 2 + 2 + 0 = 4
        |
        +-- times(2, 1)        returns 2 + 0 = 2
              |
              +-- times(2, 0)  returns 0          (base case)
```

## q1d
**O(b).** Each call does constant work (one comparison, one addition) and makes one call with b − 1, so there are b + 1 calls in total. The runtime doesn't depend on a.

## q8
This one is yours to do. Generate the problems, solve two yourself, and discuss with a TA.

# Sorting Algorithms Experiment

**Student Name:** [Karen Seh]

## Selected Algorithms
1. Bubble Sort (Algorithm 1)
2. Selection Sort (Algorithm 2)
3. Quick Sort (Algorithm 3)

## Part B - Comparative Experiment (Random Arrays)
![Result 1](result1.png)

**Explanation:**
In this graph, we can see the running times for completely random arrays. As expected, Quick Sort is much faster than Bubble Sort and Selection Sort, especially as the array size (n) gets larger. Bubble Sort and Selection Sort are very slow because they have to check the numbers many times (they are O(n^2) algorithms), while Quick Sort divides the work efficiently.

## Part C - Experiment with Partial Order (Nearly Sorted Arrays)
![Result 2](result2.png)

**Explanation:**
In this experiment, we used arrays that are almost sorted, with a small percentage of noise (random swaps). 
When the array is nearly sorted, the running times can change. Quick Sort remains extremely fast and efficient. Because we used the most basic versions of Bubble Sort and Selection Sort, they still take a long time, but we can see that the starting order of the numbers can slightly affect the time it takes the computer to finish the sorting compared to completely random arrays.
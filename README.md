

A Linked List is a linear data structure where elements are not stored at contiguous memory locations. Instead, each element (Node) points to the next one using a pointer/reference. 

This project demonstrates:
1. **Node Creation:** Defining a custom class with `data` and `next` attributes.
2. **Linking Nodes:** Manually connecting individual nodes to form a chain.
3. **Traversal:** Iterating through the list from the `head` to the final node (`Null`) and printing the sequence.

---

## 🛠️ Visualizing the Structure

The program creates and links 5 nodes to form the following structure:



--
Complexity Analysis
Time Complexity: O(N) – Since the traversal function visits every node exactly once, where N is the total number of nodes in the linked list.
Space Complexity: O(1) – No extra space is used except for a single pointer variable (currentnode) to keep track of the current state.

Key Learnings
Case-Sensitivity in Python: Variables must maintain consistent casing (currentnode vs Currentnode).
Function Execution: A function will not execute unless it is explicitly called (e.g., traversal(a1)).
Pointer Manipulation: Shifting pointers sequentially using currentnode = currentnode.next.

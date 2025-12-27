import numpy as np

def gaussian_elimination(A, b):
    """
    Solves Ax = b using Gaussian Elimination with partial pivoting.
    """
    n = len(b)
    # Augment A with b
    aug_matrix = np.hstack([A, b.reshape(-1, 1)]).astype(float)
    
    print("\n--- Gaussian Elimination Steps ---")
    print("Initial Augmented Matrix:")
    print(aug_matrix)
    
    # Forward Elimination
    for i in range(n):
        # Partial pivoting
        pivot_row = i + np.argmax(np.abs(aug_matrix[i:, i]))
        if i != pivot_row:
            aug_matrix[[i, pivot_row]] = aug_matrix[[pivot_row, i]]
            print(f"\nSwapped row {i} with row {pivot_row} (Pivot: {aug_matrix[i, i]:.2f})")
            
        # Make upper triangular
        for j in range(i + 1, n):
            factor = aug_matrix[j, i] / aug_matrix[i, i]
            aug_matrix[j, i:] -= factor * aug_matrix[i, i:]
            
        print(f"\nAfter processing column {i}:")
        print(aug_matrix)
        
    # Back Substitution
    x = np.zeros(n)
    for i in range(n - 1, -1, -1):
        x[i] = (aug_matrix[i, -1] - np.dot(aug_matrix[i, i+1:n], x[i+1:n])) / aug_matrix[i, i]
        
    return x

if __name__ == "__main__":
    # System of equations:
    # 2x + y - z = 8
    # -3x - y + 2z = -11
    # -2x + y + 2z = -3
    
    A = np.array([
        [2, 1, -1],
        [-3, -1, 2],
        [-2, 1, 2]
    ])
    
    b = np.array([8, -11, -3])
    
    print("Solving System:")
    print("2x + y - z = 8")
    print("-3x - y + 2z = -11")
    print("-2x + y + 2z = -3")
    
    # Solve custom implementation
    x_custom = gaussian_elimination(A.copy(), b.copy()) # Pass copies as function modifies matrix
    print(f"\nSolution (Gaussian Elimination): {x_custom}")
    
    # Solve using NumPy
    x_numpy = np.linalg.solve(A, b)
    print(f"Solution (NumPy): {x_numpy}")
    
    # Verification
    if np.allclose(x_custom, x_numpy):
        print("\nSUCCESS: Custom implementation matches NumPy result!")
    else:
        print("\nFAILURE: Results do not match.")

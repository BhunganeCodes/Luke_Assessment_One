def flatten_nested_list(nested_list: list) -> list:
    """
    Flatten a nested list of any depth into a single list.
    
    Args:
        nested_list: A list that may contain other lists
        
    Returns:
        A flat list containing all elements
        
    Example:
        flatten_nested_list([1, [2, 3], [4, [5, 6]]]) -> [1, 2, 3, 4, 5, 6]
    """
    res = []

    for item in nested_list:
        if isinstance(item, list):
            res.extend(flatten_nested_list(item))
        else:
            res.append(item)
    
    return res

def merge_catalogs(catalog_a: dict, catalog_b: dict) -> dict:
    """
    Merge two product catalogs. If a product exists in both,
    sum their quantities.
    
    Args:
        catalog_a: {'product_name': quantity}
        catalog_b: {'product_name': quantity}
        
    Returns:
        Merged catalog with summed quantities
        
    Example:
        merge_catalogs({'apple': 5, 'banana': 3}, {'apple': 2, 'orange': 4})
        -> {'apple': 7, 'banana': 3, 'orange': 4}
    """
    res = {}

    for item, quantity in catalog_a.items():
        if item in res:
            res[item] += quantity
        else:
            res[item] = quantity
    
    for item, quantity in catalog_b.items():
        if item in res:
            res[item] += quantity
        else:
            res[item] = quantity
    
    return res

def transpose_matrix(matrix: list) -> list:
    """
    Transpose a 2D matrix (swap rows and columns).
    
    Args:
        matrix: 2D list (list of lists)
        
    Returns:
        Transposed matrix
        
    Example:
        transpose_matrix([[1, 2, 3], [4, 5, 6]])
        -> [[1, 4], [2, 5], [3, 6]]
    """
    res = []

    for col in range(len(matrix[0])):
        temp = []
        for row in range(len(matrix)):
            temp.append(matrix[row][col])
        res.append(temp)
    
    return res

def calculate_final_grades(students: dict) -> dict:
    """
    Calculate final grades based on weighted scores.
    
    Args:
        students: {
            'name': {
                'assignments': [scores],  # 40% of grade
                'midterm': score,         # 30% of grade
                'final': score            # 30% of grade
            }
        }
        
    Returns:
        {'name': final_grade} where final_grade is weighted average
        
    Example:
        calculate_final_grades({
            'Alice': {'assignments': [80, 90, 85], 'midterm': 88, 'final': 92}
        })
        -> {'Alice': 88.0}
    """
    res = {}
    grade = None
    
    for item in students.values():
        for k, v in item.items():
            if isinstance(v, list):
                grade = round(sum(v) / len(v), 1) * 0.4
            else:
                grade += round(v * 0.3, 1)
    for name in students:
        res[name] = grade
    
    return res
    

def word_frequency(text: str, top_n: int = 5) -> list:
    """
    Find the top N most frequent words in text (case-insensitive).
    Ignore punctuation.
    
    Args:
        text: Input text string
        top_n: Number of top words to return (default 5)
        
    Returns:
        List of tuples (word, count) sorted by count (descending)
        
    Example:
        word_frequency("The cat and the dog. The cat!", 2)
        -> [('the', 3), ('cat', 2)]
    """
    split_text = text.lower()
    split_text = [char for char in split_text if char.isalnum() or char == " "]
    split_text = "".join(split_text)

    count = {}
    res = []

    for t in split_text.split():
        if t not in count:
            count[t] = 1
        else:
            count[t] += 1
    
    for k, v in count.items():
        res.append((k, v))
    
    return res[:top_n]


def remove_duplicates_preserve_order(items: list) -> list:
    """
    Remove duplicates from list while preserving original order.
    
    Args:
        items: List with potential duplicates
        
    Returns:
        List with duplicates removed, original order maintained
        
    Example:
        remove_duplicates_preserve_order([1, 2, 2, 3, 1, 4])
        -> [1, 2, 3, 4]
    """
    res = []
    for item in items:
        if item in res:
            continue
        else:
            res.append(item)
    return res

def validate_password(password: str) -> bool:
    """
    Validate password meets all requirements:
    - At least 8 characters long
    - Contains at least one uppercase letter
    - Contains at least one lowercase letter
    - Contains at least one digit
    - Contains at least one special character (!@#$%^&*)
    
    Args:
        password: String to validate
        
    Returns:
        True if valid, False otherwise
        
    Example:
        validate_password("Secure123!") -> True
        validate_password("weak") -> False
    """
    special = "!@#$%^&*"
    length = True if len(password) >= 8 else False
    uppercase = any(char for char in password if char.isupper())
    lowercase = any(char for char in password if char.islower())
    digit = any(char for char in password if char.isdigit())
    special_char = any(char for char in password if char in special)

    if length and uppercase and lowercase and digit and special_char:
        return True
    else: 
        return False


def generate_primes(limit: int) -> list:
    """
    Generate all prime numbers up to (but not including) limit.
    
    Args:
        limit: Upper bound (exclusive)
        
    Returns:
        List of prime numbers
        
    Example:
        generate_primes(20) -> [2, 3, 5, 7, 11, 13, 17, 19]
    """

    def is_prime(n):
        if n < 2:
            return False
        for i in range(2, int(n **0.5) + 1):
            if n % i == 0:
                return False
        return True
    
    res = []

    for lim in range(limit):
        if is_prime(lim):
            res.append(lim)
        else: continue
    return res


def binary_search(sorted_list: list, target: int) -> int:
    """
    Implement binary search to find target in sorted list.
    
    Args:
        sorted_list: Sorted list of integers
        target: Value to find
        
    Returns:
        Index of target if found, -1 otherwise
        
    Example:
        binary_search([1, 3, 5, 7, 9], 5) -> 2
        binary_search([1, 3, 5, 7, 9], 4) -> -1
    """
    res = -1

    for idx, b in enumerate(sorted_list):
        if b == target:
            res = idx
    
    return res
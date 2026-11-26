# CSP using Backtracking Search

variables = ['WA', 'NT', 'SA', 'Q', 'NSW', 'V', 'T']

domains = {
    'WA': ['Red', 'Green', 'Blue'],
    'NT': ['Red', 'Green', 'Blue'],
    'SA': ['Red', 'Green', 'Blue'],
    'Q': ['Red', 'Green', 'Blue'],
    'NSW': ['Red', 'Green', 'Blue'],
    'V': ['Red', 'Green', 'Blue'],
    'T': ['Red', 'Green', 'Blue']
}

constraints = {
    'WA': ['NT', 'SA'],
    'NT': ['WA', 'SA', 'Q'],
    'SA': ['WA', 'NT', 'Q', 'NSW', 'V'],
    'Q': ['NT', 'SA', 'NSW'],
    'NSW': ['SA', 'Q', 'V'],
    'V': ['SA', 'NSW'],
    'T': []
}

def is_valid(variable, value, assignment):
    for neighbor in constraints[variable]:
        if neighbor in assignment and assignment[neighbor] == value:
            return False
    return True

def backtracking(assignment):
    if len(assignment) == len(variables):
        return assignment

    unassigned = [v for v in variables if v not in assignment]
    variable = unassigned[0]

    for value in domains[variable]:
        if is_valid(variable, value, assignment):
            assignment[variable] = value

            result = backtracking(assignment)

            if result:
                return result

            del assignment[variable]

    return None

solution = backtracking({})

print("CSP Solution:")
print(solution)
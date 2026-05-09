from ortools.sat.python import cp_model

model = cp_model.CpModel()
a = model.new_int_var(0, 2, 'a')
b = model.new_int_var(0, 2, 'b')
c = model.new_int_var(0, 2, 'c')
d = model.new_int_var(0, 2, 'd')

model.add(a != b)
model.add(b != c)
model.add(c != d)
model.maximize(a)
model.add_all_different([a,b,c,d])

sol = cp_model.CpSolver()        # No argument here
status = sol.solve(model)        # Model passed here

if status in (cp_model.FEASIBLE, cp_model.OPTIMAL):
    print(f"a={sol.value(a)}, b={sol.value(b)}, c={sol.value(c)}, d={sol.value(d)}")


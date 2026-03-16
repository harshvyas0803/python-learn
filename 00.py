print("Hello World")

n = "Harsh"


# function:-

def Greet(n):
    print("Hello",n)
    
Greet(n)

#can import export function from different file -Ex: from hello import chai




# Working of Py:-
# Human written code ---> ByteCode(mostly hidden) ---> PythonVM(virtual machine)

# 1) Compile to ByteCode -(ByteCode = low level,platform indepenedetn (apple/window))
# ByteCode runs faster,
#Pyc -->compiled python (frozern binaries)


# Python Virtual Machine (PVM):- (similar to V8 engine in Js)

# --> Code loop to iterate byte code
# --> Run time engine
# --> AKA interpreter


# ByteCode is not machineCode (MachineCode = direct instruction to harddware(intel-Chip))
# python specific interpretation 
# Cpython(standard - implementation),jPython,IronPython,


# python ke underthehood  compiler- C/C++ ---- python is a wrapper

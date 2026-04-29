num1=float(input("enter a number:"))
num2=float(input("enter a number:"))

result=input("enter operator(+,-,*,/):")

op={
    "+":num1+num2,
    "-":num1-num2,
    "*":num1*num2,
    "/":num1/num2
}
print("------calculator---------")
print(op[result])
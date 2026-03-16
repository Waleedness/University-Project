def binary(z):
  binary_list = []
  #Creates an empty list
  while z > 0:
    if z % 2 == 1:
      binary_list.append(1)
      z = int((z - 1) // 2)
    else:
      binary_list.append(0)
      z = int(z / 2)
  return binary_list
#This function will take a number and while i is bigger than zero will divide it by 2
#Once divided by 2 you cna check if it is odd or even. If even you append a 0 to the list however if it is odd you append a 1 
#If the number you get is odd you subtract 1 and and then divide by 2 to carry on
#Loop will last until z is bigger than 0

print(binary(-30))

def modpower(y, d, n):
  # Get binary coefficients of d
  binary_coeffs = binary(d)
  result = 1
  power_list = []
  # Calculate list of powers of y mod n
  for i in range(len(binary_coeffs)):
    if i == 0:
      next_power = y%n 
      #Start to create a list of powers of y by making the first entry equal to y mod n
    else:
      next_power = (power_list[-1]**2) % n
    power_list.append(next_power)
  #Appends the previous power list entry squared mod n to the power list
    if binary_coeffs[i] == 1:
      result = (result * power_list[i]) % n
      #Multiplies result by the corresponding entry in the list of powers of y mod n
  return result

x = modpower(15, 30, 12)
print(x)

#y = modpower(x, 13, 2773381187)
#print(y)
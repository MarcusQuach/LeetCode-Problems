class Solution:    
    def fizzBuzz(self, n):

        # Creates list to store values
        list = []

        # Loop to append values to list
        for n in range(1,n + 1):
<<<<<<< HEAD

            # If divisible by 3 and 5 add FizzBuzz
            if n % 3 == 0 and n % 5 == 0:
                list.append("FizzBuzz")

            # Else if divisible by 3 add Fizz
            elif n % 3 == 0:
                list.append("Fizz")

            # Else if divisible by 5 add Buzz
            elif n % 5 == 0:
                list.append("Buzz")

            # Else add int
            else:
                list.append(str(n))
                
=======
                
            # If divisible by 3 and 5 add FizzBuzz
            if n % 3 == 0 and n % 5 == 0:
                list.append("FizzBuzz")
                    
            # Else if divisible by 3 add Fizz
            elif n % 3 == 0:
                list.append("Fizz")
                    
            # Else if divisible by 5 add Buzz
            elif n % 5 == 0:
                list.append("Buzz")
                    
            # Else add int
            else:
                list.append(str(n))
                    
>>>>>>> 9da9d0fa4d6a5ef4d71a7ef6a4ff4766a170dc1d
        # Returns whole list
        return list

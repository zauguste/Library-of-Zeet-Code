# memo = {}
# def energy_on_nth_day(n):
#     if n in memo:
#         return memo[n]
    
#     if n <= 2 and n >= 0:
#         return 1
#     ans = energy_on_nth_day(n-1) + energy_on_nth_day(n-2)

#     memo[n] = ans
#     return ans

# print(energy_on_nth_day(1))
# print(energy_on_nth_day(2))
# print(energy_on_nth_day(5))
# print(energy_on_nth_day(7))


# 1. The Universal DP Template (Top‑Down)

# def dp(state):
#     if state in memo:
#         return memo[state]

#     # base case
#     if base_condition:
#         return base_value

#     # recurrence
#     ans = combine(dp(next_state_1), dp(next_state_2), ...)

#     memo[state] = ans
#     return ans


# Universal DP Template (Bottom‑Up)
# dp = [0] * (n+1)

# # base case
# dp[0] = base_value

# for i in range(1, n+1):
#     dp[i] = combine(dp[i-1], dp[i-2], ...)

# return dp[n]


# memo = {}
# n = 0
# def toph_training(cost):
#     dp = {}

#     def helper(i):
#         #base cases
#         if i in memo:
#             return memo[i]
        
#         if i == 0 or i == 1:
#             return 0

#         ans = min(helper(i-1) + cost[i - 1], helper(i-2) + cost[i - 2])
#         memo[i] = ans
#         return ans
        
#     return helper(len(cost))
    


# x = toph_training([10, 15, 20])

# y = toph_training([1, 100, 1, 1, 1, 100, 1, 1, 100, 1])

# print(y)
# print(x)

# given 2 strings katara_mv and toph_mv
# return length of their common subsequence
# # if none return 0
# def training_synchronization(katara_moves, toph_moves):
#     # 1. Initialize memoization dictionary
#     memo = {}

#     def helper(i, j):
#         # 2. base cases (out of bounds, invalid state, or reach 0)
#         if i == 0 or j == 0:
#             return 0
#         # 3. check memo (have we computed this)
#         if (i,j) in memo:
#             return memo[(i,j)]
#         # transition state
        
#         if katara_moves[i-1] == toph_moves[j-1]:
#             # continuously calculate the choice
#             res = 1 + helper(i-1, j -1)
#         else:
#             # calculate default action
#             res = max(helper(i - 1,j), helper(i, j-1))
#         # 5. save to dictionary before return
#         memo[(i,j)] = res
#         print(memo)
#         return res
    
# # 6. start recursion from top
#     return helper(len(katara_moves),len(toph_moves))


# print(training_synchronization("waterbend", "earthbend"))
# print(training_synchronization("bend", "bend"))
# print(training_synchronization("fire", "air"))















# Problem 1: Counting Pikachu's Thunderbolt Charges
# Pikachu is preparing for an epic battle, and Ash needs 
# to keep track of how many Thunderbolt charges Pikachu can 
# store in his electric pouch. Pikachu’s electric power can 
# be represented in binary form, and the number of Thunderbolt 
# charges corresponds to the number of 1s in the binary 
# representation of each number.

# Given an integer n, return an array ans of length n + 1
#  such that for each number i (0 <= i <= n), ans[i] is the 
# number of Thunderbolt charges (1’s in the binary representation) Pikachu can store.

# Write a function thunderbolt_charges() to calculate the 
# number of Thunderbolt charges for each number from 0 to n.
memo = {}
def thunderbolt_charges(n):
    def helper(i):
        if i < 0 or i > n:
            return 0
        if i in memo:
            return memo[i]
        if i % 2 == 1:
            result = helper()

        memo[i] = result
        return result
    
    return helper(n)
    
# Example Usage:

# print(thunderbolt_charges(2))
# print(thunderbolt_charges(5))
# print(thunderbolt_charges(10))
# Example Output:

# [0, 1, 1]  
# Example 1 Explanation:  
# - 0 in binary is `0`, so Pikachu stores `0` Thunderbolt charges.  
# - 1 in binary is `1`, so Pikachu stores `1` Thunderbolt charge.  
# - 2 in binary is `10`, so Pikachu stores `1` Thunderbolt charge.

# [0, 1, 1, 2, 1, 2]  
# Example 2 Explanation:  
# - 0 in binary is `0`, so Pikachu stores `0` Thunderbolt charges.  
# - 1 in binary is `1`, so Pikachu stores `1` Thunderbolt charge.  
# - 2 in binary is `10`, so Pikachu stores `1` Thunderbolt charge.  
# - 3 in binary is `11`, so Pikachu stores `2` Thunderbolt charges.  
# - 4 in binary is `100`, so Pikachu stores `1` Thunderbolt charge.  
# - 5 in binary is `101`, so Pikachu stores `2` Thunderbolt charges.

# [0, 1, 1, 2, 1, 2, 2, 3, 1, 2, 2]  
# Example 3 Explanation:  
# - 0 in binary is `0`, so Pikachu stores `0` Thunderbolt charges.  
# - 1 in binary is `1`, so Pikachu stores `1` Thunderbolt charge.  
# - 10 in binary is `1010`, so Pikachu stores `2` Thunderbolt charges.
# ✨ AI Hint: 1-D Dynamic Programming
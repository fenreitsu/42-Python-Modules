#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_harvest_total.py                                  :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: reiascan <reiascan@student.42madrid.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/30 10:57:49 by reiascan            #+#    #+#            #
#   Updated: 2026/12/30 12:19:32 by reiascan           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

# def ft_harvest_total():

#     total = 0
#     for day in range(1, 4):
#         total += int(input(f"Day {day} harvest: "))
#     print(f"Total harvest: {total}")

def ft_harvest_total():
    day1: int = int(input("Day 1 harvest: "))
    day2: int = int(input("Day 2 harvest: "))
    day3: int = int(input("Day 3 harvest: "))
    total = day1 + day2 + day3
    print(f"Total harvest: {total}")

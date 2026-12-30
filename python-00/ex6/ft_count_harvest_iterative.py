#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_count_harvest_iterative.py                        :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: reiascan <reiascan@student.42madrid.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/30 11:21:53 by reiascan            #+#    #+#            #
#   Updated: 2026/12/30 12:17:32 by reiascan           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def ft_count_harvest_iterative():
    harvest_time: int = int(input("Days until harvest: "))
    for day in range(1, harvest_time + 1):
        print(f"Day {day}")
    print("Harvest time!")

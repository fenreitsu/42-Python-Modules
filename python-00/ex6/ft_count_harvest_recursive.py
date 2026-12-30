#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_count_harvest_recursive.py                        :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: reiascan <reiascan@student.42madrid.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/30 11:26:16 by reiascan            #+#    #+#            #
#   Updated: 2026/12/30 12:16:31 by reiascan           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def ft_count_harvest_recursive():
    harvest_time: int = int(input("Days until harvest: "))
    day: int = 1

    def recursive_count(day, harvest_time):
        if day <= harvest_time:
            print(f"Day {day}")
            recursive_count(day + 1, harvest_time)
        else:
            print("Harvest time!")
    recursive_count(day, harvest_time)

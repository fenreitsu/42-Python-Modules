#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_water_reminder.py                                 :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: reiascan <reiascan@student.42madrid.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/30 11:13:32 by reiascan            #+#    #+#            #
#   Updated: 2026/12/30 12:18:04 by reiascan           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def ft_water_reminder():
    last_watering: int = int(input("Days since last watering: "))
    if last_watering > 2:
        print("Water the plants!")
    else:
        print("Plants are fine")

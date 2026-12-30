#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_plant_age.py                                      :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: reiascan <reiascan@student.42madrid.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/30 11:06:16 by reiascan            #+#    #+#            #
#   Updated: 2026/12/30 12:18:34 by reiascan           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def ft_plant_age():
    plant_age: int = int(input("Enter plant age in days: "))
    if plant_age > 60:
        print("Plant is ready to harvest!")
    else:
        print("Plant needs more time too grow.")

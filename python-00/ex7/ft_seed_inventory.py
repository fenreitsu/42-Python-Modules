#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_seed_inventory.py                                 :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: reiascan <reiascan@student.42madrid.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/30 12:03:50 by reiascan            #+#    #+#            #
#   Updated: 2026/12/30 12:39:41 by reiascan           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    seed_to_print: str = seed_type.capitalize()
    if unit == "packets":
        print(f"{seed_to_print} seeds: {quantity} packets available")
    elif unit == "grams":
        print(f"{seed_to_print} seeds: {quantity} grams total")
    elif unit == "area":
        print(f"{seed_to_print} seeds: covers {quantity} square meters")

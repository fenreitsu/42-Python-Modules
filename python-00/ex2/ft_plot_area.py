#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_plot_area.py                                      :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: reiascan <reiascan@student.42madrid.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/30 10:37:29 by reiascan            #+#    #+#            #
#   Updated: 2026/12/30 12:15:51 by reiascan           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def ft_plot_area():
    length: int = int(input("Enter length: "))
    width: int = int(input("Enter width: "))
    area: int = length * width
    print(f"Plot area: {area}")

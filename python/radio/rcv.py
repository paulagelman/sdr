#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
# Copyright 2026 PY.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#

from collections import deque
import numpy as np
from gnuradio import gr

class rcv(gr.sync_block):
    """
    docstring for block rcv
    """
    def __init__(self, t,fs,sens,time_out):
        gr.sync_block.__init__(self,
            name="rcv",
            in_sig=[np.float32 ],
            out_sig=None)
        self._sens = sens
        self._t = t
        self._fs = fs
        self._time_out = time_out 
        self._currChar = deque()
        self._is_preamble_over = False
        self._preamble_buffer = deque(maxlen=int(3 * t * fs)) 

        #garbage values (not -1)
        for _ in range(int(3 * t * fs)):
            self._preamble_buffer.append(0.0)

    def samples_to_char(self):
        
        len_letter = 8
        symbols_per_bit = 3
        curr_power = 0
        symbol = []
        symbol_one = [1, 1, -1]
        symbol_zero = [1, -1, -1]
        bin_char = []
        sps = int(self._t * self._fs)

        k = len(self._currChar)
        currC = list(self._currChar)

        for i in range(len_letter):# sps*3

            symbol = []
            for j in range(symbols_per_bit):# 3

                idx = i*3*sps
                curr_power = np.mean(currC[idx+j*sps:idx+(j+1)*sps])

                if curr_power > self._sens:
                    curr_power = 1

                elif curr_power < -1*self._sens:
                    curr_power = -1

                else:
                    #in case the power is zero
                    curr_power = 0

                symbol.append(curr_power)

            if symbol == symbol_one:
                bin_char.append(1)

            elif symbol == symbol_zero:
                bin_char.append(0)

            else:
                #in case the power is zero
                return None
        
        bin = "".join(map(str, bin_char))
        # print(bin)
        dec = int(bin,2)
        return chr(dec)


    def work(self, input_items, output_items):
        
        in0 = input_items[0]
        sps = int(self._t * self._fs)
        len_letter = 8

        for i in range(len(in0)):
                if not self._is_preamble_over:
                    #searching for preamble
                    self._preamble_buffer.append(in0[i])
                    # avarge power over 3t samples
                    avg_val = np.mean(list(self._preamble_buffer)[:-1])
                    
                    # if the avg of preamble buff ~ -1,and the next sample is ~ 1
                    if avg_val < -self._sens and in0[i] > self._sens:
                        self._is_preamble_over = True
                        # self._currChar.clear()

                        # add the first sample of the signal
                        self._currChar.append(in0[i]) 
                else:
                    # adding the signal
                    self._currChar.append(in0[i])
                    
                    # if we have enough samples to represent one char
                    if len(self._currChar) == len_letter * 3 * sps:
                        ch = self.samples_to_char()
                        #if there is no signal - the power is zero
                        if ch is None:
                            self._is_preamble_over = False
                            self._preamble_buffer.clear()
                            for _ in range(int(3 * self._t * self._fs)):
                                self._preamble_buffer.append(0.0)
                            return len(input_items[0])

                        print(ch, end='')
                        self._currChar.clear()
        # <+signal processing here+>
        return len(input_items[0])
                








        # for i in range(len(in0)):
        #     self._currChar.append(in0[i])
        #     if len(self._currChar) == len_letter * 3 * sps:
        #         ch = self.samples_to_char()
        #         if ch is None:
        #             return len(input_items[0])
        #         print(ch, end = '')
        #         self._currChar.clear()
        
        # # <+signal processing here+>
        # return len(input_items[0])



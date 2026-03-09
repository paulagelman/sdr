#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
# Copyright 2026 paula&yoav.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#

from collections import deque
import numpy as np
from gnuradio import gr

class trs(gr.sync_block):
    """
    docstring for block trs
    """
    def __init__(self, word, t, fs):
        gr.sync_block.__init__(self,
            name="trs",
            in_sig=None,
            out_sig=[np.float32 ])
        self._str = word
        self._t = t
        self._fs = fs
        self._mod = self.enqueue_from_string()

    def enqueue_from_string(self):
        '''
        Parameters: None
        Return Value: mod = modulated queue for given word
        '''
        ascii_val = ''.join(format(ord(char), '08b') for char in self._str)
        up = [1]
        down = [-1]
        sps = int(self._t * self._fs)
        mod = deque()
        preamble = down*sps*3
        mod.extend(preamble)

        for b in ascii_val:
            if b=='0':
                mod.extend(up*sps)
                mod.extend(down*sps*2)

            if b=='1':
                mod.extend(up*sps*2)
                mod.extend(down*sps)

        return mod

    def work(self, input_items, output_items):
        out = output_items[0]
        
        for i in range(len(out)):
            if len(self._mod) == 0:
                out[i] = 0
            else:
                out[i] = self._mod.popleft()       
        return len(output_items[0])

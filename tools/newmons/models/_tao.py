"""A Reshiram/Zekrom-shaped body for the Gen 5 paradox dragons (Eternal Overheating, Iron Engine, Unstoppable Storm,
Iron Boom): the upright theropod builder with the Tao dragons' proportions (a tall chest, a long neck, clawed arms
held forward, strong legs and a long tail). Materials as theropod's (skin, belly, neck, head, arm, hand, claw, thigh,
shin, foot, talon, tail, tail_tip).

Front is -z. Returns theropod's anchors plus shoulder (the point between the shoulders on its back) and tail_end.
"""
from __future__ import annotations

from _digibeast import theropod


def tao(m, mats, name, bulk=1.0, neck_top=(0, 50.0, -5.0), head_len=10.0, head_w=3.2, head_h=3.8, mouth_open=22,
        teeth=4, tail=((0, 20, 12), (0, 15, 20), (0, 11, 28), (0, 8, 35)), tail_r=(4.4, 3.4, 2.6, 2.0)):
    a = theropod(m, mats, name, hip_y=22.0, hip_z=3.0, chest=(0, 38.0, -1.0), body_r=6.0 * bulk, chest_r=6.6 * bulk,
                 belly_r=4.6 * bulk, neck_top=neck_top, head_len=head_len, head_w=head_w, head_h=head_h,
                 mouth_open=mouth_open, teeth=teeth, arm_len=13.0, arm_bulk=1.2 * bulk, fingers=3, leg_bulk=1.3 * bulk,
                 toes=3, stance=5.0, tail=tail, tail_r=tail_r)
    a["shoulder"] = (0, 41.0, 3.0)
    a["tail_end"] = tail[-1]
    return a

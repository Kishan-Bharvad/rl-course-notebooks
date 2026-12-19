import numpy as np
from collections import deque
import gym
from gym import spaces
import cv2 # opencv-python

class NoopResetEnv(gym.Wrapper):
    def init(self, env, noop_max=30):
        gym.Wrapper.init_(self, env)
        self.noop_max = noop_max
        self.override_num_noops = None
        self.noop_action = 0
        assert env.unwrapped.get_action_meanings()[0]=='NOOP'

    def reset(self, *kwargs):
        self.env.reset(*kwargs)
        if self.override_num_noops is not None: 
            noops = self.override_num_noops 
        else:
            noops = self.unwrapped.np.random.randint(1, self.noop_max + 1) 
        assert noops > 0
        obs = None
        for _ in range(noops):
            obs,_,done,_ 
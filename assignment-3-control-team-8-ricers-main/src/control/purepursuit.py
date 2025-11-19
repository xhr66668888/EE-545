from __future__ import division
import numpy as np

from control.controller import BaseController
from control.controller import compute_position_in_frame


class PurePursuitController(BaseController):
    def __init__(self, **kwargs):
        self.car_length = kwargs.pop("car_length")

        # Get the keyword args that we didn't consume with the above initialization
        super(PurePursuitController, self).__init__(**kwargs)

    def cancel_path(self):
        with self.state_lock:
            self.path = None
            self.ready_event.clear()
        return True

    def get_error(self, pose, reference_xytv):
        """Compute the Pure Pursuit error.

        Args:
            pose: current state of the vehicle [x, y, heading]
            reference_xytv: reference state and speed

        Returns:
            error: Pure Pursuit error
        """
        return compute_position_in_frame(reference_xytv[:3], pose)

    def get_control(self, pose, reference_xytv, error):
        """Compute the Pure Pursuit control law.

        Args:
            pose: current state of the vehicle [x, y, heading]
            reference_xytv: reference state and speed
            error: error vector from get_error

        Returns:
            control: np.array of velocity and steering angle
        """
        # BEGIN QUESTION 3.1
        xe, ye = error[:2]
        v_ref = reference_xytv[3]

        Ld = np.hypot(xe, ye)
        if Ld < 1e-6:
            delta = 0.0
        else:
            delta = np.arctan2(2.0 * self.car_length * ye, Ld * Ld)

        if hasattr(self, "min_delta") and hasattr(self, "max_delta"):
            delta = np.clip(delta, self.min_delta, self.max_delta)

        return np.array([v_ref, delta])
        # END QUESTION 3.1

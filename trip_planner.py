'''
Functions to determine the delta V for each stage of a journey!
'''


from dataclasses import dataclass
from math import sqrt
from ksp_constants import stanadard_grav_param_kerbin_m3_per_s2, radius_kerbin_m


@dataclass
class Orbit:
    apoapsis_km : float = 70
    periapsis_km : float = 70

@dataclass
class PlanetLike:
    '''defaults for Kerbin'''
    mass_kg : float = 5.2915158E22
    rad_m : float = 600E3
    mu : float = 3.5316000E12       # standard gravity parameter in meters^3 per sec^2
    min_km : float = 70
    park_km : float = 80
    synchronous_km : float = 2863.33
    semisynchronous_km : float = 1581.76
    solar_day_sec : float = 21600       # 6 hours




def main():

    Kerbin = PlanetLike()

    dv = calc_dv_hohmann_transfer(80, 750, Kerbin)
    print(dv)



def convert_sea_level_km_to_center_m(given_km : float, planet : PlanetLike) -> float:
    return given_km * 1000 + planet.rad_m


def calc_dv_circular_to_elliptical(circular_km : float, apoapsis_km : float, planet : PlanetLike):
    '''calculate the deltaV to go from a circular orbit at start_km above sea level to an orbit with an AP of end_km above sea level'''


    r1 = convert_sea_level_km_to_center_m(circular_km, planet)
    r2 = convert_sea_level_km_to_center_m(apoapsis_km, planet)

    deltaV = sqrt(planet.mu / r1) * (sqrt((2*r2)/ (r1 + r2))-1)

    return deltaV


def calc_dv_eliptical_to_circular(apoapsis_km : float, periapsis_km : float, planet : PlanetLike):
    '''calculate the deltaV to go from an elliptical orbit with AP and PE to a circular orbit AP-AP'''

    r1 = convert_sea_level_km_to_center_m(periapsis_km, planet)
    r2 = convert_sea_level_km_to_center_m(apoapsis_km, planet)

    deltaV = sqrt(planet.mu / r2) * (1 - sqrt((2*r1)/(r1 + r2)))
    return deltaV



def calc_dv_hohmann_transfer(start_km : float, end_km: float, planet : PlanetLike):
    '''
    Calculate the deltaV from a starting circular orbit to another circular orbit
    '''

    deltaV1 = calc_dv_circular_to_elliptical(start_km, end_km, planet)
    deltaV2 = calc_dv_eliptical_to_circular(end_km, start_km, planet)

    return deltaV1 + deltaV2


if __name__ == "__main__":
    main()
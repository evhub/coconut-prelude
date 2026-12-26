#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa466c9d6

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Numeric/Units/Dimensional/NonSI.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric.Units.Dimensional.NonSI (the dimensional package): units that aren't in
the International System: American, British, astronomical, and older ones.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



from prelude.base.num import over  #6 (line in Coconut source)
from prelude.Data.ExactPi import Exact  #7 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DLength  #8 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DMass  #8 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DOne  #8 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DThermodynamicTemperature  #8 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DTime  #8 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Internal import mkUnitQ  #15 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Internal import mkUnitR  #15 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Internal import mkUnitZ  #15 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Internal import one  #15 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Internal import Unit  #15 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import cubic  #22 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DAbsorbedDose  #22 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DAcceleration  #22 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DArea  #22 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DEnergy  #22 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DForce  #22 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DKinematicViscosity  #22 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DMagneticFluxDensity  #22 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DPower  #22 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DPressure  #22 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DVelocity  #22 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DVolume  #22 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import square  #22 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.SIUnits import centi  #37 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.SIUnits import degreeCelsius  #37 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.SIUnits import gram  #37 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.SIUnits import gray  #37 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.SIUnits import hour  #37 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.SIUnits import joule  #37 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.SIUnits import kilo  #37 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.SIUnits import liter  #37 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.SIUnits import meter  #37 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.SIUnits import milli  #37 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.SIUnits import nano  #37 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.SIUnits import pascal  #37 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.SIUnits import radian  #37 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.SIUnits import second  #37 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.SIUnits import steradian  #37 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.SIUnits import tesla  #37 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.UnitNames import dimensionalAtom  #55 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.UnitNames import ucum  #55 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.UnitNames import ucumMetric  #55 (line in Coconut source)

electronVolt: Unit[DEnergy] = mkUnitR(  #61 (line in Coconut source)
    ucumMetric("eV", "eV", "electron volt"), 1.60217733e-19, joule)  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)
calorie: Unit[DEnergy] = mkUnitR(ucumMetric("cal", "cal", "calorie"), 4.184, joule)  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)
unifiedAtomicMassUnit: Unit[DMass] = mkUnitR(  #65 (line in Coconut source)
    ucumMetric("u", "u", "atomic mass unit"), 1.6605402e-27, kilo(gram))  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)
dalton: Unit[DMass] = mkUnitR(ucumMetric("u", "Da", "Dalton"), 1, unifiedAtomicMassUnit)  #68 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #68 (line in Coconut source)
percent: Unit[DOne] = mkUnitQ(ucum("%", "%", "percent"), over(1, 100), one)  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)
gee: Unit[DAcceleration] = mkUnitQ(  #70 (line in Coconut source)
    ucumMetric("[g]", "g", "gee"), 9.80665, meter / second**2)  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)
yard: Unit[DLength] = mkUnitQ(ucum("[yd_i]", "yd", "yard"), 0.9144, meter)  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)
foot: Unit[DLength] = mkUnitQ(ucum("[ft_i]", "ft", "foot"), over(1, 3), yard)  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)
inch: Unit[DLength] = mkUnitQ(ucum("[in_i]", "in", "inch"), over(1, 12), foot)  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)
mil: Unit[DLength] = mkUnitQ(ucum("[mil_i]", "mil", "mil"), 0.001, inch)  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)
mile: Unit[DLength] = mkUnitQ(ucum("[mi_i]", "mi", "mile"), 5280, foot)  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)
acre: Unit[DArea] = mkUnitQ(  #78 (line in Coconut source)
    dimensionalAtom("[acr_i]", "ac", "acre"), 43560, square(foot))  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)
usSurveyFoot: Unit[DLength] = mkUnitQ(  #81 (line in Coconut source)
    ucum("[ft_us]", "ft", "foot"), over(1200, 3937), meter)  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)
usSurveyInch: Unit[DLength] = mkUnitQ(  #84 (line in Coconut source)
    ucum("[in_us]", "in", "inch"), over(1, 12), usSurveyFoot)  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)
usSurveyMil: Unit[DLength] = mkUnitQ(ucum("[mil_us]", "mil", "mil"), 0.001, usSurveyInch)  #87 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #87 (line in Coconut source)
usSurveyYard: Unit[DLength] = mkUnitQ(ucum("[yd_us]", "yd", "yard"), 3, usSurveyFoot)  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)
usSurveyMile: Unit[DLength] = mkUnitQ(ucum("[mi_us]", "mi", "mile"), 5280, usSurveyFoot)  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #89 (line in Coconut source)
usSurveyAcre: Unit[DArea] = mkUnitQ(  #90 (line in Coconut source)
    ucum("[acr_us]", "ac", "acre"), 43560, square(usSurveyFoot))  #91 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #90 (line in Coconut source)
poundMass: Unit[DMass] = mkUnitQ(ucum("[lb_av]", "lb", "pound"), 0.45359237, kilo(gram))  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)
ounce: Unit[DMass] = mkUnitQ(ucum("[oz_av]", "oz", "ounce"), over(1, 16), poundMass)  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #94 (line in Coconut source)
shortTon: Unit[DMass] = mkUnitQ(ucum("[ston_av]", "ton", "short ton"), 2000, poundMass)  #95 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #95 (line in Coconut source)
poundForce: Unit[DForce] = mkUnitQ(  #96 (line in Coconut source)
    ucum("[lbf_av]", "lbf", "pound force"), 1, poundMass * gee)  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)
horsepower: Unit[DPower] = mkUnitQ(  #99 (line in Coconut source)
    ucum("[HP]", "hp", "horsepower"), 550, foot * poundForce / second)  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)
slug: Unit[DMass] = mkUnitQ(  #102 (line in Coconut source)
    dimensionalAtom("slug", "slug", "slug"), 1, poundForce * (second**2) / foot)  #103 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #102 (line in Coconut source)
psi: Unit[DPressure] = mkUnitQ(  #105 (line in Coconut source)
    ucum("[psi]", "psi", "pound per square inch"), 1, poundForce / inch**2)  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #105 (line in Coconut source)
nauticalMile: Unit[DLength] = mkUnitZ(  #108 (line in Coconut source)
    ucum("[nmi_i]", "NM", "nautical mile"), 1852, meter)  #109 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #108 (line in Coconut source)
knot: Unit[DVelocity] = mkUnitQ(ucum("[kt_i]", "kt", "knot"), 1, nauticalMile / hour)  #111 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #111 (line in Coconut source)
revolution: Unit[DOne] = mkUnitR(  #112 (line in Coconut source)
    dimensionalAtom("rev", "rev", "revolution"), 2 * Exact(1, over(1, 1)), radian)  #113 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #112 (line in Coconut source)
solid: Unit[DOne] = mkUnitR(  #115 (line in Coconut source)
    dimensionalAtom("solid", "solid", "solid"), 4 * Exact(1, over(1, 1)), steradian)  #116 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #115 (line in Coconut source)
teaspoon: Unit[DVolume] = mkUnitQ(ucum("[tsp_m]", "tsp", "teaspoon"), 5, milli(liter))  #118 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #118 (line in Coconut source)
btu: Unit[DEnergy] = mkUnitQ(  #119 (line in Coconut source)
    ucum("[Btu_IT]", "btu", "British thermal unit"), 1055.05585262, joule)  #120 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #119 (line in Coconut source)
year: Unit[DTime] = mkUnitZ(ucum("a_j", "a", "mean Julian year"), 31557600, second)  #122 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #122 (line in Coconut source)
decade: Unit[DTime] = mkUnitZ(  #123 (line in Coconut source)
    dimensionalAtom("d_j", "dec", "mean Julian decade"), 10, year)  #124 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)
century: Unit[DTime] = mkUnitZ(  #126 (line in Coconut source)
    dimensionalAtom("c_j", "cen", "mean Julian century"), 100, year)  #127 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #126 (line in Coconut source)
millennium: Unit[DTime] = mkUnitZ(  #129 (line in Coconut source)
    dimensionalAtom("m_j", "mil", "mean Julian millennium"), 1000, year)  #130 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #129 (line in Coconut source)
bar: Unit[DPressure] = mkUnitZ(ucumMetric("bar", "bar", "bar"), 1e5, pascal)  #132 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #132 (line in Coconut source)
atmosphere: Unit[DPressure] = mkUnitZ(  #133 (line in Coconut source)
    ucum("atm", "atm", "standard atmosphere"), 101325, pascal)  #134 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #133 (line in Coconut source)
technicalAtmosphere: Unit[DPressure] = mkUnitQ(  #136 (line in Coconut source)
    ucum("att", "at", "technical atmosphere"), 1, kilo(gram) * gee * centi(meter)**-2)  #137 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #136 (line in Coconut source)
mHg: Unit[DPressure] = mkUnitQ(  #139 (line in Coconut source)
    ucumMetric("m[Hg]", "m Hg", "meter of mercury"), 133.3220, kilo(pascal))  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #139 (line in Coconut source)
mmHg: Unit[DPressure] = milli(mHg)  #142 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #142 (line in Coconut source)
inHg_UCUM: Unit[DPressure] = mkUnitQ(  #143 (line in Coconut source)
    ucum("[in_i'Hg]", "in Hg", "inch of mercury"), 1, mHg * inch / meter)  #144 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #143 (line in Coconut source)
inHg: Unit[DPressure] = inHg_UCUM  #146 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #146 (line in Coconut source)
inHg_NIST: Unit[DPressure] = mkUnitQ(  #147 (line in Coconut source)
    dimensionalAtom("[in_i'Hg_NIST]", "in Hg", "inch of mercury"), 3.386389e3, pascal)  #148 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #147 (line in Coconut source)
torr: Unit[DPressure] = mkUnitQ(  #150 (line in Coconut source)
    dimensionalAtom("Torr", "Torr", "Torr"), over(1, 760), atmosphere)  #151 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #150 (line in Coconut source)
rad: Unit[DAbsorbedDose] = mkUnitQ(ucumMetric("RAD", "RAD", "RAD"), 1, centi(gray))  #153 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #153 (line in Coconut source)
stokes: Unit[DKinematicViscosity] = mkUnitQ(  #154 (line in Coconut source)
    ucumMetric("St", "St", "Stokes"), 1, centi(meter)**2 / second)  #155 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #154 (line in Coconut source)
degreeFahrenheit: Unit[DThermodynamicTemperature] = mkUnitQ(  #157 (line in Coconut source)
    ucum("[degF]", "°F", "degree Fahrenheit"), over(5, 9), degreeCelsius)  #158 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #157 (line in Coconut source)
degreeRankine: Unit[DThermodynamicTemperature] = mkUnitQ(  #160 (line in Coconut source)
    ucum("[degR]", "°R", "degree Rankine"), 1, degreeFahrenheit)  #161 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #160 (line in Coconut source)
imperialGallon: Unit[DVolume] = mkUnitQ(  #163 (line in Coconut source)
    ucum("[gal_br]", "gal", "gallon"), 4.54609, liter)  #164 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #163 (line in Coconut source)
imperialQuart: Unit[DVolume] = mkUnitQ(  #166 (line in Coconut source)
    ucum("[qt_br]", "qt", "quart"), over(1, 4), imperialGallon)  #167 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #166 (line in Coconut source)
imperialPint: Unit[DVolume] = mkUnitQ(  #169 (line in Coconut source)
    ucum("[pt_br]", "pt", "pint"), over(1, 8), imperialGallon)  #170 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #169 (line in Coconut source)
imperialCup: Unit[DVolume] = mkUnitQ(  #172 (line in Coconut source)
    dimensionalAtom("[cup_br]", "cup", "cup"), 0.5, imperialPint)  #173 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #172 (line in Coconut source)
imperialGill: Unit[DVolume] = mkUnitQ(  #175 (line in Coconut source)
    ucum("[gil_br]", "gill", "gill"), over(1, 4), imperialPint)  #176 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #175 (line in Coconut source)
imperialFluidOunce: Unit[DVolume] = mkUnitQ(  #178 (line in Coconut source)
    ucum("[foz_br]", "fl oz", "fluid ounce"), over(1, 20), imperialPint)  #179 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #178 (line in Coconut source)
usGallon: Unit[DVolume] = mkUnitQ(ucum("[gal_us]", "gal", "gallon"), 231, cubic(inch))  #181 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #181 (line in Coconut source)
usQuart: Unit[DVolume] = mkUnitQ(ucum("[qt_us]", "qt", "quart"), over(1, 4), usGallon)  #182 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #182 (line in Coconut source)
usPint: Unit[DVolume] = mkUnitQ(ucum("[pt_us]", "pt", "pint"), over(1, 8), usGallon)  #183 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #183 (line in Coconut source)
usCup: Unit[DVolume] = mkUnitQ(ucum("[cup_us]", "cup", "cup"), over(1, 2), usPint)  #184 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #184 (line in Coconut source)
usGill: Unit[DVolume] = mkUnitQ(ucum("[gil_us]", "gill", "gill"), over(1, 4), usPint)  #185 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #185 (line in Coconut source)
usFluidOunce: Unit[DVolume] = mkUnitQ(  #186 (line in Coconut source)
    ucum("[foz_us]", "fl oz", "fluid ounce"), over(1, 16), usPint)  #187 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #186 (line in Coconut source)
angstrom: Unit[DLength] = mkUnitQ(ucum("Ao", "Å", "Ångström"), 0.1, nano(meter))  #189 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #189 (line in Coconut source)
gauss: Unit[DMagneticFluxDensity] = mkUnitQ(ucum("G", "G", "Gauss"), 1e-4, tesla)  #190 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #190 (line in Coconut source)


__all__ = [  #193 (line in Coconut source)
    "electronVolt",  #194 (line in Coconut source)
    "calorie",  #195 (line in Coconut source)
    "unifiedAtomicMassUnit",  #196 (line in Coconut source)
    "dalton",  #197 (line in Coconut source)
    "percent",  #198 (line in Coconut source)
    "gee",  #199 (line in Coconut source)
    "yard",  #200 (line in Coconut source)
    "foot",  #201 (line in Coconut source)
    "inch",  #202 (line in Coconut source)
    "mil",  #203 (line in Coconut source)
    "mile",  #204 (line in Coconut source)
    "acre",  #205 (line in Coconut source)
    "usSurveyFoot",  #206 (line in Coconut source)
    "usSurveyInch",  #207 (line in Coconut source)
    "usSurveyMil",  #208 (line in Coconut source)
    "usSurveyYard",  #209 (line in Coconut source)
    "usSurveyMile",  #210 (line in Coconut source)
    "usSurveyAcre",  #211 (line in Coconut source)
    "poundMass",  #212 (line in Coconut source)
    "ounce",  #213 (line in Coconut source)
    "shortTon",  #214 (line in Coconut source)
    "poundForce",  #215 (line in Coconut source)
    "horsepower",  #216 (line in Coconut source)
    "slug",  #217 (line in Coconut source)
    "psi",  #218 (line in Coconut source)
    "nauticalMile",  #219 (line in Coconut source)
    "knot",  #220 (line in Coconut source)
    "revolution",  #221 (line in Coconut source)
    "solid",  #222 (line in Coconut source)
    "teaspoon",  #223 (line in Coconut source)
    "btu",  #224 (line in Coconut source)
    "year",  #225 (line in Coconut source)
    "decade",  #226 (line in Coconut source)
    "century",  #227 (line in Coconut source)
    "millennium",  #228 (line in Coconut source)
    "bar",  #229 (line in Coconut source)
    "atmosphere",  #230 (line in Coconut source)
    "technicalAtmosphere",  #231 (line in Coconut source)
    "mmHg",  #232 (line in Coconut source)
    "inHg_UCUM",  #233 (line in Coconut source)
    "inHg",  #234 (line in Coconut source)
    "inHg_NIST",  #235 (line in Coconut source)
    "torr",  #236 (line in Coconut source)
    "rad",  #237 (line in Coconut source)
    "stokes",  #238 (line in Coconut source)
    "degreeFahrenheit",  #239 (line in Coconut source)
    "degreeRankine",  #240 (line in Coconut source)
    "imperialGallon",  #241 (line in Coconut source)
    "imperialQuart",  #242 (line in Coconut source)
    "imperialPint",  #243 (line in Coconut source)
    "imperialCup",  #244 (line in Coconut source)
    "imperialGill",  #245 (line in Coconut source)
    "imperialFluidOunce",  #246 (line in Coconut source)
    "usGallon",  #247 (line in Coconut source)
    "usQuart",  #248 (line in Coconut source)
    "usPint",  #249 (line in Coconut source)
    "usCup",  #250 (line in Coconut source)
    "usGill",  #251 (line in Coconut source)
    "usFluidOunce",  #252 (line in Coconut source)
    "angstrom",  #253 (line in Coconut source)
    "gauss"]  #254 (line in Coconut source)

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5a89abe1

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Numeric/Units/Dimensional/SIUnits.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric.Units.Dimensional.SIUnits (the dimensional package): the units of the
International System, and those that are used with it.

    90 * (kilo(meter) / hour)

Its prefixes, such as kilo, are functions from units to units.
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.num import over  #12 (line in Coconut source)
from prelude.Data.ExactPi import Exact  #13 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DAmountOfSubstance  #14 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DElectricCurrent  #14 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DLength  #14 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DLuminousIntensity  #14 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DMass  #14 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DThermodynamicTemperature  #14 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DTime  #14 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Internal import mkUnitQ  #23 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Internal import mkUnitR  #23 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Internal import mkUnitZ  #23 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Internal import numberOf  #23 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Internal import Quantity  #23 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Internal import siUnit  #23 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Internal import Unit  #23 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DAbsorbedDose  #32 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DActivity  #32 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DArea  #32 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DCapacitance  #32 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DCatalyticActivity  #32 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DCelsiusTemperature  #32 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DDoseEquivalent  #32 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DElectricCharge  #32 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DElectricConductance  #32 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DElectricPotential  #32 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DElectricResistance  #32 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DEnergy  #32 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DForce  #32 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DFrequency  #32 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DIlluminance  #32 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DInductance  #32 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DLuminousFlux  #32 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DMagneticFlux  #32 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DMagneticFluxDensity  #32 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DPlaneAngle  #32 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DPower  #32 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DPressure  #32 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DSolidAngle  #32 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import DVolume  #32 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import square  #32 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import ThermodynamicTemperature  #32 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.UnitNames import applyPrefix as _prefixed  #60 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.UnitNames import nAmpere  #60 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.UnitNames import nCandela  #60 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.UnitNames import nGram  #60 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.UnitNames import nKelvin  #60 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.UnitNames import nMeter  #60 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.UnitNames import nMole  #60 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.UnitNames import nSecond  #60 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.UnitNames import Prefix  #60 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.UnitNames import siPrefixes  #60 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.UnitNames import ucum  #60 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.UnitNames import ucumMetric  #60 (line in Coconut source)


_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #76 (line in Coconut source)

@_coconut_tco  #79 (line in Coconut source)
def applyPrefix(p: Prefix, unit: Unit[_coconut_typevar_D_0]) -> Unit[_coconut_typevar_D_0]:  #76 (line in Coconut source)
    """
    applyPrefix :: Fractional a => Prefix -> Unit Metric d a -> Unit NonMetric d a
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(mkUnitQ)(_prefixed(p, unit.name), p.scaleFactor, unit)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyPrefix)  #76 (line in Coconut source)


_coconut_typevar_D_1 = _coconut.typing.TypeVar("_coconut_typevar_D_1", infer_variance=True)  #84 (line in Coconut source)
class _Applied(T.Protocol):  #83 (line in Coconut source)
    def __call__(self, unit: Unit[_coconut_typevar_D_1], /) -> Unit[_coconut_typevar_D_1]:  #84 (line in Coconut source)
        ...  #84 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #84 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #84 (line in Coconut source)

def _named(name: str) -> _Applied:  #87 (line in Coconut source)
    return _coconut_partial(applyPrefix, next((p for p in siPrefixes if p.prefixName.name_en == name)))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_named)  #87 (line in Coconut source)


deca = _named("deca")  #91 (line in Coconut source)
deka = _named("deca")  #92 (line in Coconut source)
hecto = _named("hecto")  #93 (line in Coconut source)
kilo = _named("kilo")  #94 (line in Coconut source)
mega = _named("mega")  #95 (line in Coconut source)
giga = _named("giga")  #96 (line in Coconut source)
tera = _named("tera")  #97 (line in Coconut source)
peta = _named("peta")  #98 (line in Coconut source)
exa = _named("exa")  #99 (line in Coconut source)
zetta = _named("zetta")  #100 (line in Coconut source)
yotta = _named("yotta")  #101 (line in Coconut source)
ronna = _named("ronna")  #102 (line in Coconut source)
quetta = _named("quetta")  #103 (line in Coconut source)
deci = _named("deci")  #104 (line in Coconut source)
centi = _named("centi")  #105 (line in Coconut source)
milli = _named("milli")  #106 (line in Coconut source)
micro = _named("micro")  #107 (line in Coconut source)
nano = _named("nano")  #108 (line in Coconut source)
pico = _named("pico")  #109 (line in Coconut source)
femto = _named("femto")  #110 (line in Coconut source)
atto = _named("atto")  #111 (line in Coconut source)
zepto = _named("zepto")  #112 (line in Coconut source)
yocto = _named("yocto")  #113 (line in Coconut source)
ronto = _named("ronto")  #114 (line in Coconut source)
quecto = _named("quecto")  #115 (line in Coconut source)

# The units:

metre: Unit[DLength] = mkUnitZ(nMeter, 1, siUnit(DLength.dim))  #119 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #119 (line in Coconut source)
meter: Unit[DLength] = metre  #120 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #120 (line in Coconut source)
gram: Unit[DMass] = mkUnitQ(nGram, 1e-3, siUnit(DMass.dim))  #121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #121 (line in Coconut source)
second: Unit[DTime] = mkUnitZ(nSecond, 1, siUnit(DTime.dim))  #122 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #122 (line in Coconut source)
ampere: Unit[DElectricCurrent] = mkUnitZ(nAmpere, 1, siUnit(DElectricCurrent.dim))  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)
kelvin: Unit[DThermodynamicTemperature] = mkUnitZ(  #124 (line in Coconut source)
    nKelvin, 1, siUnit(DThermodynamicTemperature.dim))  #125 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #124 (line in Coconut source)
mole: Unit[DAmountOfSubstance] = mkUnitZ(nMole, 1, siUnit(DAmountOfSubstance.dim))  #127 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #127 (line in Coconut source)
candela: Unit[DLuminousIntensity] = mkUnitZ(nCandela, 1, siUnit(DLuminousIntensity.dim))  #128 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #128 (line in Coconut source)
radian: Unit[DPlaneAngle] = mkUnitZ(  #129 (line in Coconut source)
    ucumMetric("rad", "rad", "radian"), 1, siUnit(DPlaneAngle.dim))  #130 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #129 (line in Coconut source)
steradian: Unit[DSolidAngle] = mkUnitZ(  #132 (line in Coconut source)
    ucumMetric("sr", "sr", "steradian"), 1, siUnit(DSolidAngle.dim))  #133 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #132 (line in Coconut source)
hertz: Unit[DFrequency] = mkUnitZ(  #135 (line in Coconut source)
    ucumMetric("Hz", "Hz", "Hertz"), 1, siUnit(DFrequency.dim))  #136 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #135 (line in Coconut source)
newton: Unit[DForce] = mkUnitZ(ucumMetric("N", "N", "Newton"), 1, siUnit(DForce.dim))  #138 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #138 (line in Coconut source)
pascal: Unit[DPressure] = mkUnitZ(  #139 (line in Coconut source)
    ucumMetric("Pa", "Pa", "Pascal"), 1, siUnit(DPressure.dim))  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #139 (line in Coconut source)
joule: Unit[DEnergy] = mkUnitZ(ucumMetric("J", "J", "Joule"), 1, siUnit(DEnergy.dim))  #142 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #142 (line in Coconut source)
watt: Unit[DPower] = mkUnitZ(ucumMetric("W", "W", "Watt"), 1, siUnit(DPower.dim))  #143 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #143 (line in Coconut source)
coulomb: Unit[DElectricCharge] = mkUnitZ(  #144 (line in Coconut source)
    ucumMetric("C", "C", "Coulomb"), 1, siUnit(DElectricCharge.dim))  #145 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #144 (line in Coconut source)
volt: Unit[DElectricPotential] = mkUnitZ(  #147 (line in Coconut source)
    ucumMetric("V", "V", "Volt"), 1, siUnit(DElectricPotential.dim))  #148 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #147 (line in Coconut source)
farad: Unit[DCapacitance] = mkUnitZ(  #150 (line in Coconut source)
    ucumMetric("F", "F", "Farad"), 1, siUnit(DCapacitance.dim))  #151 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #150 (line in Coconut source)
ohm: Unit[DElectricResistance] = mkUnitZ(  #153 (line in Coconut source)
    ucumMetric("Ohm", "Ω", "Ohm"), 1, siUnit(DElectricResistance.dim))  #154 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #153 (line in Coconut source)
siemens: Unit[DElectricConductance] = mkUnitZ(  #156 (line in Coconut source)
    ucumMetric("S", "S", "Siemens"), 1, siUnit(DElectricConductance.dim))  #157 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #156 (line in Coconut source)
weber: Unit[DMagneticFlux] = mkUnitZ(  #159 (line in Coconut source)
    ucumMetric("Wb", "Wb", "Weber"), 1, siUnit(DMagneticFlux.dim))  #160 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #159 (line in Coconut source)
tesla: Unit[DMagneticFluxDensity] = mkUnitZ(  #162 (line in Coconut source)
    ucumMetric("T", "T", "Tesla"), 1, siUnit(DMagneticFluxDensity.dim))  #163 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #162 (line in Coconut source)
henry: Unit[DInductance] = mkUnitZ(  #165 (line in Coconut source)
    ucumMetric("H", "H", "Henry"), 1, siUnit(DInductance.dim))  #166 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #165 (line in Coconut source)
lumen: Unit[DLuminousFlux] = mkUnitZ(  #168 (line in Coconut source)
    ucumMetric("lm", "lm", "lumen"), 1, siUnit(DLuminousFlux.dim))  #169 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #168 (line in Coconut source)
lux: Unit[DIlluminance] = mkUnitZ(  #171 (line in Coconut source)
    ucumMetric("lx", "lx", "lux"), 1, siUnit(DIlluminance.dim))  #172 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #171 (line in Coconut source)
degreeCelsius: Unit[DCelsiusTemperature] = kelvin  #174 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #174 (line in Coconut source)
becquerel: Unit[DActivity] = mkUnitZ(  #175 (line in Coconut source)
    ucumMetric("Bq", "Bq", "Becquerel"), 1, siUnit(DActivity.dim))  #176 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #175 (line in Coconut source)
gray: Unit[DAbsorbedDose] = mkUnitZ(  #178 (line in Coconut source)
    ucumMetric("Gy", "Gy", "Gray"), 1, siUnit(DAbsorbedDose.dim))  #179 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #178 (line in Coconut source)
sievert: Unit[DDoseEquivalent] = mkUnitZ(  #181 (line in Coconut source)
    ucumMetric("Sv", "Sv", "Sievert"), 1, siUnit(DDoseEquivalent.dim))  #182 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #181 (line in Coconut source)
katal: Unit[DCatalyticActivity] = mkUnitZ(  #184 (line in Coconut source)
    ucumMetric("kat", "kat", "katal"), 1, siUnit(DCatalyticActivity.dim))  #185 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #184 (line in Coconut source)
minute: Unit[DTime] = mkUnitZ(ucum("min", "min", "minute"), 60, second)  #187 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #187 (line in Coconut source)
hour: Unit[DTime] = mkUnitZ(ucum("h", "h", "hour"), 60, minute)  #188 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #188 (line in Coconut source)
day: Unit[DTime] = mkUnitZ(ucum("d", "d", "day"), 24, hour)  #189 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #189 (line in Coconut source)
degree: Unit[DPlaneAngle] = mkUnitR(  #190 (line in Coconut source)
    ucum("deg", "°", "degree"), Exact(1, over(1, 1)) / 180, radian)  #191 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #190 (line in Coconut source)
degreeOfArc: Unit[DPlaneAngle] = degree  #193 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #193 (line in Coconut source)
arcminute: Unit[DPlaneAngle] = mkUnitR(  #194 (line in Coconut source)
    ucum("'", "'", "arcminute"), over(1, 60), degreeOfArc)  #195 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #194 (line in Coconut source)
minuteOfArc: Unit[DPlaneAngle] = arcminute  #197 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #197 (line in Coconut source)
arcsecond: Unit[DPlaneAngle] = mkUnitR(  #198 (line in Coconut source)
    ucum("''", "''", "arcsecond"), over(1, 60), minuteOfArc)  #199 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #198 (line in Coconut source)
secondOfArc: Unit[DPlaneAngle] = arcsecond  #201 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #201 (line in Coconut source)
hectare: Unit[DArea] = square(hecto(meter))  #202 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #202 (line in Coconut source)
litre: Unit[DVolume] = mkUnitQ(ucumMetric("L", "L", "litre"), 1, deci(meter)**3)  #203 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #203 (line in Coconut source)
liter: Unit[DVolume] = litre  #204 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #204 (line in Coconut source)
tonne: Unit[DMass] = mkUnitZ(ucumMetric("t", "t", "tonne"), 1000, siUnit(DMass.dim))  #205 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #205 (line in Coconut source)
metricTon: Unit[DMass] = tonne  #206 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #206 (line in Coconut source)
astronomicalUnit: Unit[DLength] = mkUnitZ(  #207 (line in Coconut source)
    ucum("au", "au", "astronomical unit"), 149597870700, meter)  #208 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #207 (line in Coconut source)


# Temperatures:


@_coconut_tco  #215 (line in Coconut source)
def fromDegreeCelsiusAbsolute(x: float) -> ThermodynamicTemperature[float]:  #215 (line in Coconut source)
    """
    fromDegreeCelsiusAbsolute :: Floating a => a -> ThermodynamicTemperature a
    -- a temperature, rather than a difference of temperatures, which degreeCelsius measures
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of(Quantity)(x + 273.15, degreeCelsius.dim)  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromDegreeCelsiusAbsolute)  #215 (line in Coconut source)


def toDegreeCelsiusAbsolute(x: ThermodynamicTemperature[float]) -> float:  #223 (line in Coconut source)
    """
    toDegreeCelsiusAbsolute :: Floating a => ThermodynamicTemperature a -> a
    """  #226 (line in Coconut source)
    return numberOf(x, degreeCelsius) - 273.15  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toDegreeCelsiusAbsolute)  #223 (line in Coconut source)


__all__ = [  #230 (line in Coconut source)
    "applyPrefix",  #231 (line in Coconut source)
    "deca",  #232 (line in Coconut source)
    "deka",  #233 (line in Coconut source)
    "hecto",  #234 (line in Coconut source)
    "kilo",  #235 (line in Coconut source)
    "mega",  #236 (line in Coconut source)
    "giga",  #237 (line in Coconut source)
    "tera",  #238 (line in Coconut source)
    "peta",  #239 (line in Coconut source)
    "exa",  #240 (line in Coconut source)
    "zetta",  #241 (line in Coconut source)
    "yotta",  #242 (line in Coconut source)
    "ronna",  #243 (line in Coconut source)
    "quetta",  #244 (line in Coconut source)
    "deci",  #245 (line in Coconut source)
    "centi",  #246 (line in Coconut source)
    "milli",  #247 (line in Coconut source)
    "micro",  #248 (line in Coconut source)
    "nano",  #249 (line in Coconut source)
    "pico",  #250 (line in Coconut source)
    "femto",  #251 (line in Coconut source)
    "atto",  #252 (line in Coconut source)
    "zepto",  #253 (line in Coconut source)
    "yocto",  #254 (line in Coconut source)
    "ronto",  #255 (line in Coconut source)
    "quecto",  #256 (line in Coconut source)
    "metre",  #257 (line in Coconut source)
    "meter",  #258 (line in Coconut source)
    "gram",  #259 (line in Coconut source)
    "second",  #260 (line in Coconut source)
    "ampere",  #261 (line in Coconut source)
    "kelvin",  #262 (line in Coconut source)
    "mole",  #263 (line in Coconut source)
    "candela",  #264 (line in Coconut source)
    "radian",  #265 (line in Coconut source)
    "steradian",  #266 (line in Coconut source)
    "hertz",  #267 (line in Coconut source)
    "newton",  #268 (line in Coconut source)
    "pascal",  #269 (line in Coconut source)
    "joule",  #270 (line in Coconut source)
    "watt",  #271 (line in Coconut source)
    "coulomb",  #272 (line in Coconut source)
    "volt",  #273 (line in Coconut source)
    "farad",  #274 (line in Coconut source)
    "ohm",  #275 (line in Coconut source)
    "siemens",  #276 (line in Coconut source)
    "weber",  #277 (line in Coconut source)
    "tesla",  #278 (line in Coconut source)
    "henry",  #279 (line in Coconut source)
    "lumen",  #280 (line in Coconut source)
    "lux",  #281 (line in Coconut source)
    "degreeCelsius",  #282 (line in Coconut source)
    "becquerel",  #283 (line in Coconut source)
    "gray",  #284 (line in Coconut source)
    "sievert",  #285 (line in Coconut source)
    "katal",  #286 (line in Coconut source)
    "minute",  #287 (line in Coconut source)
    "hour",  #288 (line in Coconut source)
    "day",  #289 (line in Coconut source)
    "degree",  #290 (line in Coconut source)
    "degreeOfArc",  #291 (line in Coconut source)
    "arcminute",  #292 (line in Coconut source)
    "minuteOfArc",  #293 (line in Coconut source)
    "arcsecond",  #294 (line in Coconut source)
    "secondOfArc",  #295 (line in Coconut source)
    "hectare",  #296 (line in Coconut source)
    "litre",  #297 (line in Coconut source)
    "liter",  #298 (line in Coconut source)
    "tonne",  #299 (line in Coconut source)
    "metricTon",  #300 (line in Coconut source)
    "astronomicalUnit",  #301 (line in Coconut source)
    "fromDegreeCelsiusAbsolute",  #302 (line in Coconut source)
    "toDegreeCelsiusAbsolute"]  #303 (line in Coconut source)

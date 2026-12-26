#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8b64f0b2

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Numeric/Units/Dimensional/Quantities.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric.Units.Dimensional.Quantities (the dimensional package): the names of
quantities and of their dimensions.

    def weight(m: Mass[float]) -> Force[float] = m * gee

A Force[A] is a Quantity[DForce, A]. Haskell's type checker works out that
DForce is DMass * DAcceleration; here, a product has any dimension as far as
pyright knows, and it's checked when it's added to something, compared, or
promoted (promoteQuantity) at runtime.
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.Numeric.Units.Dimensional.Dimensions import DAmountOfSubstance  #15 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DElectricCurrent  #15 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import Dim  #15 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import Dimension  #15 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DLength  #15 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DLuminousIntensity  #15 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DMass  #15 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DOne  #15 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DThermodynamicTemperature  #15 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DTime  #15 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Internal import Dimensionless  #27 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Internal import Quantity  #27 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Internal import Unit  #27 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #29 (line in Coconut source)
if TYPE_CHECKING:  #29 (line in Coconut source)
    Length = _coconut.TypeAliasType("Length", 'Quantity[DLength, _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    Length = _coconut_type_alias('Length', 'Quantity[DLength, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #29 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #30 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    Mass = _coconut.TypeAliasType("Mass", 'Quantity[DMass, _coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    Mass = _coconut_type_alias('Mass', 'Quantity[DMass, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #30 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #31 (line in Coconut source)
if TYPE_CHECKING:  #31 (line in Coconut source)
    Time = _coconut.TypeAliasType("Time", 'Quantity[DTime, _coconut_typevar_A_2]', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    Time = _coconut_type_alias('Time', 'Quantity[DTime, _coconut_typevar_A_2]', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #31 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #32 (line in Coconut source)
if TYPE_CHECKING:  #32 (line in Coconut source)
    ElectricCurrent = _coconut.TypeAliasType("ElectricCurrent", 'Quantity[DElectricCurrent, _coconut_typevar_A_3]', type_params=(_coconut_typevar_A_3,))  # type: _coconut.typing.TypeAlias  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    ElectricCurrent = _coconut_type_alias('ElectricCurrent', 'Quantity[DElectricCurrent, _coconut_typevar_A_3]', _coconut.globals(), None, None, (_coconut_typevar_A_3,))  #32 (line in Coconut source)

_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #33 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    ThermodynamicTemperature = _coconut.TypeAliasType("ThermodynamicTemperature", 'Quantity[DThermodynamicTemperature, _coconut_typevar_A_4]', type_params=(_coconut_typevar_A_4,))  # type: _coconut.typing.TypeAlias  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    ThermodynamicTemperature = _coconut_type_alias('ThermodynamicTemperature', 'Quantity[DThermodynamicTemperature, _coconut_typevar_A_4]', _coconut.globals(), None, None, (_coconut_typevar_A_4,))  #33 (line in Coconut source)

_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #34 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    AmountOfSubstance = _coconut.TypeAliasType("AmountOfSubstance", 'Quantity[DAmountOfSubstance, _coconut_typevar_A_5]', type_params=(_coconut_typevar_A_5,))  # type: _coconut.typing.TypeAlias  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    AmountOfSubstance = _coconut_type_alias('AmountOfSubstance', 'Quantity[DAmountOfSubstance, _coconut_typevar_A_5]', _coconut.globals(), None, None, (_coconut_typevar_A_5,))  #34 (line in Coconut source)

_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #35 (line in Coconut source)
if TYPE_CHECKING:  #35 (line in Coconut source)
    LuminousIntensity = _coconut.TypeAliasType("LuminousIntensity", 'Quantity[DLuminousIntensity, _coconut_typevar_A_6]', type_params=(_coconut_typevar_A_6,))  # type: _coconut.typing.TypeAlias  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    LuminousIntensity = _coconut_type_alias('LuminousIntensity', 'Quantity[DLuminousIntensity, _coconut_typevar_A_6]', _coconut.globals(), None, None, (_coconut_typevar_A_6,))  #35 (line in Coconut source)



class DArea(Dimension):  #38 (line in Coconut source)
    dim = Dim(length=2)  #39 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #42 (line in Coconut source)
if TYPE_CHECKING:  #42 (line in Coconut source)
    Area = _coconut.TypeAliasType("Area", 'Quantity[DArea, _coconut_typevar_A_7]', type_params=(_coconut_typevar_A_7,))  # type: _coconut.typing.TypeAlias  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    Area = _coconut_type_alias('Area', 'Quantity[DArea, _coconut_typevar_A_7]', _coconut.globals(), None, None, (_coconut_typevar_A_7,))  #42 (line in Coconut source)



class DVolume(Dimension):  #45 (line in Coconut source)
    dim = Dim(length=3)  #46 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #49 (line in Coconut source)
if TYPE_CHECKING:  #49 (line in Coconut source)
    Volume = _coconut.TypeAliasType("Volume", 'Quantity[DVolume, _coconut_typevar_A_8]', type_params=(_coconut_typevar_A_8,))  # type: _coconut.typing.TypeAlias  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    Volume = _coconut_type_alias('Volume', 'Quantity[DVolume, _coconut_typevar_A_8]', _coconut.globals(), None, None, (_coconut_typevar_A_8,))  #49 (line in Coconut source)



class DVelocity(Dimension):  #52 (line in Coconut source)
    dim = Dim(length=1, time=-1)  #53 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #56 (line in Coconut source)
if TYPE_CHECKING:  #56 (line in Coconut source)
    Velocity = _coconut.TypeAliasType("Velocity", 'Quantity[DVelocity, _coconut_typevar_A_9]', type_params=(_coconut_typevar_A_9,))  # type: _coconut.typing.TypeAlias  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    Velocity = _coconut_type_alias('Velocity', 'Quantity[DVelocity, _coconut_typevar_A_9]', _coconut.globals(), None, None, (_coconut_typevar_A_9,))  #56 (line in Coconut source)



class DAcceleration(Dimension):  #59 (line in Coconut source)
    dim = Dim(length=1, time=-2)  #60 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #63 (line in Coconut source)
if TYPE_CHECKING:  #63 (line in Coconut source)
    Acceleration = _coconut.TypeAliasType("Acceleration", 'Quantity[DAcceleration, _coconut_typevar_A_10]', type_params=(_coconut_typevar_A_10,))  # type: _coconut.typing.TypeAlias  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    Acceleration = _coconut_type_alias('Acceleration', 'Quantity[DAcceleration, _coconut_typevar_A_10]', _coconut.globals(), None, None, (_coconut_typevar_A_10,))  #63 (line in Coconut source)



class DWaveNumber(Dimension):  #66 (line in Coconut source)
    dim = Dim(length=-1)  #67 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #70 (line in Coconut source)
if TYPE_CHECKING:  #70 (line in Coconut source)
    WaveNumber = _coconut.TypeAliasType("WaveNumber", 'Quantity[DWaveNumber, _coconut_typevar_A_11]', type_params=(_coconut_typevar_A_11,))  # type: _coconut.typing.TypeAlias  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    WaveNumber = _coconut_type_alias('WaveNumber', 'Quantity[DWaveNumber, _coconut_typevar_A_11]', _coconut.globals(), None, None, (_coconut_typevar_A_11,))  #70 (line in Coconut source)



class DMassDensity(Dimension):  #73 (line in Coconut source)
    dim = Dim(length=-3, mass=1)  #74 (line in Coconut source)


DDensity = DMassDensity  #77 (line in Coconut source)
_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #78 (line in Coconut source)
if TYPE_CHECKING:  #78 (line in Coconut source)
    MassDensity = _coconut.TypeAliasType("MassDensity", 'Quantity[DMassDensity, _coconut_typevar_A_12]', type_params=(_coconut_typevar_A_12,))  # type: _coconut.typing.TypeAlias  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    MassDensity = _coconut_type_alias('MassDensity', 'Quantity[DMassDensity, _coconut_typevar_A_12]', _coconut.globals(), None, None, (_coconut_typevar_A_12,))  #78 (line in Coconut source)

_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #79 (line in Coconut source)
if TYPE_CHECKING:  #79 (line in Coconut source)
    Density = _coconut.TypeAliasType("Density", 'MassDensity[_coconut_typevar_A_13]', type_params=(_coconut_typevar_A_13,))  # type: _coconut.typing.TypeAlias  #79 (line in Coconut source)
else:  #79 (line in Coconut source)
    Density = _coconut_type_alias('Density', 'MassDensity[_coconut_typevar_A_13]', _coconut.globals(), None, None, (_coconut_typevar_A_13,))  #79 (line in Coconut source)



class DSpecificVolume(Dimension):  #82 (line in Coconut source)
    dim = Dim(length=3, mass=-1)  #83 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #86 (line in Coconut source)
if TYPE_CHECKING:  #86 (line in Coconut source)
    SpecificVolume = _coconut.TypeAliasType("SpecificVolume", 'Quantity[DSpecificVolume, _coconut_typevar_A_14]', type_params=(_coconut_typevar_A_14,))  # type: _coconut.typing.TypeAlias  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    SpecificVolume = _coconut_type_alias('SpecificVolume', 'Quantity[DSpecificVolume, _coconut_typevar_A_14]', _coconut.globals(), None, None, (_coconut_typevar_A_14,))  #86 (line in Coconut source)



class DCurrentDensity(Dimension):  #89 (line in Coconut source)
    dim = Dim(length=-2, electricCurrent=1)  #90 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #93 (line in Coconut source)
if TYPE_CHECKING:  #93 (line in Coconut source)
    CurrentDensity = _coconut.TypeAliasType("CurrentDensity", 'Quantity[DCurrentDensity, _coconut_typevar_A_15]', type_params=(_coconut_typevar_A_15,))  # type: _coconut.typing.TypeAlias  #93 (line in Coconut source)
else:  #93 (line in Coconut source)
    CurrentDensity = _coconut_type_alias('CurrentDensity', 'Quantity[DCurrentDensity, _coconut_typevar_A_15]', _coconut.globals(), None, None, (_coconut_typevar_A_15,))  #93 (line in Coconut source)



class DMagneticFieldStrength(Dimension):  #96 (line in Coconut source)
    dim = Dim(length=-1, electricCurrent=1)  #97 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #100 (line in Coconut source)
if TYPE_CHECKING:  #100 (line in Coconut source)
    MagneticFieldStrength = _coconut.TypeAliasType("MagneticFieldStrength", 'Quantity[DMagneticFieldStrength, _coconut_typevar_A_16]', type_params=(_coconut_typevar_A_16,))  # type: _coconut.typing.TypeAlias  #100 (line in Coconut source)
else:  #100 (line in Coconut source)
    MagneticFieldStrength = _coconut_type_alias('MagneticFieldStrength', 'Quantity[DMagneticFieldStrength, _coconut_typevar_A_16]', _coconut.globals(), None, None, (_coconut_typevar_A_16,))  #100 (line in Coconut source)



class DAmountOfSubstanceConcentration(Dimension):  #103 (line in Coconut source)
    dim = Dim(length=-3, amountOfSubstance=1)  #104 (line in Coconut source)


DConcentration = DAmountOfSubstanceConcentration  #107 (line in Coconut source)
_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #108 (line in Coconut source)
if TYPE_CHECKING:  #108 (line in Coconut source)
    AmountOfSubstanceConcentration = _coconut.TypeAliasType("AmountOfSubstanceConcentration", 'Quantity[DAmountOfSubstanceConcentration, _coconut_typevar_A_17]', type_params=(_coconut_typevar_A_17,))  # type: _coconut.typing.TypeAlias  #108 (line in Coconut source)
else:  #108 (line in Coconut source)
    AmountOfSubstanceConcentration = _coconut_type_alias('AmountOfSubstanceConcentration', 'Quantity[DAmountOfSubstanceConcentration, _coconut_typevar_A_17]', _coconut.globals(), None, None, (_coconut_typevar_A_17,))  #108 (line in Coconut source)

_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #109 (line in Coconut source)
if TYPE_CHECKING:  #109 (line in Coconut source)
    Concentration = _coconut.TypeAliasType("Concentration", 'AmountOfSubstanceConcentration[_coconut_typevar_A_18]', type_params=(_coconut_typevar_A_18,))  # type: _coconut.typing.TypeAlias  #109 (line in Coconut source)
else:  #109 (line in Coconut source)
    Concentration = _coconut_type_alias('Concentration', 'AmountOfSubstanceConcentration[_coconut_typevar_A_18]', _coconut.globals(), None, None, (_coconut_typevar_A_18,))  #109 (line in Coconut source)



class DLuminance(Dimension):  #112 (line in Coconut source)
    dim = Dim(length=-2, luminousIntensity=1)  #113 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #116 (line in Coconut source)
if TYPE_CHECKING:  #116 (line in Coconut source)
    Luminance = _coconut.TypeAliasType("Luminance", 'Quantity[DLuminance, _coconut_typevar_A_19]', type_params=(_coconut_typevar_A_19,))  # type: _coconut.typing.TypeAlias  #116 (line in Coconut source)
else:  #116 (line in Coconut source)
    Luminance = _coconut_type_alias('Luminance', 'Quantity[DLuminance, _coconut_typevar_A_19]', _coconut.globals(), None, None, (_coconut_typevar_A_19,))  #116 (line in Coconut source)

DPlaneAngle = DOne  #117 (line in Coconut source)
_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #118 (line in Coconut source)
if TYPE_CHECKING:  #118 (line in Coconut source)
    PlaneAngle = _coconut.TypeAliasType("PlaneAngle", 'Dimensionless[_coconut_typevar_A_20]', type_params=(_coconut_typevar_A_20,))  # type: _coconut.typing.TypeAlias  #118 (line in Coconut source)
else:  #118 (line in Coconut source)
    PlaneAngle = _coconut_type_alias('PlaneAngle', 'Dimensionless[_coconut_typevar_A_20]', _coconut.globals(), None, None, (_coconut_typevar_A_20,))  #118 (line in Coconut source)

DSolidAngle = DOne  #119 (line in Coconut source)
_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #120 (line in Coconut source)
if TYPE_CHECKING:  #120 (line in Coconut source)
    SolidAngle = _coconut.TypeAliasType("SolidAngle", 'Dimensionless[_coconut_typevar_A_21]', type_params=(_coconut_typevar_A_21,))  # type: _coconut.typing.TypeAlias  #120 (line in Coconut source)
else:  #120 (line in Coconut source)
    SolidAngle = _coconut_type_alias('SolidAngle', 'Dimensionless[_coconut_typevar_A_21]', _coconut.globals(), None, None, (_coconut_typevar_A_21,))  #120 (line in Coconut source)



class DFrequency(Dimension):  #123 (line in Coconut source)
    dim = Dim(time=-1)  #124 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #127 (line in Coconut source)
if TYPE_CHECKING:  #127 (line in Coconut source)
    Frequency = _coconut.TypeAliasType("Frequency", 'Quantity[DFrequency, _coconut_typevar_A_22]', type_params=(_coconut_typevar_A_22,))  # type: _coconut.typing.TypeAlias  #127 (line in Coconut source)
else:  #127 (line in Coconut source)
    Frequency = _coconut_type_alias('Frequency', 'Quantity[DFrequency, _coconut_typevar_A_22]', _coconut.globals(), None, None, (_coconut_typevar_A_22,))  #127 (line in Coconut source)



class DForce(Dimension):  #130 (line in Coconut source)
    dim = Dim(length=1, mass=1, time=-2)  #131 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #134 (line in Coconut source)
if TYPE_CHECKING:  #134 (line in Coconut source)
    Force = _coconut.TypeAliasType("Force", 'Quantity[DForce, _coconut_typevar_A_23]', type_params=(_coconut_typevar_A_23,))  # type: _coconut.typing.TypeAlias  #134 (line in Coconut source)
else:  #134 (line in Coconut source)
    Force = _coconut_type_alias('Force', 'Quantity[DForce, _coconut_typevar_A_23]', _coconut.globals(), None, None, (_coconut_typevar_A_23,))  #134 (line in Coconut source)



class DPressure(Dimension):  #137 (line in Coconut source)
    dim = Dim(length=-1, mass=1, time=-2)  #138 (line in Coconut source)


DStress = DPressure  #141 (line in Coconut source)
_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #142 (line in Coconut source)
if TYPE_CHECKING:  #142 (line in Coconut source)
    Pressure = _coconut.TypeAliasType("Pressure", 'Quantity[DPressure, _coconut_typevar_A_24]', type_params=(_coconut_typevar_A_24,))  # type: _coconut.typing.TypeAlias  #142 (line in Coconut source)
else:  #142 (line in Coconut source)
    Pressure = _coconut_type_alias('Pressure', 'Quantity[DPressure, _coconut_typevar_A_24]', _coconut.globals(), None, None, (_coconut_typevar_A_24,))  #142 (line in Coconut source)

_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #143 (line in Coconut source)
if TYPE_CHECKING:  #143 (line in Coconut source)
    Stress = _coconut.TypeAliasType("Stress", 'Quantity[DStress, _coconut_typevar_A_25]', type_params=(_coconut_typevar_A_25,))  # type: _coconut.typing.TypeAlias  #143 (line in Coconut source)
else:  #143 (line in Coconut source)
    Stress = _coconut_type_alias('Stress', 'Quantity[DStress, _coconut_typevar_A_25]', _coconut.globals(), None, None, (_coconut_typevar_A_25,))  #143 (line in Coconut source)



class DEnergy(Dimension):  #146 (line in Coconut source)
    dim = Dim(length=2, mass=1, time=-2)  #147 (line in Coconut source)


DWork = DEnergy  #150 (line in Coconut source)
DQuantityOfHeat = DEnergy  #151 (line in Coconut source)
_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #152 (line in Coconut source)
if TYPE_CHECKING:  #152 (line in Coconut source)
    Energy = _coconut.TypeAliasType("Energy", 'Quantity[DEnergy, _coconut_typevar_A_26]', type_params=(_coconut_typevar_A_26,))  # type: _coconut.typing.TypeAlias  #152 (line in Coconut source)
else:  #152 (line in Coconut source)
    Energy = _coconut_type_alias('Energy', 'Quantity[DEnergy, _coconut_typevar_A_26]', _coconut.globals(), None, None, (_coconut_typevar_A_26,))  #152 (line in Coconut source)

_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #153 (line in Coconut source)
if TYPE_CHECKING:  #153 (line in Coconut source)
    Work = _coconut.TypeAliasType("Work", 'Quantity[DWork, _coconut_typevar_A_27]', type_params=(_coconut_typevar_A_27,))  # type: _coconut.typing.TypeAlias  #153 (line in Coconut source)
else:  #153 (line in Coconut source)
    Work = _coconut_type_alias('Work', 'Quantity[DWork, _coconut_typevar_A_27]', _coconut.globals(), None, None, (_coconut_typevar_A_27,))  #153 (line in Coconut source)

_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #154 (line in Coconut source)
if TYPE_CHECKING:  #154 (line in Coconut source)
    QuantityOfHeat = _coconut.TypeAliasType("QuantityOfHeat", 'Quantity[DQuantityOfHeat, _coconut_typevar_A_28]', type_params=(_coconut_typevar_A_28,))  # type: _coconut.typing.TypeAlias  #154 (line in Coconut source)
else:  #154 (line in Coconut source)
    QuantityOfHeat = _coconut_type_alias('QuantityOfHeat', 'Quantity[DQuantityOfHeat, _coconut_typevar_A_28]', _coconut.globals(), None, None, (_coconut_typevar_A_28,))  #154 (line in Coconut source)



class DPower(Dimension):  #157 (line in Coconut source)
    dim = Dim(length=2, mass=1, time=-3)  #158 (line in Coconut source)


DRadiantFlux = DPower  #161 (line in Coconut source)
_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #162 (line in Coconut source)
if TYPE_CHECKING:  #162 (line in Coconut source)
    Power = _coconut.TypeAliasType("Power", 'Quantity[DPower, _coconut_typevar_A_29]', type_params=(_coconut_typevar_A_29,))  # type: _coconut.typing.TypeAlias  #162 (line in Coconut source)
else:  #162 (line in Coconut source)
    Power = _coconut_type_alias('Power', 'Quantity[DPower, _coconut_typevar_A_29]', _coconut.globals(), None, None, (_coconut_typevar_A_29,))  #162 (line in Coconut source)

_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #163 (line in Coconut source)
if TYPE_CHECKING:  #163 (line in Coconut source)
    RadiantFlux = _coconut.TypeAliasType("RadiantFlux", 'Quantity[DRadiantFlux, _coconut_typevar_A_30]', type_params=(_coconut_typevar_A_30,))  # type: _coconut.typing.TypeAlias  #163 (line in Coconut source)
else:  #163 (line in Coconut source)
    RadiantFlux = _coconut_type_alias('RadiantFlux', 'Quantity[DRadiantFlux, _coconut_typevar_A_30]', _coconut.globals(), None, None, (_coconut_typevar_A_30,))  #163 (line in Coconut source)



class DElectricCharge(Dimension):  #166 (line in Coconut source)
    dim = Dim(time=1, electricCurrent=1)  #167 (line in Coconut source)


DQuantityOfElectricity = DElectricCharge  #170 (line in Coconut source)
_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #171 (line in Coconut source)
if TYPE_CHECKING:  #171 (line in Coconut source)
    ElectricCharge = _coconut.TypeAliasType("ElectricCharge", 'Quantity[DElectricCharge, _coconut_typevar_A_31]', type_params=(_coconut_typevar_A_31,))  # type: _coconut.typing.TypeAlias  #171 (line in Coconut source)
else:  #171 (line in Coconut source)
    ElectricCharge = _coconut_type_alias('ElectricCharge', 'Quantity[DElectricCharge, _coconut_typevar_A_31]', _coconut.globals(), None, None, (_coconut_typevar_A_31,))  #171 (line in Coconut source)

_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #172 (line in Coconut source)
if TYPE_CHECKING:  #172 (line in Coconut source)
    QuantityOfElectricity = _coconut.TypeAliasType("QuantityOfElectricity", 'Quantity[DQuantityOfElectricity, _coconut_typevar_A_32]', type_params=(_coconut_typevar_A_32,))  # type: _coconut.typing.TypeAlias  #172 (line in Coconut source)
else:  #172 (line in Coconut source)
    QuantityOfElectricity = _coconut_type_alias('QuantityOfElectricity', 'Quantity[DQuantityOfElectricity, _coconut_typevar_A_32]', _coconut.globals(), None, None, (_coconut_typevar_A_32,))  #172 (line in Coconut source)



class DElectricPotential(Dimension):  #175 (line in Coconut source)
    dim = Dim(length=2, mass=1, time=-3, electricCurrent=-1)  #176 (line in Coconut source)


DPotentialDifference = DElectricPotential  #179 (line in Coconut source)
DElectromotiveForce = DElectricPotential  #180 (line in Coconut source)
_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #181 (line in Coconut source)
if TYPE_CHECKING:  #181 (line in Coconut source)
    ElectricPotential = _coconut.TypeAliasType("ElectricPotential", 'Quantity[DElectricPotential, _coconut_typevar_A_33]', type_params=(_coconut_typevar_A_33,))  # type: _coconut.typing.TypeAlias  #181 (line in Coconut source)
else:  #181 (line in Coconut source)
    ElectricPotential = _coconut_type_alias('ElectricPotential', 'Quantity[DElectricPotential, _coconut_typevar_A_33]', _coconut.globals(), None, None, (_coconut_typevar_A_33,))  #181 (line in Coconut source)

_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #182 (line in Coconut source)
if TYPE_CHECKING:  #182 (line in Coconut source)
    PotentialDifference = _coconut.TypeAliasType("PotentialDifference", 'Quantity[DPotentialDifference, _coconut_typevar_A_34]', type_params=(_coconut_typevar_A_34,))  # type: _coconut.typing.TypeAlias  #182 (line in Coconut source)
else:  #182 (line in Coconut source)
    PotentialDifference = _coconut_type_alias('PotentialDifference', 'Quantity[DPotentialDifference, _coconut_typevar_A_34]', _coconut.globals(), None, None, (_coconut_typevar_A_34,))  #182 (line in Coconut source)

_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #183 (line in Coconut source)
if TYPE_CHECKING:  #183 (line in Coconut source)
    ElectromotiveForce = _coconut.TypeAliasType("ElectromotiveForce", 'Quantity[DElectromotiveForce, _coconut_typevar_A_35]', type_params=(_coconut_typevar_A_35,))  # type: _coconut.typing.TypeAlias  #183 (line in Coconut source)
else:  #183 (line in Coconut source)
    ElectromotiveForce = _coconut_type_alias('ElectromotiveForce', 'Quantity[DElectromotiveForce, _coconut_typevar_A_35]', _coconut.globals(), None, None, (_coconut_typevar_A_35,))  #183 (line in Coconut source)



class DCapacitance(Dimension):  #186 (line in Coconut source)
    dim = Dim(length=-2, mass=-1, time=4, electricCurrent=2)  #187 (line in Coconut source)


_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #190 (line in Coconut source)
if TYPE_CHECKING:  #190 (line in Coconut source)
    Capacitance = _coconut.TypeAliasType("Capacitance", 'Quantity[DCapacitance, _coconut_typevar_A_36]', type_params=(_coconut_typevar_A_36,))  # type: _coconut.typing.TypeAlias  #190 (line in Coconut source)
else:  #190 (line in Coconut source)
    Capacitance = _coconut_type_alias('Capacitance', 'Quantity[DCapacitance, _coconut_typevar_A_36]', _coconut.globals(), None, None, (_coconut_typevar_A_36,))  #190 (line in Coconut source)



class DElectricResistance(Dimension):  #193 (line in Coconut source)
    dim = Dim(length=2, mass=1, time=-3, electricCurrent=-2)  #194 (line in Coconut source)


_coconut_typevar_A_37 = _coconut.typing.TypeVar("_coconut_typevar_A_37", infer_variance=True)  #197 (line in Coconut source)
if TYPE_CHECKING:  #197 (line in Coconut source)
    ElectricResistance = _coconut.TypeAliasType("ElectricResistance", 'Quantity[DElectricResistance, _coconut_typevar_A_37]', type_params=(_coconut_typevar_A_37,))  # type: _coconut.typing.TypeAlias  #197 (line in Coconut source)
else:  #197 (line in Coconut source)
    ElectricResistance = _coconut_type_alias('ElectricResistance', 'Quantity[DElectricResistance, _coconut_typevar_A_37]', _coconut.globals(), None, None, (_coconut_typevar_A_37,))  #197 (line in Coconut source)



class DElectricConductance(Dimension):  #200 (line in Coconut source)
    dim = Dim(length=-2, mass=-1, time=3, electricCurrent=2)  #201 (line in Coconut source)


_coconut_typevar_A_38 = _coconut.typing.TypeVar("_coconut_typevar_A_38", infer_variance=True)  #204 (line in Coconut source)
if TYPE_CHECKING:  #204 (line in Coconut source)
    ElectricConductance = _coconut.TypeAliasType("ElectricConductance", 'Quantity[DElectricConductance, _coconut_typevar_A_38]', type_params=(_coconut_typevar_A_38,))  # type: _coconut.typing.TypeAlias  #204 (line in Coconut source)
else:  #204 (line in Coconut source)
    ElectricConductance = _coconut_type_alias('ElectricConductance', 'Quantity[DElectricConductance, _coconut_typevar_A_38]', _coconut.globals(), None, None, (_coconut_typevar_A_38,))  #204 (line in Coconut source)



class DMagneticFlux(Dimension):  #207 (line in Coconut source)
    dim = Dim(length=2, mass=1, time=-2, electricCurrent=-1)  #208 (line in Coconut source)


_coconut_typevar_A_39 = _coconut.typing.TypeVar("_coconut_typevar_A_39", infer_variance=True)  #211 (line in Coconut source)
if TYPE_CHECKING:  #211 (line in Coconut source)
    MagneticFlux = _coconut.TypeAliasType("MagneticFlux", 'Quantity[DMagneticFlux, _coconut_typevar_A_39]', type_params=(_coconut_typevar_A_39,))  # type: _coconut.typing.TypeAlias  #211 (line in Coconut source)
else:  #211 (line in Coconut source)
    MagneticFlux = _coconut_type_alias('MagneticFlux', 'Quantity[DMagneticFlux, _coconut_typevar_A_39]', _coconut.globals(), None, None, (_coconut_typevar_A_39,))  #211 (line in Coconut source)



class DMagneticFluxDensity(Dimension):  #214 (line in Coconut source)
    dim = Dim(mass=1, time=-2, electricCurrent=-1)  #215 (line in Coconut source)


_coconut_typevar_A_40 = _coconut.typing.TypeVar("_coconut_typevar_A_40", infer_variance=True)  #218 (line in Coconut source)
if TYPE_CHECKING:  #218 (line in Coconut source)
    MagneticFluxDensity = _coconut.TypeAliasType("MagneticFluxDensity", 'Quantity[DMagneticFluxDensity, _coconut_typevar_A_40]', type_params=(_coconut_typevar_A_40,))  # type: _coconut.typing.TypeAlias  #218 (line in Coconut source)
else:  #218 (line in Coconut source)
    MagneticFluxDensity = _coconut_type_alias('MagneticFluxDensity', 'Quantity[DMagneticFluxDensity, _coconut_typevar_A_40]', _coconut.globals(), None, None, (_coconut_typevar_A_40,))  #218 (line in Coconut source)



class DInductance(Dimension):  #221 (line in Coconut source)
    dim = Dim(length=2, mass=1, time=-2, electricCurrent=-2)  #222 (line in Coconut source)


_coconut_typevar_A_41 = _coconut.typing.TypeVar("_coconut_typevar_A_41", infer_variance=True)  #225 (line in Coconut source)
if TYPE_CHECKING:  #225 (line in Coconut source)
    Inductance = _coconut.TypeAliasType("Inductance", 'Quantity[DInductance, _coconut_typevar_A_41]', type_params=(_coconut_typevar_A_41,))  # type: _coconut.typing.TypeAlias  #225 (line in Coconut source)
else:  #225 (line in Coconut source)
    Inductance = _coconut_type_alias('Inductance', 'Quantity[DInductance, _coconut_typevar_A_41]', _coconut.globals(), None, None, (_coconut_typevar_A_41,))  #225 (line in Coconut source)

DLuminousFlux = DLuminousIntensity  #226 (line in Coconut source)
_coconut_typevar_A_42 = _coconut.typing.TypeVar("_coconut_typevar_A_42", infer_variance=True)  #227 (line in Coconut source)
if TYPE_CHECKING:  #227 (line in Coconut source)
    LuminousFlux = _coconut.TypeAliasType("LuminousFlux", 'Quantity[DLuminousFlux, _coconut_typevar_A_42]', type_params=(_coconut_typevar_A_42,))  # type: _coconut.typing.TypeAlias  #227 (line in Coconut source)
else:  #227 (line in Coconut source)
    LuminousFlux = _coconut_type_alias('LuminousFlux', 'Quantity[DLuminousFlux, _coconut_typevar_A_42]', _coconut.globals(), None, None, (_coconut_typevar_A_42,))  #227 (line in Coconut source)



class DIlluminance(Dimension):  #230 (line in Coconut source)
    dim = Dim(length=-2, luminousIntensity=1)  #231 (line in Coconut source)


_coconut_typevar_A_43 = _coconut.typing.TypeVar("_coconut_typevar_A_43", infer_variance=True)  #234 (line in Coconut source)
if TYPE_CHECKING:  #234 (line in Coconut source)
    Illuminance = _coconut.TypeAliasType("Illuminance", 'Quantity[DIlluminance, _coconut_typevar_A_43]', type_params=(_coconut_typevar_A_43,))  # type: _coconut.typing.TypeAlias  #234 (line in Coconut source)
else:  #234 (line in Coconut source)
    Illuminance = _coconut_type_alias('Illuminance', 'Quantity[DIlluminance, _coconut_typevar_A_43]', _coconut.globals(), None, None, (_coconut_typevar_A_43,))  #234 (line in Coconut source)

DCelsiusTemperature = DThermodynamicTemperature  #235 (line in Coconut source)
_coconut_typevar_A_44 = _coconut.typing.TypeVar("_coconut_typevar_A_44", infer_variance=True)  #236 (line in Coconut source)
if TYPE_CHECKING:  #236 (line in Coconut source)
    CelsiusTemperature = _coconut.TypeAliasType("CelsiusTemperature", 'Quantity[DCelsiusTemperature, _coconut_typevar_A_44]', type_params=(_coconut_typevar_A_44,))  # type: _coconut.typing.TypeAlias  #236 (line in Coconut source)
else:  #236 (line in Coconut source)
    CelsiusTemperature = _coconut_type_alias('CelsiusTemperature', 'Quantity[DCelsiusTemperature, _coconut_typevar_A_44]', _coconut.globals(), None, None, (_coconut_typevar_A_44,))  #236 (line in Coconut source)

DActivity = DFrequency  #237 (line in Coconut source)
_coconut_typevar_A_45 = _coconut.typing.TypeVar("_coconut_typevar_A_45", infer_variance=True)  #238 (line in Coconut source)
if TYPE_CHECKING:  #238 (line in Coconut source)
    Activity = _coconut.TypeAliasType("Activity", 'Quantity[DActivity, _coconut_typevar_A_45]', type_params=(_coconut_typevar_A_45,))  # type: _coconut.typing.TypeAlias  #238 (line in Coconut source)
else:  #238 (line in Coconut source)
    Activity = _coconut_type_alias('Activity', 'Quantity[DActivity, _coconut_typevar_A_45]', _coconut.globals(), None, None, (_coconut_typevar_A_45,))  #238 (line in Coconut source)



class DAbsorbedDose(Dimension):  #241 (line in Coconut source)
    dim = Dim(length=2, time=-2)  #242 (line in Coconut source)


DSpecificEnergy = DAbsorbedDose  #245 (line in Coconut source)
DKerma = DAbsorbedDose  #246 (line in Coconut source)
_coconut_typevar_A_46 = _coconut.typing.TypeVar("_coconut_typevar_A_46", infer_variance=True)  #247 (line in Coconut source)
if TYPE_CHECKING:  #247 (line in Coconut source)
    AbsorbedDose = _coconut.TypeAliasType("AbsorbedDose", 'Quantity[DAbsorbedDose, _coconut_typevar_A_46]', type_params=(_coconut_typevar_A_46,))  # type: _coconut.typing.TypeAlias  #247 (line in Coconut source)
else:  #247 (line in Coconut source)
    AbsorbedDose = _coconut_type_alias('AbsorbedDose', 'Quantity[DAbsorbedDose, _coconut_typevar_A_46]', _coconut.globals(), None, None, (_coconut_typevar_A_46,))  #247 (line in Coconut source)

_coconut_typevar_A_47 = _coconut.typing.TypeVar("_coconut_typevar_A_47", infer_variance=True)  #248 (line in Coconut source)
if TYPE_CHECKING:  #248 (line in Coconut source)
    SpecificEnergy = _coconut.TypeAliasType("SpecificEnergy", 'Quantity[DSpecificEnergy, _coconut_typevar_A_47]', type_params=(_coconut_typevar_A_47,))  # type: _coconut.typing.TypeAlias  #248 (line in Coconut source)
else:  #248 (line in Coconut source)
    SpecificEnergy = _coconut_type_alias('SpecificEnergy', 'Quantity[DSpecificEnergy, _coconut_typevar_A_47]', _coconut.globals(), None, None, (_coconut_typevar_A_47,))  #248 (line in Coconut source)

_coconut_typevar_A_48 = _coconut.typing.TypeVar("_coconut_typevar_A_48", infer_variance=True)  #249 (line in Coconut source)
if TYPE_CHECKING:  #249 (line in Coconut source)
    Kerma = _coconut.TypeAliasType("Kerma", 'Quantity[DKerma, _coconut_typevar_A_48]', type_params=(_coconut_typevar_A_48,))  # type: _coconut.typing.TypeAlias  #249 (line in Coconut source)
else:  #249 (line in Coconut source)
    Kerma = _coconut_type_alias('Kerma', 'Quantity[DKerma, _coconut_typevar_A_48]', _coconut.globals(), None, None, (_coconut_typevar_A_48,))  #249 (line in Coconut source)

DDoseEquivalent = DAbsorbedDose  #250 (line in Coconut source)
DAmbientDoseEquivalent = DDoseEquivalent  #251 (line in Coconut source)
DDirectionalDoseEquivalent = DDoseEquivalent  #252 (line in Coconut source)
DPersonalDoseEquivalent = DDoseEquivalent  #253 (line in Coconut source)
DEquivalentDose = DDoseEquivalent  #254 (line in Coconut source)
_coconut_typevar_A_49 = _coconut.typing.TypeVar("_coconut_typevar_A_49", infer_variance=True)  #255 (line in Coconut source)
if TYPE_CHECKING:  #255 (line in Coconut source)
    DoseEquivalent = _coconut.TypeAliasType("DoseEquivalent", 'Quantity[DDoseEquivalent, _coconut_typevar_A_49]', type_params=(_coconut_typevar_A_49,))  # type: _coconut.typing.TypeAlias  #255 (line in Coconut source)
else:  #255 (line in Coconut source)
    DoseEquivalent = _coconut_type_alias('DoseEquivalent', 'Quantity[DDoseEquivalent, _coconut_typevar_A_49]', _coconut.globals(), None, None, (_coconut_typevar_A_49,))  #255 (line in Coconut source)

_coconut_typevar_A_50 = _coconut.typing.TypeVar("_coconut_typevar_A_50", infer_variance=True)  #256 (line in Coconut source)
if TYPE_CHECKING:  #256 (line in Coconut source)
    AmbientDoseEquivalent = _coconut.TypeAliasType("AmbientDoseEquivalent", 'DoseEquivalent[_coconut_typevar_A_50]', type_params=(_coconut_typevar_A_50,))  # type: _coconut.typing.TypeAlias  #256 (line in Coconut source)
else:  #256 (line in Coconut source)
    AmbientDoseEquivalent = _coconut_type_alias('AmbientDoseEquivalent', 'DoseEquivalent[_coconut_typevar_A_50]', _coconut.globals(), None, None, (_coconut_typevar_A_50,))  #256 (line in Coconut source)

_coconut_typevar_A_51 = _coconut.typing.TypeVar("_coconut_typevar_A_51", infer_variance=True)  #257 (line in Coconut source)
if TYPE_CHECKING:  #257 (line in Coconut source)
    DirectionalDoseEquivalent = _coconut.TypeAliasType("DirectionalDoseEquivalent", 'DoseEquivalent[_coconut_typevar_A_51]', type_params=(_coconut_typevar_A_51,))  # type: _coconut.typing.TypeAlias  #257 (line in Coconut source)
else:  #257 (line in Coconut source)
    DirectionalDoseEquivalent = _coconut_type_alias('DirectionalDoseEquivalent', 'DoseEquivalent[_coconut_typevar_A_51]', _coconut.globals(), None, None, (_coconut_typevar_A_51,))  #257 (line in Coconut source)

_coconut_typevar_A_52 = _coconut.typing.TypeVar("_coconut_typevar_A_52", infer_variance=True)  #258 (line in Coconut source)
if TYPE_CHECKING:  #258 (line in Coconut source)
    PersonalDoseEquivalent = _coconut.TypeAliasType("PersonalDoseEquivalent", 'DoseEquivalent[_coconut_typevar_A_52]', type_params=(_coconut_typevar_A_52,))  # type: _coconut.typing.TypeAlias  #258 (line in Coconut source)
else:  #258 (line in Coconut source)
    PersonalDoseEquivalent = _coconut_type_alias('PersonalDoseEquivalent', 'DoseEquivalent[_coconut_typevar_A_52]', _coconut.globals(), None, None, (_coconut_typevar_A_52,))  #258 (line in Coconut source)

_coconut_typevar_A_53 = _coconut.typing.TypeVar("_coconut_typevar_A_53", infer_variance=True)  #259 (line in Coconut source)
if TYPE_CHECKING:  #259 (line in Coconut source)
    EquivalentDose = _coconut.TypeAliasType("EquivalentDose", 'DoseEquivalent[_coconut_typevar_A_53]', type_params=(_coconut_typevar_A_53,))  # type: _coconut.typing.TypeAlias  #259 (line in Coconut source)
else:  #259 (line in Coconut source)
    EquivalentDose = _coconut_type_alias('EquivalentDose', 'DoseEquivalent[_coconut_typevar_A_53]', _coconut.globals(), None, None, (_coconut_typevar_A_53,))  #259 (line in Coconut source)



class DCatalyticActivity(Dimension):  #262 (line in Coconut source)
    dim = Dim(time=-1, amountOfSubstance=1)  #263 (line in Coconut source)


_coconut_typevar_A_54 = _coconut.typing.TypeVar("_coconut_typevar_A_54", infer_variance=True)  #266 (line in Coconut source)
if TYPE_CHECKING:  #266 (line in Coconut source)
    CatalyticActivity = _coconut.TypeAliasType("CatalyticActivity", 'Quantity[DCatalyticActivity, _coconut_typevar_A_54]', type_params=(_coconut_typevar_A_54,))  # type: _coconut.typing.TypeAlias  #266 (line in Coconut source)
else:  #266 (line in Coconut source)
    CatalyticActivity = _coconut_type_alias('CatalyticActivity', 'Quantity[DCatalyticActivity, _coconut_typevar_A_54]', _coconut.globals(), None, None, (_coconut_typevar_A_54,))  #266 (line in Coconut source)

DAngularVelocity = DFrequency  #267 (line in Coconut source)
_coconut_typevar_A_55 = _coconut.typing.TypeVar("_coconut_typevar_A_55", infer_variance=True)  #268 (line in Coconut source)
if TYPE_CHECKING:  #268 (line in Coconut source)
    AngularVelocity = _coconut.TypeAliasType("AngularVelocity", 'Quantity[DAngularVelocity, _coconut_typevar_A_55]', type_params=(_coconut_typevar_A_55,))  # type: _coconut.typing.TypeAlias  #268 (line in Coconut source)
else:  #268 (line in Coconut source)
    AngularVelocity = _coconut_type_alias('AngularVelocity', 'Quantity[DAngularVelocity, _coconut_typevar_A_55]', _coconut.globals(), None, None, (_coconut_typevar_A_55,))  #268 (line in Coconut source)



class DAngularAcceleration(Dimension):  #271 (line in Coconut source)
    dim = Dim(time=-2)  #272 (line in Coconut source)


_coconut_typevar_A_56 = _coconut.typing.TypeVar("_coconut_typevar_A_56", infer_variance=True)  #275 (line in Coconut source)
if TYPE_CHECKING:  #275 (line in Coconut source)
    AngularAcceleration = _coconut.TypeAliasType("AngularAcceleration", 'Quantity[DAngularAcceleration, _coconut_typevar_A_56]', type_params=(_coconut_typevar_A_56,))  # type: _coconut.typing.TypeAlias  #275 (line in Coconut source)
else:  #275 (line in Coconut source)
    AngularAcceleration = _coconut_type_alias('AngularAcceleration', 'Quantity[DAngularAcceleration, _coconut_typevar_A_56]', _coconut.globals(), None, None, (_coconut_typevar_A_56,))  #275 (line in Coconut source)



class DDynamicViscosity(Dimension):  #278 (line in Coconut source)
    dim = Dim(length=-1, mass=1, time=-1)  #279 (line in Coconut source)


_coconut_typevar_A_57 = _coconut.typing.TypeVar("_coconut_typevar_A_57", infer_variance=True)  #282 (line in Coconut source)
if TYPE_CHECKING:  #282 (line in Coconut source)
    DynamicViscosity = _coconut.TypeAliasType("DynamicViscosity", 'Quantity[DDynamicViscosity, _coconut_typevar_A_57]', type_params=(_coconut_typevar_A_57,))  # type: _coconut.typing.TypeAlias  #282 (line in Coconut source)
else:  #282 (line in Coconut source)
    DynamicViscosity = _coconut_type_alias('DynamicViscosity', 'Quantity[DDynamicViscosity, _coconut_typevar_A_57]', _coconut.globals(), None, None, (_coconut_typevar_A_57,))  #282 (line in Coconut source)

DMomentOfForce = DEnergy  #283 (line in Coconut source)
_coconut_typevar_A_58 = _coconut.typing.TypeVar("_coconut_typevar_A_58", infer_variance=True)  #284 (line in Coconut source)
if TYPE_CHECKING:  #284 (line in Coconut source)
    MomentOfForce = _coconut.TypeAliasType("MomentOfForce", 'Quantity[DMomentOfForce, _coconut_typevar_A_58]', type_params=(_coconut_typevar_A_58,))  # type: _coconut.typing.TypeAlias  #284 (line in Coconut source)
else:  #284 (line in Coconut source)
    MomentOfForce = _coconut_type_alias('MomentOfForce', 'Quantity[DMomentOfForce, _coconut_typevar_A_58]', _coconut.globals(), None, None, (_coconut_typevar_A_58,))  #284 (line in Coconut source)



class DSurfaceTension(Dimension):  #287 (line in Coconut source)
    dim = Dim(mass=1, time=-2)  #288 (line in Coconut source)


_coconut_typevar_A_59 = _coconut.typing.TypeVar("_coconut_typevar_A_59", infer_variance=True)  #291 (line in Coconut source)
if TYPE_CHECKING:  #291 (line in Coconut source)
    SurfaceTension = _coconut.TypeAliasType("SurfaceTension", 'Quantity[DSurfaceTension, _coconut_typevar_A_59]', type_params=(_coconut_typevar_A_59,))  # type: _coconut.typing.TypeAlias  #291 (line in Coconut source)
else:  #291 (line in Coconut source)
    SurfaceTension = _coconut_type_alias('SurfaceTension', 'Quantity[DSurfaceTension, _coconut_typevar_A_59]', _coconut.globals(), None, None, (_coconut_typevar_A_59,))  #291 (line in Coconut source)



class DHeatFluxDensity(Dimension):  #294 (line in Coconut source)
    dim = Dim(mass=1, time=-3)  #295 (line in Coconut source)


DIrradiance = DHeatFluxDensity  #298 (line in Coconut source)
_coconut_typevar_A_60 = _coconut.typing.TypeVar("_coconut_typevar_A_60", infer_variance=True)  #299 (line in Coconut source)
if TYPE_CHECKING:  #299 (line in Coconut source)
    HeatFluxDensity = _coconut.TypeAliasType("HeatFluxDensity", 'Quantity[DHeatFluxDensity, _coconut_typevar_A_60]', type_params=(_coconut_typevar_A_60,))  # type: _coconut.typing.TypeAlias  #299 (line in Coconut source)
else:  #299 (line in Coconut source)
    HeatFluxDensity = _coconut_type_alias('HeatFluxDensity', 'Quantity[DHeatFluxDensity, _coconut_typevar_A_60]', _coconut.globals(), None, None, (_coconut_typevar_A_60,))  #299 (line in Coconut source)

_coconut_typevar_A_61 = _coconut.typing.TypeVar("_coconut_typevar_A_61", infer_variance=True)  #300 (line in Coconut source)
if TYPE_CHECKING:  #300 (line in Coconut source)
    Irradiance = _coconut.TypeAliasType("Irradiance", 'Quantity[DIrradiance, _coconut_typevar_A_61]', type_params=(_coconut_typevar_A_61,))  # type: _coconut.typing.TypeAlias  #300 (line in Coconut source)
else:  #300 (line in Coconut source)
    Irradiance = _coconut_type_alias('Irradiance', 'Quantity[DIrradiance, _coconut_typevar_A_61]', _coconut.globals(), None, None, (_coconut_typevar_A_61,))  #300 (line in Coconut source)

DRadiantIntensity = DPower  #301 (line in Coconut source)
_coconut_typevar_A_62 = _coconut.typing.TypeVar("_coconut_typevar_A_62", infer_variance=True)  #302 (line in Coconut source)
if TYPE_CHECKING:  #302 (line in Coconut source)
    RadiantIntensity = _coconut.TypeAliasType("RadiantIntensity", 'Quantity[DRadiantIntensity, _coconut_typevar_A_62]', type_params=(_coconut_typevar_A_62,))  # type: _coconut.typing.TypeAlias  #302 (line in Coconut source)
else:  #302 (line in Coconut source)
    RadiantIntensity = _coconut_type_alias('RadiantIntensity', 'Quantity[DRadiantIntensity, _coconut_typevar_A_62]', _coconut.globals(), None, None, (_coconut_typevar_A_62,))  #302 (line in Coconut source)

DRadiance = DIrradiance  #303 (line in Coconut source)
_coconut_typevar_A_63 = _coconut.typing.TypeVar("_coconut_typevar_A_63", infer_variance=True)  #304 (line in Coconut source)
if TYPE_CHECKING:  #304 (line in Coconut source)
    Radiance = _coconut.TypeAliasType("Radiance", 'Quantity[DRadiance, _coconut_typevar_A_63]', type_params=(_coconut_typevar_A_63,))  # type: _coconut.typing.TypeAlias  #304 (line in Coconut source)
else:  #304 (line in Coconut source)
    Radiance = _coconut_type_alias('Radiance', 'Quantity[DRadiance, _coconut_typevar_A_63]', _coconut.globals(), None, None, (_coconut_typevar_A_63,))  #304 (line in Coconut source)



class DHeatCapacity(Dimension):  #307 (line in Coconut source)
    dim = Dim(length=2, mass=1, time=-2, thermodynamicTemperature=-1)  #308 (line in Coconut source)


DEntropy = DHeatCapacity  #311 (line in Coconut source)
_coconut_typevar_A_64 = _coconut.typing.TypeVar("_coconut_typevar_A_64", infer_variance=True)  #312 (line in Coconut source)
if TYPE_CHECKING:  #312 (line in Coconut source)
    HeatCapacity = _coconut.TypeAliasType("HeatCapacity", 'Quantity[DHeatCapacity, _coconut_typevar_A_64]', type_params=(_coconut_typevar_A_64,))  # type: _coconut.typing.TypeAlias  #312 (line in Coconut source)
else:  #312 (line in Coconut source)
    HeatCapacity = _coconut_type_alias('HeatCapacity', 'Quantity[DHeatCapacity, _coconut_typevar_A_64]', _coconut.globals(), None, None, (_coconut_typevar_A_64,))  #312 (line in Coconut source)

_coconut_typevar_A_65 = _coconut.typing.TypeVar("_coconut_typevar_A_65", infer_variance=True)  #313 (line in Coconut source)
if TYPE_CHECKING:  #313 (line in Coconut source)
    Entropy = _coconut.TypeAliasType("Entropy", 'Quantity[DEntropy, _coconut_typevar_A_65]', type_params=(_coconut_typevar_A_65,))  # type: _coconut.typing.TypeAlias  #313 (line in Coconut source)
else:  #313 (line in Coconut source)
    Entropy = _coconut_type_alias('Entropy', 'Quantity[DEntropy, _coconut_typevar_A_65]', _coconut.globals(), None, None, (_coconut_typevar_A_65,))  #313 (line in Coconut source)



class DSpecificHeatCapacity(Dimension):  #316 (line in Coconut source)
    dim = Dim(length=2, time=-2, thermodynamicTemperature=-1)  #317 (line in Coconut source)


DSpecificEntropy = DSpecificHeatCapacity  #320 (line in Coconut source)
_coconut_typevar_A_66 = _coconut.typing.TypeVar("_coconut_typevar_A_66", infer_variance=True)  #321 (line in Coconut source)
if TYPE_CHECKING:  #321 (line in Coconut source)
    SpecificHeatCapacity = _coconut.TypeAliasType("SpecificHeatCapacity", 'Quantity[DSpecificHeatCapacity, _coconut_typevar_A_66]', type_params=(_coconut_typevar_A_66,))  # type: _coconut.typing.TypeAlias  #321 (line in Coconut source)
else:  #321 (line in Coconut source)
    SpecificHeatCapacity = _coconut_type_alias('SpecificHeatCapacity', 'Quantity[DSpecificHeatCapacity, _coconut_typevar_A_66]', _coconut.globals(), None, None, (_coconut_typevar_A_66,))  #321 (line in Coconut source)

_coconut_typevar_A_67 = _coconut.typing.TypeVar("_coconut_typevar_A_67", infer_variance=True)  #322 (line in Coconut source)
if TYPE_CHECKING:  #322 (line in Coconut source)
    SpecificEntropy = _coconut.TypeAliasType("SpecificEntropy", 'Quantity[DSpecificEntropy, _coconut_typevar_A_67]', type_params=(_coconut_typevar_A_67,))  # type: _coconut.typing.TypeAlias  #322 (line in Coconut source)
else:  #322 (line in Coconut source)
    SpecificEntropy = _coconut_type_alias('SpecificEntropy', 'Quantity[DSpecificEntropy, _coconut_typevar_A_67]', _coconut.globals(), None, None, (_coconut_typevar_A_67,))  #322 (line in Coconut source)



class DThermalConductivity(Dimension):  #325 (line in Coconut source)
    dim = Dim(length=1, mass=1, time=-3, thermodynamicTemperature=-1)  #326 (line in Coconut source)


_coconut_typevar_A_68 = _coconut.typing.TypeVar("_coconut_typevar_A_68", infer_variance=True)  #329 (line in Coconut source)
if TYPE_CHECKING:  #329 (line in Coconut source)
    ThermalConductivity = _coconut.TypeAliasType("ThermalConductivity", 'Quantity[DThermalConductivity, _coconut_typevar_A_68]', type_params=(_coconut_typevar_A_68,))  # type: _coconut.typing.TypeAlias  #329 (line in Coconut source)
else:  #329 (line in Coconut source)
    ThermalConductivity = _coconut_type_alias('ThermalConductivity', 'Quantity[DThermalConductivity, _coconut_typevar_A_68]', _coconut.globals(), None, None, (_coconut_typevar_A_68,))  #329 (line in Coconut source)

DEnergyDensity = DPressure  #330 (line in Coconut source)
_coconut_typevar_A_69 = _coconut.typing.TypeVar("_coconut_typevar_A_69", infer_variance=True)  #331 (line in Coconut source)
if TYPE_CHECKING:  #331 (line in Coconut source)
    EnergyDensity = _coconut.TypeAliasType("EnergyDensity", 'Quantity[DEnergyDensity, _coconut_typevar_A_69]', type_params=(_coconut_typevar_A_69,))  # type: _coconut.typing.TypeAlias  #331 (line in Coconut source)
else:  #331 (line in Coconut source)
    EnergyDensity = _coconut_type_alias('EnergyDensity', 'Quantity[DEnergyDensity, _coconut_typevar_A_69]', _coconut.globals(), None, None, (_coconut_typevar_A_69,))  #331 (line in Coconut source)



class DElectricFieldStrength(Dimension):  #334 (line in Coconut source)
    dim = Dim(length=1, mass=1, time=-3, electricCurrent=-1)  #335 (line in Coconut source)


_coconut_typevar_A_70 = _coconut.typing.TypeVar("_coconut_typevar_A_70", infer_variance=True)  #338 (line in Coconut source)
if TYPE_CHECKING:  #338 (line in Coconut source)
    ElectricFieldStrength = _coconut.TypeAliasType("ElectricFieldStrength", 'Quantity[DElectricFieldStrength, _coconut_typevar_A_70]', type_params=(_coconut_typevar_A_70,))  # type: _coconut.typing.TypeAlias  #338 (line in Coconut source)
else:  #338 (line in Coconut source)
    ElectricFieldStrength = _coconut_type_alias('ElectricFieldStrength', 'Quantity[DElectricFieldStrength, _coconut_typevar_A_70]', _coconut.globals(), None, None, (_coconut_typevar_A_70,))  #338 (line in Coconut source)



class DElectricChargeDensity(Dimension):  #341 (line in Coconut source)
    dim = Dim(length=-3, time=1, electricCurrent=1)  #342 (line in Coconut source)


_coconut_typevar_A_71 = _coconut.typing.TypeVar("_coconut_typevar_A_71", infer_variance=True)  #345 (line in Coconut source)
if TYPE_CHECKING:  #345 (line in Coconut source)
    ElectricChargeDensity = _coconut.TypeAliasType("ElectricChargeDensity", 'Quantity[DElectricChargeDensity, _coconut_typevar_A_71]', type_params=(_coconut_typevar_A_71,))  # type: _coconut.typing.TypeAlias  #345 (line in Coconut source)
else:  #345 (line in Coconut source)
    ElectricChargeDensity = _coconut_type_alias('ElectricChargeDensity', 'Quantity[DElectricChargeDensity, _coconut_typevar_A_71]', _coconut.globals(), None, None, (_coconut_typevar_A_71,))  #345 (line in Coconut source)



class DElectricFluxDensity(Dimension):  #348 (line in Coconut source)
    dim = Dim(length=-2, time=1, electricCurrent=1)  #349 (line in Coconut source)


_coconut_typevar_A_72 = _coconut.typing.TypeVar("_coconut_typevar_A_72", infer_variance=True)  #352 (line in Coconut source)
if TYPE_CHECKING:  #352 (line in Coconut source)
    ElectricFluxDensity = _coconut.TypeAliasType("ElectricFluxDensity", 'Quantity[DElectricFluxDensity, _coconut_typevar_A_72]', type_params=(_coconut_typevar_A_72,))  # type: _coconut.typing.TypeAlias  #352 (line in Coconut source)
else:  #352 (line in Coconut source)
    ElectricFluxDensity = _coconut_type_alias('ElectricFluxDensity', 'Quantity[DElectricFluxDensity, _coconut_typevar_A_72]', _coconut.globals(), None, None, (_coconut_typevar_A_72,))  #352 (line in Coconut source)



class DPermittivity(Dimension):  #355 (line in Coconut source)
    dim = Dim(length=-3, mass=-1, time=4, electricCurrent=2)  #356 (line in Coconut source)


_coconut_typevar_A_73 = _coconut.typing.TypeVar("_coconut_typevar_A_73", infer_variance=True)  #359 (line in Coconut source)
if TYPE_CHECKING:  #359 (line in Coconut source)
    Permittivity = _coconut.TypeAliasType("Permittivity", 'Quantity[DPermittivity, _coconut_typevar_A_73]', type_params=(_coconut_typevar_A_73,))  # type: _coconut.typing.TypeAlias  #359 (line in Coconut source)
else:  #359 (line in Coconut source)
    Permittivity = _coconut_type_alias('Permittivity', 'Quantity[DPermittivity, _coconut_typevar_A_73]', _coconut.globals(), None, None, (_coconut_typevar_A_73,))  #359 (line in Coconut source)



class DPermeability(Dimension):  #362 (line in Coconut source)
    dim = Dim(length=1, mass=1, time=-2, electricCurrent=-2)  #363 (line in Coconut source)


_coconut_typevar_A_74 = _coconut.typing.TypeVar("_coconut_typevar_A_74", infer_variance=True)  #366 (line in Coconut source)
if TYPE_CHECKING:  #366 (line in Coconut source)
    Permeability = _coconut.TypeAliasType("Permeability", 'Quantity[DPermeability, _coconut_typevar_A_74]', type_params=(_coconut_typevar_A_74,))  # type: _coconut.typing.TypeAlias  #366 (line in Coconut source)
else:  #366 (line in Coconut source)
    Permeability = _coconut_type_alias('Permeability', 'Quantity[DPermeability, _coconut_typevar_A_74]', _coconut.globals(), None, None, (_coconut_typevar_A_74,))  #366 (line in Coconut source)



class DMolarEnergy(Dimension):  #369 (line in Coconut source)
    dim = Dim(length=2, mass=1, time=-2, amountOfSubstance=-1)  #370 (line in Coconut source)


_coconut_typevar_A_75 = _coconut.typing.TypeVar("_coconut_typevar_A_75", infer_variance=True)  #373 (line in Coconut source)
if TYPE_CHECKING:  #373 (line in Coconut source)
    MolarEnergy = _coconut.TypeAliasType("MolarEnergy", 'Quantity[DMolarEnergy, _coconut_typevar_A_75]', type_params=(_coconut_typevar_A_75,))  # type: _coconut.typing.TypeAlias  #373 (line in Coconut source)
else:  #373 (line in Coconut source)
    MolarEnergy = _coconut_type_alias('MolarEnergy', 'Quantity[DMolarEnergy, _coconut_typevar_A_75]', _coconut.globals(), None, None, (_coconut_typevar_A_75,))  #373 (line in Coconut source)



class DMolarEntropy(Dimension):  #376 (line in Coconut source)
    dim = Dim(  #377 (line in Coconut source)
        length=2, mass=1, time=-2, thermodynamicTemperature=-1, amountOfSubstance=-1)  #378 (line in Coconut source)


DMolarHeatCapacity = DMolarEntropy  #382 (line in Coconut source)
_coconut_typevar_A_76 = _coconut.typing.TypeVar("_coconut_typevar_A_76", infer_variance=True)  #383 (line in Coconut source)
if TYPE_CHECKING:  #383 (line in Coconut source)
    MolarEntropy = _coconut.TypeAliasType("MolarEntropy", 'Quantity[DMolarEntropy, _coconut_typevar_A_76]', type_params=(_coconut_typevar_A_76,))  # type: _coconut.typing.TypeAlias  #383 (line in Coconut source)
else:  #383 (line in Coconut source)
    MolarEntropy = _coconut_type_alias('MolarEntropy', 'Quantity[DMolarEntropy, _coconut_typevar_A_76]', _coconut.globals(), None, None, (_coconut_typevar_A_76,))  #383 (line in Coconut source)

_coconut_typevar_A_77 = _coconut.typing.TypeVar("_coconut_typevar_A_77", infer_variance=True)  #384 (line in Coconut source)
if TYPE_CHECKING:  #384 (line in Coconut source)
    MolarHeatCapacity = _coconut.TypeAliasType("MolarHeatCapacity", 'Quantity[DMolarHeatCapacity, _coconut_typevar_A_77]', type_params=(_coconut_typevar_A_77,))  # type: _coconut.typing.TypeAlias  #384 (line in Coconut source)
else:  #384 (line in Coconut source)
    MolarHeatCapacity = _coconut_type_alias('MolarHeatCapacity', 'Quantity[DMolarHeatCapacity, _coconut_typevar_A_77]', _coconut.globals(), None, None, (_coconut_typevar_A_77,))  #384 (line in Coconut source)



class DExposure(Dimension):  #387 (line in Coconut source)
    dim = Dim(mass=-1, time=1, electricCurrent=1)  #388 (line in Coconut source)


_coconut_typevar_A_78 = _coconut.typing.TypeVar("_coconut_typevar_A_78", infer_variance=True)  #391 (line in Coconut source)
if TYPE_CHECKING:  #391 (line in Coconut source)
    Exposure = _coconut.TypeAliasType("Exposure", 'Quantity[DExposure, _coconut_typevar_A_78]', type_params=(_coconut_typevar_A_78,))  # type: _coconut.typing.TypeAlias  #391 (line in Coconut source)
else:  #391 (line in Coconut source)
    Exposure = _coconut_type_alias('Exposure', 'Quantity[DExposure, _coconut_typevar_A_78]', _coconut.globals(), None, None, (_coconut_typevar_A_78,))  #391 (line in Coconut source)



class DAbsorbedDoseRate(Dimension):  #394 (line in Coconut source)
    dim = Dim(length=2, time=-3)  #395 (line in Coconut source)


_coconut_typevar_A_79 = _coconut.typing.TypeVar("_coconut_typevar_A_79", infer_variance=True)  #398 (line in Coconut source)
if TYPE_CHECKING:  #398 (line in Coconut source)
    AbsorbedDoseRate = _coconut.TypeAliasType("AbsorbedDoseRate", 'Quantity[DAbsorbedDoseRate, _coconut_typevar_A_79]', type_params=(_coconut_typevar_A_79,))  # type: _coconut.typing.TypeAlias  #398 (line in Coconut source)
else:  #398 (line in Coconut source)
    AbsorbedDoseRate = _coconut_type_alias('AbsorbedDoseRate', 'Quantity[DAbsorbedDoseRate, _coconut_typevar_A_79]', _coconut.globals(), None, None, (_coconut_typevar_A_79,))  #398 (line in Coconut source)



class DImpulse(Dimension):  #401 (line in Coconut source)
    dim = Dim(length=1, mass=1, time=-1)  #402 (line in Coconut source)


_coconut_typevar_A_80 = _coconut.typing.TypeVar("_coconut_typevar_A_80", infer_variance=True)  #405 (line in Coconut source)
if TYPE_CHECKING:  #405 (line in Coconut source)
    Impulse = _coconut.TypeAliasType("Impulse", 'Quantity[DImpulse, _coconut_typevar_A_80]', type_params=(_coconut_typevar_A_80,))  # type: _coconut.typing.TypeAlias  #405 (line in Coconut source)
else:  #405 (line in Coconut source)
    Impulse = _coconut_type_alias('Impulse', 'Quantity[DImpulse, _coconut_typevar_A_80]', _coconut.globals(), None, None, (_coconut_typevar_A_80,))  #405 (line in Coconut source)

DMomentum = DImpulse  #406 (line in Coconut source)
_coconut_typevar_A_81 = _coconut.typing.TypeVar("_coconut_typevar_A_81", infer_variance=True)  #407 (line in Coconut source)
if TYPE_CHECKING:  #407 (line in Coconut source)
    Momentum = _coconut.TypeAliasType("Momentum", 'Quantity[DMomentum, _coconut_typevar_A_81]', type_params=(_coconut_typevar_A_81,))  # type: _coconut.typing.TypeAlias  #407 (line in Coconut source)
else:  #407 (line in Coconut source)
    Momentum = _coconut_type_alias('Momentum', 'Quantity[DMomentum, _coconut_typevar_A_81]', _coconut.globals(), None, None, (_coconut_typevar_A_81,))  #407 (line in Coconut source)



class DMassFlow(Dimension):  #410 (line in Coconut source)
    dim = Dim(mass=1, time=-1)  #411 (line in Coconut source)


_coconut_typevar_A_82 = _coconut.typing.TypeVar("_coconut_typevar_A_82", infer_variance=True)  #414 (line in Coconut source)
if TYPE_CHECKING:  #414 (line in Coconut source)
    MassFlow = _coconut.TypeAliasType("MassFlow", 'Quantity[DMassFlow, _coconut_typevar_A_82]', type_params=(_coconut_typevar_A_82,))  # type: _coconut.typing.TypeAlias  #414 (line in Coconut source)
else:  #414 (line in Coconut source)
    MassFlow = _coconut_type_alias('MassFlow', 'Quantity[DMassFlow, _coconut_typevar_A_82]', _coconut.globals(), None, None, (_coconut_typevar_A_82,))  #414 (line in Coconut source)



class DVolumeFlow(Dimension):  #417 (line in Coconut source)
    dim = Dim(length=3, time=-1)  #418 (line in Coconut source)


_coconut_typevar_A_83 = _coconut.typing.TypeVar("_coconut_typevar_A_83", infer_variance=True)  #421 (line in Coconut source)
if TYPE_CHECKING:  #421 (line in Coconut source)
    VolumeFlow = _coconut.TypeAliasType("VolumeFlow", 'Quantity[DVolumeFlow, _coconut_typevar_A_83]', type_params=(_coconut_typevar_A_83,))  # type: _coconut.typing.TypeAlias  #421 (line in Coconut source)
else:  #421 (line in Coconut source)
    VolumeFlow = _coconut_type_alias('VolumeFlow', 'Quantity[DVolumeFlow, _coconut_typevar_A_83]', _coconut.globals(), None, None, (_coconut_typevar_A_83,))  #421 (line in Coconut source)



class DGravitationalParameter(Dimension):  #424 (line in Coconut source)
    dim = Dim(length=3, time=-2)  #425 (line in Coconut source)


_coconut_typevar_A_84 = _coconut.typing.TypeVar("_coconut_typevar_A_84", infer_variance=True)  #428 (line in Coconut source)
if TYPE_CHECKING:  #428 (line in Coconut source)
    GravitationalParameter = _coconut.TypeAliasType("GravitationalParameter", 'Quantity[DGravitationalParameter, _coconut_typevar_A_84]', type_params=(_coconut_typevar_A_84,))  # type: _coconut.typing.TypeAlias  #428 (line in Coconut source)
else:  #428 (line in Coconut source)
    GravitationalParameter = _coconut_type_alias('GravitationalParameter', 'Quantity[DGravitationalParameter, _coconut_typevar_A_84]', _coconut.globals(), None, None, (_coconut_typevar_A_84,))  #428 (line in Coconut source)



class DKinematicViscosity(Dimension):  #431 (line in Coconut source)
    dim = Dim(length=2, time=-1)  #432 (line in Coconut source)


_coconut_typevar_A_85 = _coconut.typing.TypeVar("_coconut_typevar_A_85", infer_variance=True)  #435 (line in Coconut source)
if TYPE_CHECKING:  #435 (line in Coconut source)
    KinematicViscosity = _coconut.TypeAliasType("KinematicViscosity", 'Quantity[DKinematicViscosity, _coconut_typevar_A_85]', type_params=(_coconut_typevar_A_85,))  # type: _coconut.typing.TypeAlias  #435 (line in Coconut source)
else:  #435 (line in Coconut source)
    KinematicViscosity = _coconut_type_alias('KinematicViscosity', 'Quantity[DKinematicViscosity, _coconut_typevar_A_85]', _coconut.globals(), None, None, (_coconut_typevar_A_85,))  #435 (line in Coconut source)



class DFirstMassMoment(Dimension):  #438 (line in Coconut source)
    dim = Dim(length=1, mass=1)  #439 (line in Coconut source)


_coconut_typevar_A_86 = _coconut.typing.TypeVar("_coconut_typevar_A_86", infer_variance=True)  #442 (line in Coconut source)
if TYPE_CHECKING:  #442 (line in Coconut source)
    FirstMassMoment = _coconut.TypeAliasType("FirstMassMoment", 'Quantity[DFirstMassMoment, _coconut_typevar_A_86]', type_params=(_coconut_typevar_A_86,))  # type: _coconut.typing.TypeAlias  #442 (line in Coconut source)
else:  #442 (line in Coconut source)
    FirstMassMoment = _coconut_type_alias('FirstMassMoment', 'Quantity[DFirstMassMoment, _coconut_typevar_A_86]', _coconut.globals(), None, None, (_coconut_typevar_A_86,))  #442 (line in Coconut source)



class DMomentOfInertia(Dimension):  #445 (line in Coconut source)
    dim = Dim(length=2, mass=1)  #446 (line in Coconut source)


_coconut_typevar_A_87 = _coconut.typing.TypeVar("_coconut_typevar_A_87", infer_variance=True)  #449 (line in Coconut source)
if TYPE_CHECKING:  #449 (line in Coconut source)
    MomentOfInertia = _coconut.TypeAliasType("MomentOfInertia", 'Quantity[DMomentOfInertia, _coconut_typevar_A_87]', type_params=(_coconut_typevar_A_87,))  # type: _coconut.typing.TypeAlias  #449 (line in Coconut source)
else:  #449 (line in Coconut source)
    MomentOfInertia = _coconut_type_alias('MomentOfInertia', 'Quantity[DMomentOfInertia, _coconut_typevar_A_87]', _coconut.globals(), None, None, (_coconut_typevar_A_87,))  #449 (line in Coconut source)



class DAngularMomentum(Dimension):  #452 (line in Coconut source)
    dim = Dim(length=2, mass=1, time=-1)  #453 (line in Coconut source)


_coconut_typevar_A_88 = _coconut.typing.TypeVar("_coconut_typevar_A_88", infer_variance=True)  #456 (line in Coconut source)
if TYPE_CHECKING:  #456 (line in Coconut source)
    AngularMomentum = _coconut.TypeAliasType("AngularMomentum", 'Quantity[DAngularMomentum, _coconut_typevar_A_88]', type_params=(_coconut_typevar_A_88,))  # type: _coconut.typing.TypeAlias  #456 (line in Coconut source)
else:  #456 (line in Coconut source)
    AngularMomentum = _coconut_type_alias('AngularMomentum', 'Quantity[DAngularMomentum, _coconut_typevar_A_88]', _coconut.globals(), None, None, (_coconut_typevar_A_88,))  #456 (line in Coconut source)



class DThermalResistivity(Dimension):  #459 (line in Coconut source)
    dim = Dim(length=-1, mass=-1, time=3, thermodynamicTemperature=1)  #460 (line in Coconut source)


_coconut_typevar_A_89 = _coconut.typing.TypeVar("_coconut_typevar_A_89", infer_variance=True)  #463 (line in Coconut source)
if TYPE_CHECKING:  #463 (line in Coconut source)
    ThermalResistivity = _coconut.TypeAliasType("ThermalResistivity", 'Quantity[DThermalResistivity, _coconut_typevar_A_89]', type_params=(_coconut_typevar_A_89,))  # type: _coconut.typing.TypeAlias  #463 (line in Coconut source)
else:  #463 (line in Coconut source)
    ThermalResistivity = _coconut_type_alias('ThermalResistivity', 'Quantity[DThermalResistivity, _coconut_typevar_A_89]', _coconut.globals(), None, None, (_coconut_typevar_A_89,))  #463 (line in Coconut source)



class DThermalConductance(Dimension):  #466 (line in Coconut source)
    dim = Dim(length=2, mass=1, time=-3, thermodynamicTemperature=-1)  #467 (line in Coconut source)


_coconut_typevar_A_90 = _coconut.typing.TypeVar("_coconut_typevar_A_90", infer_variance=True)  #470 (line in Coconut source)
if TYPE_CHECKING:  #470 (line in Coconut source)
    ThermalConductance = _coconut.TypeAliasType("ThermalConductance", 'Quantity[DThermalConductance, _coconut_typevar_A_90]', type_params=(_coconut_typevar_A_90,))  # type: _coconut.typing.TypeAlias  #470 (line in Coconut source)
else:  #470 (line in Coconut source)
    ThermalConductance = _coconut_type_alias('ThermalConductance', 'Quantity[DThermalConductance, _coconut_typevar_A_90]', _coconut.globals(), None, None, (_coconut_typevar_A_90,))  #470 (line in Coconut source)



class DThermalResistance(Dimension):  #473 (line in Coconut source)
    dim = Dim(length=-2, mass=-1, time=3, thermodynamicTemperature=1)  #474 (line in Coconut source)


_coconut_typevar_A_91 = _coconut.typing.TypeVar("_coconut_typevar_A_91", infer_variance=True)  #477 (line in Coconut source)
if TYPE_CHECKING:  #477 (line in Coconut source)
    ThermalResistance = _coconut.TypeAliasType("ThermalResistance", 'Quantity[DThermalResistance, _coconut_typevar_A_91]', type_params=(_coconut_typevar_A_91,))  # type: _coconut.typing.TypeAlias  #477 (line in Coconut source)
else:  #477 (line in Coconut source)
    ThermalResistance = _coconut_type_alias('ThermalResistance', 'Quantity[DThermalResistance, _coconut_typevar_A_91]', _coconut.globals(), None, None, (_coconut_typevar_A_91,))  #477 (line in Coconut source)



class DHeatTransferCoefficient(Dimension):  #480 (line in Coconut source)
    dim = Dim(mass=1, time=-3, thermodynamicTemperature=-1)  #481 (line in Coconut source)


_coconut_typevar_A_92 = _coconut.typing.TypeVar("_coconut_typevar_A_92", infer_variance=True)  #484 (line in Coconut source)
if TYPE_CHECKING:  #484 (line in Coconut source)
    HeatTransferCoefficient = _coconut.TypeAliasType("HeatTransferCoefficient", 'Quantity[DHeatTransferCoefficient, _coconut_typevar_A_92]', type_params=(_coconut_typevar_A_92,))  # type: _coconut.typing.TypeAlias  #484 (line in Coconut source)
else:  #484 (line in Coconut source)
    HeatTransferCoefficient = _coconut_type_alias('HeatTransferCoefficient', 'Quantity[DHeatTransferCoefficient, _coconut_typevar_A_92]', _coconut.globals(), None, None, (_coconut_typevar_A_92,))  #484 (line in Coconut source)

DThermalAdmittance = DHeatTransferCoefficient  #485 (line in Coconut source)
_coconut_typevar_A_93 = _coconut.typing.TypeVar("_coconut_typevar_A_93", infer_variance=True)  #486 (line in Coconut source)
if TYPE_CHECKING:  #486 (line in Coconut source)
    ThermalAdmittance = _coconut.TypeAliasType("ThermalAdmittance", 'HeatTransferCoefficient[_coconut_typevar_A_93]', type_params=(_coconut_typevar_A_93,))  # type: _coconut.typing.TypeAlias  #486 (line in Coconut source)
else:  #486 (line in Coconut source)
    ThermalAdmittance = _coconut_type_alias('ThermalAdmittance', 'HeatTransferCoefficient[_coconut_typevar_A_93]', _coconut.globals(), None, None, (_coconut_typevar_A_93,))  #486 (line in Coconut source)



class DThermalInsulance(Dimension):  #489 (line in Coconut source)
    dim = Dim(mass=-1, time=3, thermodynamicTemperature=1)  #490 (line in Coconut source)


_coconut_typevar_A_94 = _coconut.typing.TypeVar("_coconut_typevar_A_94", infer_variance=True)  #493 (line in Coconut source)
if TYPE_CHECKING:  #493 (line in Coconut source)
    ThermalInsulance = _coconut.TypeAliasType("ThermalInsulance", 'Quantity[DThermalInsulance, _coconut_typevar_A_94]', type_params=(_coconut_typevar_A_94,))  # type: _coconut.typing.TypeAlias  #493 (line in Coconut source)
else:  #493 (line in Coconut source)
    ThermalInsulance = _coconut_type_alias('ThermalInsulance', 'Quantity[DThermalInsulance, _coconut_typevar_A_94]', _coconut.globals(), None, None, (_coconut_typevar_A_94,))  #493 (line in Coconut source)



class DJerk(Dimension):  #496 (line in Coconut source)
    dim = Dim(length=1, time=-3)  #497 (line in Coconut source)


_coconut_typevar_A_95 = _coconut.typing.TypeVar("_coconut_typevar_A_95", infer_variance=True)  #500 (line in Coconut source)
if TYPE_CHECKING:  #500 (line in Coconut source)
    Jerk = _coconut.TypeAliasType("Jerk", 'Quantity[DJerk, _coconut_typevar_A_95]', type_params=(_coconut_typevar_A_95,))  # type: _coconut.typing.TypeAlias  #500 (line in Coconut source)
else:  #500 (line in Coconut source)
    Jerk = _coconut_type_alias('Jerk', 'Quantity[DJerk, _coconut_typevar_A_95]', _coconut.globals(), None, None, (_coconut_typevar_A_95,))  #500 (line in Coconut source)

_coconut_typevar_A_96 = _coconut.typing.TypeVar("_coconut_typevar_A_96", infer_variance=True)  #501 (line in Coconut source)
if TYPE_CHECKING:  #501 (line in Coconut source)
    Angle = _coconut.TypeAliasType("Angle", 'PlaneAngle[_coconut_typevar_A_96]', type_params=(_coconut_typevar_A_96,))  # type: _coconut.typing.TypeAlias  #501 (line in Coconut source)
else:  #501 (line in Coconut source)
    Angle = _coconut_type_alias('Angle', 'PlaneAngle[_coconut_typevar_A_96]', _coconut.globals(), None, None, (_coconut_typevar_A_96,))  #501 (line in Coconut source)

DAngle = DPlaneAngle  #502 (line in Coconut source)
_coconut_typevar_A_97 = _coconut.typing.TypeVar("_coconut_typevar_A_97", infer_variance=True)  #503 (line in Coconut source)
if TYPE_CHECKING:  #503 (line in Coconut source)
    Thrust = _coconut.TypeAliasType("Thrust", 'Force[_coconut_typevar_A_97]', type_params=(_coconut_typevar_A_97,))  # type: _coconut.typing.TypeAlias  #503 (line in Coconut source)
else:  #503 (line in Coconut source)
    Thrust = _coconut_type_alias('Thrust', 'Force[_coconut_typevar_A_97]', _coconut.globals(), None, None, (_coconut_typevar_A_97,))  #503 (line in Coconut source)

DThrust = DForce  #504 (line in Coconut source)
_coconut_typevar_A_98 = _coconut.typing.TypeVar("_coconut_typevar_A_98", infer_variance=True)  #505 (line in Coconut source)
if TYPE_CHECKING:  #505 (line in Coconut source)
    Torque = _coconut.TypeAliasType("Torque", 'MomentOfForce[_coconut_typevar_A_98]', type_params=(_coconut_typevar_A_98,))  # type: _coconut.typing.TypeAlias  #505 (line in Coconut source)
else:  #505 (line in Coconut source)
    Torque = _coconut_type_alias('Torque', 'MomentOfForce[_coconut_typevar_A_98]', _coconut.globals(), None, None, (_coconut_typevar_A_98,))  #505 (line in Coconut source)

DTorque = DMomentOfForce  #506 (line in Coconut source)
_coconut_typevar_A_99 = _coconut.typing.TypeVar("_coconut_typevar_A_99", infer_variance=True)  #507 (line in Coconut source)
if TYPE_CHECKING:  #507 (line in Coconut source)
    EnergyPerUnitMass = _coconut.TypeAliasType("EnergyPerUnitMass", 'SpecificEnergy[_coconut_typevar_A_99]', type_params=(_coconut_typevar_A_99,))  # type: _coconut.typing.TypeAlias  #507 (line in Coconut source)
else:  #507 (line in Coconut source)
    EnergyPerUnitMass = _coconut_type_alias('EnergyPerUnitMass', 'SpecificEnergy[_coconut_typevar_A_99]', _coconut.globals(), None, None, (_coconut_typevar_A_99,))  #507 (line in Coconut source)

DEnergyPerUnitMass = DSpecificEnergy  #508 (line in Coconut source)


def square(x: Unit[T.Any]) -> Unit[DArea]:  #511 (line in Coconut source)
    """
    square :: Unit m DLength a -> Unit NonMetric DArea a
    """  #514 (line in Coconut source)
    return x**2  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(square)  #511 (line in Coconut source)


def cubic(x: Unit[T.Any]) -> Unit[DVolume]:  #518 (line in Coconut source)
    """
    cubic :: Unit m DLength a -> Unit NonMetric DVolume a
    """  #521 (line in Coconut source)
    return x**3  #522 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cubic)  #518 (line in Coconut source)


__all__ = [  #525 (line in Coconut source)
    "Length",  #526 (line in Coconut source)
    "Mass",  #527 (line in Coconut source)
    "Time",  #528 (line in Coconut source)
    "ElectricCurrent",  #529 (line in Coconut source)
    "ThermodynamicTemperature",  #530 (line in Coconut source)
    "AmountOfSubstance",  #531 (line in Coconut source)
    "LuminousIntensity",  #532 (line in Coconut source)
    "DArea",  #533 (line in Coconut source)
    "Area",  #534 (line in Coconut source)
    "DVolume",  #535 (line in Coconut source)
    "Volume",  #536 (line in Coconut source)
    "DVelocity",  #537 (line in Coconut source)
    "Velocity",  #538 (line in Coconut source)
    "DAcceleration",  #539 (line in Coconut source)
    "Acceleration",  #540 (line in Coconut source)
    "DWaveNumber",  #541 (line in Coconut source)
    "WaveNumber",  #542 (line in Coconut source)
    "DMassDensity",  #543 (line in Coconut source)
    "DDensity",  #544 (line in Coconut source)
    "MassDensity",  #545 (line in Coconut source)
    "Density",  #546 (line in Coconut source)
    "DSpecificVolume",  #547 (line in Coconut source)
    "SpecificVolume",  #548 (line in Coconut source)
    "DCurrentDensity",  #549 (line in Coconut source)
    "CurrentDensity",  #550 (line in Coconut source)
    "DMagneticFieldStrength",  #551 (line in Coconut source)
    "MagneticFieldStrength",  #552 (line in Coconut source)
    "DAmountOfSubstanceConcentration",  #553 (line in Coconut source)
    "DConcentration",  #554 (line in Coconut source)
    "AmountOfSubstanceConcentration",  #555 (line in Coconut source)
    "Concentration",  #556 (line in Coconut source)
    "DLuminance",  #557 (line in Coconut source)
    "Luminance",  #558 (line in Coconut source)
    "DPlaneAngle",  #559 (line in Coconut source)
    "PlaneAngle",  #560 (line in Coconut source)
    "DSolidAngle",  #561 (line in Coconut source)
    "SolidAngle",  #562 (line in Coconut source)
    "DFrequency",  #563 (line in Coconut source)
    "Frequency",  #564 (line in Coconut source)
    "DForce",  #565 (line in Coconut source)
    "Force",  #566 (line in Coconut source)
    "DPressure",  #567 (line in Coconut source)
    "DStress",  #568 (line in Coconut source)
    "Pressure",  #569 (line in Coconut source)
    "Stress",  #570 (line in Coconut source)
    "DEnergy",  #571 (line in Coconut source)
    "DWork",  #572 (line in Coconut source)
    "DQuantityOfHeat",  #573 (line in Coconut source)
    "Energy",  #574 (line in Coconut source)
    "Work",  #575 (line in Coconut source)
    "QuantityOfHeat",  #576 (line in Coconut source)
    "DPower",  #577 (line in Coconut source)
    "DRadiantFlux",  #578 (line in Coconut source)
    "Power",  #579 (line in Coconut source)
    "RadiantFlux",  #580 (line in Coconut source)
    "DElectricCharge",  #581 (line in Coconut source)
    "DQuantityOfElectricity",  #582 (line in Coconut source)
    "ElectricCharge",  #583 (line in Coconut source)
    "QuantityOfElectricity",  #584 (line in Coconut source)
    "DElectricPotential",  #585 (line in Coconut source)
    "DPotentialDifference",  #586 (line in Coconut source)
    "DElectromotiveForce",  #587 (line in Coconut source)
    "ElectricPotential",  #588 (line in Coconut source)
    "PotentialDifference",  #589 (line in Coconut source)
    "ElectromotiveForce",  #590 (line in Coconut source)
    "DCapacitance",  #591 (line in Coconut source)
    "Capacitance",  #592 (line in Coconut source)
    "DElectricResistance",  #593 (line in Coconut source)
    "ElectricResistance",  #594 (line in Coconut source)
    "DElectricConductance",  #595 (line in Coconut source)
    "ElectricConductance",  #596 (line in Coconut source)
    "DMagneticFlux",  #597 (line in Coconut source)
    "MagneticFlux",  #598 (line in Coconut source)
    "DMagneticFluxDensity",  #599 (line in Coconut source)
    "MagneticFluxDensity",  #600 (line in Coconut source)
    "DInductance",  #601 (line in Coconut source)
    "Inductance",  #602 (line in Coconut source)
    "DLuminousFlux",  #603 (line in Coconut source)
    "LuminousFlux",  #604 (line in Coconut source)
    "DIlluminance",  #605 (line in Coconut source)
    "Illuminance",  #606 (line in Coconut source)
    "DCelsiusTemperature",  #607 (line in Coconut source)
    "CelsiusTemperature",  #608 (line in Coconut source)
    "DActivity",  #609 (line in Coconut source)
    "Activity",  #610 (line in Coconut source)
    "DAbsorbedDose",  #611 (line in Coconut source)
    "DSpecificEnergy",  #612 (line in Coconut source)
    "DKerma",  #613 (line in Coconut source)
    "AbsorbedDose",  #614 (line in Coconut source)
    "SpecificEnergy",  #615 (line in Coconut source)
    "Kerma",  #616 (line in Coconut source)
    "DDoseEquivalent",  #617 (line in Coconut source)
    "DAmbientDoseEquivalent",  #618 (line in Coconut source)
    "DDirectionalDoseEquivalent",  #619 (line in Coconut source)
    "DPersonalDoseEquivalent",  #620 (line in Coconut source)
    "DEquivalentDose",  #621 (line in Coconut source)
    "DoseEquivalent",  #622 (line in Coconut source)
    "AmbientDoseEquivalent",  #623 (line in Coconut source)
    "DirectionalDoseEquivalent",  #624 (line in Coconut source)
    "PersonalDoseEquivalent",  #625 (line in Coconut source)
    "EquivalentDose",  #626 (line in Coconut source)
    "DCatalyticActivity",  #627 (line in Coconut source)
    "CatalyticActivity",  #628 (line in Coconut source)
    "DAngularVelocity",  #629 (line in Coconut source)
    "AngularVelocity",  #630 (line in Coconut source)
    "DAngularAcceleration",  #631 (line in Coconut source)
    "AngularAcceleration",  #632 (line in Coconut source)
    "DDynamicViscosity",  #633 (line in Coconut source)
    "DynamicViscosity",  #634 (line in Coconut source)
    "DMomentOfForce",  #635 (line in Coconut source)
    "MomentOfForce",  #636 (line in Coconut source)
    "DSurfaceTension",  #637 (line in Coconut source)
    "SurfaceTension",  #638 (line in Coconut source)
    "DHeatFluxDensity",  #639 (line in Coconut source)
    "DIrradiance",  #640 (line in Coconut source)
    "HeatFluxDensity",  #641 (line in Coconut source)
    "Irradiance",  #642 (line in Coconut source)
    "DRadiantIntensity",  #643 (line in Coconut source)
    "RadiantIntensity",  #644 (line in Coconut source)
    "DRadiance",  #645 (line in Coconut source)
    "Radiance",  #646 (line in Coconut source)
    "DHeatCapacity",  #647 (line in Coconut source)
    "DEntropy",  #648 (line in Coconut source)
    "HeatCapacity",  #649 (line in Coconut source)
    "Entropy",  #650 (line in Coconut source)
    "DSpecificHeatCapacity",  #651 (line in Coconut source)
    "DSpecificEntropy",  #652 (line in Coconut source)
    "SpecificHeatCapacity",  #653 (line in Coconut source)
    "SpecificEntropy",  #654 (line in Coconut source)
    "DThermalConductivity",  #655 (line in Coconut source)
    "ThermalConductivity",  #656 (line in Coconut source)
    "DEnergyDensity",  #657 (line in Coconut source)
    "EnergyDensity",  #658 (line in Coconut source)
    "DElectricFieldStrength",  #659 (line in Coconut source)
    "ElectricFieldStrength",  #660 (line in Coconut source)
    "DElectricChargeDensity",  #661 (line in Coconut source)
    "ElectricChargeDensity",  #662 (line in Coconut source)
    "DElectricFluxDensity",  #663 (line in Coconut source)
    "ElectricFluxDensity",  #664 (line in Coconut source)
    "DPermittivity",  #665 (line in Coconut source)
    "Permittivity",  #666 (line in Coconut source)
    "DPermeability",  #667 (line in Coconut source)
    "Permeability",  #668 (line in Coconut source)
    "DMolarEnergy",  #669 (line in Coconut source)
    "MolarEnergy",  #670 (line in Coconut source)
    "DMolarEntropy",  #671 (line in Coconut source)
    "DMolarHeatCapacity",  #672 (line in Coconut source)
    "MolarEntropy",  #673 (line in Coconut source)
    "MolarHeatCapacity",  #674 (line in Coconut source)
    "DExposure",  #675 (line in Coconut source)
    "Exposure",  #676 (line in Coconut source)
    "DAbsorbedDoseRate",  #677 (line in Coconut source)
    "AbsorbedDoseRate",  #678 (line in Coconut source)
    "DImpulse",  #679 (line in Coconut source)
    "Impulse",  #680 (line in Coconut source)
    "DMomentum",  #681 (line in Coconut source)
    "Momentum",  #682 (line in Coconut source)
    "DMassFlow",  #683 (line in Coconut source)
    "MassFlow",  #684 (line in Coconut source)
    "DVolumeFlow",  #685 (line in Coconut source)
    "VolumeFlow",  #686 (line in Coconut source)
    "DGravitationalParameter",  #687 (line in Coconut source)
    "GravitationalParameter",  #688 (line in Coconut source)
    "DKinematicViscosity",  #689 (line in Coconut source)
    "KinematicViscosity",  #690 (line in Coconut source)
    "DFirstMassMoment",  #691 (line in Coconut source)
    "FirstMassMoment",  #692 (line in Coconut source)
    "DMomentOfInertia",  #693 (line in Coconut source)
    "MomentOfInertia",  #694 (line in Coconut source)
    "DAngularMomentum",  #695 (line in Coconut source)
    "AngularMomentum",  #696 (line in Coconut source)
    "DThermalResistivity",  #697 (line in Coconut source)
    "ThermalResistivity",  #698 (line in Coconut source)
    "DThermalConductance",  #699 (line in Coconut source)
    "ThermalConductance",  #700 (line in Coconut source)
    "DThermalResistance",  #701 (line in Coconut source)
    "ThermalResistance",  #702 (line in Coconut source)
    "DHeatTransferCoefficient",  #703 (line in Coconut source)
    "HeatTransferCoefficient",  #704 (line in Coconut source)
    "DThermalAdmittance",  #705 (line in Coconut source)
    "ThermalAdmittance",  #706 (line in Coconut source)
    "DThermalInsulance",  #707 (line in Coconut source)
    "ThermalInsulance",  #708 (line in Coconut source)
    "DJerk",  #709 (line in Coconut source)
    "Jerk",  #710 (line in Coconut source)
    "Angle",  #711 (line in Coconut source)
    "DAngle",  #712 (line in Coconut source)
    "Thrust",  #713 (line in Coconut source)
    "DThrust",  #714 (line in Coconut source)
    "Torque",  #715 (line in Coconut source)
    "DTorque",  #716 (line in Coconut source)
    "EnergyPerUnitMass",  #717 (line in Coconut source)
    "DEnergyPerUnitMass",  #718 (line in Coconut source)
    "square",  #719 (line in Coconut source)
    "cubic"]  #720 (line in Coconut source)

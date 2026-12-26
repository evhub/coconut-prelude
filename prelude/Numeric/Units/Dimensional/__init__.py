#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6cf06b7

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Numeric/Units/Dimensional/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric.Units.Dimensional (the dimensional package): arithmetic with physical
quantities, which knows about units and checks dimensions.

    from prelude.Numeric.Units.Dimensional.Prelude import *

    def escapeVelocity(m: Mass[float], r: Length[float]) -> Velocity[float]:
        g = 6.6720e-11 * newton * meter**2 / kilo(gram)**2
        return sqrt(2 * g * m / r)

    earth = escapeVelocity(5.97e24 * kilo(gram), 6371 * kilo(meter))
    showIn(kilo(meter) / second, earth)     # 11.18... km / s
    earth + 1 * meter                       # DimensionError: + needs two of the same dimension, ...

A number times a unit is a quantity, which prints in the SI's units, and
showIn and `/~` give it in others. Plain numbers are dimensionless quantities,
so Haskell's _2 and 2 *~ one can be 2.

Haskell's operators are here too, for numbers and units (`*~`, `/~`) and
containers of them (`*~~`, `/~~`):

    from prelude.Numeric.Units.Dimensional import operator *~, operator /~

    v = 90 *~ kilo(meter) / hour            # like any custom operator, it comes after / and before +
    v /~ meter / second                     # 25.0

pyright checks what's added and compared, as far as it knows the types: a
product has any dimension, since there's no arithmetic in Python's types, until
it's given a type (as escapeVelocity's result is). Everything's checked at
runtime.

The dimensions' names are in Dimensions, those of quantities in Quantities,
and units in SIUnits and NonSI. Prelude has most of them.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #36 (line in Coconut source)
    import typing as T  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    try:  #36 (line in Coconut source)
        T = _coconut.typing  #36 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #36 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #36 (line in Coconut source)

from prelude.base.classes import fmap  #38 (line in Coconut source)
from prelude.base.foldable import toList  #39 (line in Coconut source)
from prelude.base.num import acos  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.base.num import acosh  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.base.num import asin  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.base.num import asinh  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.base.num import atan  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.base.num import atan2  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.base.num import atanh  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.base.num import cos  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.base.num import cosh  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.base.num import exp  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.base.num import expm1  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.base.num import log  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.base.num import log1p  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.base.num import logBase  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.base.num import negate  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.base.num import pi  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.base.num import signum  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.base.num import sin  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.base.num import sinh  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.base.num import sqrt  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.base.num import tan  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.base.num import tanh  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Control.Lens.Iso import iso  #64 (line in Coconut source)
from prelude.Control.Lens.Type import Iso  #65 (line in Coconut source)
from prelude.Data.ExactPi import Approximate  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.Data.ExactPi import asExactPi  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.Data.ExactPi import Exact  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.Data.ExactPi import ExactPi  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.Numeric import log1mexp  # NOQA (re-exported)  #67 (line in Coconut source)
from prelude.Numeric import log1pexp  # NOQA (re-exported)  #67 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DAmountOfSubstance  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DElectricCurrent  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import Dim  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import Dimension  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import dimension  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DimensionError  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DLength  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DLuminousIntensity  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DMass  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DOne  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DThermodynamicTemperature  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DTime  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Internal import Dimensionless  # NOQA (re-exported)  #82 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Internal import measured  # NOQA (re-exported)  #82 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Internal import mkUnitQ  # NOQA (re-exported)  #82 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Internal import mkUnitR  # NOQA (re-exported)  #82 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Internal import mkUnitZ  # NOQA (re-exported)  #82 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Internal import nroot  # NOQA (re-exported)  #82 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Internal import numberOf  # NOQA (re-exported)  #82 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Internal import one  # NOQA (re-exported)  #82 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Internal import Quantity  # NOQA (re-exported)  #82 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Internal import showIn  # NOQA (re-exported)  #82 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Internal import siUnit  # NOQA (re-exported)  #82 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Internal import strengthen  # NOQA (re-exported)  #82 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Internal import Unit  # NOQA (re-exported)  #82 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import AmountOfSubstance  # NOQA (re-exported)  #97 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import ElectricCurrent  # NOQA (re-exported)  #97 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import Length  # NOQA (re-exported)  #97 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import LuminousIntensity  # NOQA (re-exported)  #97 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import Mass  # NOQA (re-exported)  #97 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import ThermodynamicTemperature  # NOQA (re-exported)  #97 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Quantities import Time  # NOQA (re-exported)  #97 (line in Coconut source)



@_coconut_tco  #113 (line in Coconut source)
def _coconut_op_U2a_U7e(x: T.Any, unit: Unit[T.Any]) -> Quantity[T.Any, T.Any]:  #113 (line in Coconut source)
    """
    (*~) :: Num a => a -> Unit m d a -> Quantity d a
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(measured)(x, unit)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2a_U7e)  #113 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def _coconut_op_U2f_U7e(x: Quantity[T.Any, T.Any], unit: Unit[T.Any]) -> T.Any:  #120 (line in Coconut source)
    """
    (/~) :: Fractional a => Quantity d a -> Unit m d a -> a
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(numberOf)(x, unit)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2f_U7e)  #120 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def _coconut_op_U2a_U7e_U7e(xs: T.Any, unit: Unit[T.Any]) -> T.Any:  #127 (line in Coconut source)
    """
    (*~~) :: (Functor f, Num a) => f a -> Unit m d a -> f (Quantity d a)
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_complex_partial(measured, {1: unit}, 2, ()), xs)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2a_U7e_U7e)  #127 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def _coconut_op_U2f_U7e_U7e(xs: T.Any, unit: Unit[T.Any]) -> T.Any:  #134 (line in Coconut source)
    """
    (/~~) :: (Functor f, Fractional a) => f (Quantity d a) -> Unit m d a -> f a
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_complex_partial(numberOf, {1: unit}, 2, ()), xs)  #138 (line in Coconut source)


# Numbers:


# 0 of any unit
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2f_U7e_U7e)  #134 (line in Coconut source)


_0: Quantity[T.Any, int] = Quantity(0, None)  #145 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #145 (line in Coconut source)
_1: Dimensionless[int] = Quantity(1)  #146 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #146 (line in Coconut source)
_2: Dimensionless[int] = Quantity(2)  #147 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #147 (line in Coconut source)
_3: Dimensionless[int] = Quantity(3)  #148 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #148 (line in Coconut source)
_4: Dimensionless[int] = Quantity(4)  #149 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #149 (line in Coconut source)
_5: Dimensionless[int] = Quantity(5)  #150 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #150 (line in Coconut source)
_6: Dimensionless[int] = Quantity(6)  #151 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #151 (line in Coconut source)
_7: Dimensionless[int] = Quantity(7)  #152 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #152 (line in Coconut source)
_8: Dimensionless[int] = Quantity(8)  #153 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #153 (line in Coconut source)
_9: Dimensionless[int] = Quantity(9)  #154 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #154 (line in Coconut source)
tau: float = 2 * pi  #155 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #155 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #158 (line in Coconut source)

def recip(x: Quantity[T.Any, _coconut_typevar_A_0]) -> Quantity[T.Any, _coconut_typevar_A_0]:  #158 (line in Coconut source)
    """
    recip :: Fractional a => Quantity d a -> Quantity (Recip d) a
    """  #161 (line in Coconut source)
    return 1 / x  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recip)  #158 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #165 (line in Coconut source)

@_coconut_tco  #168 (line in Coconut source)
def cbrt(x: Quantity[T.Any, _coconut_typevar_A_1]) -> Quantity[T.Any, _coconut_typevar_A_1]:  #165 (line in Coconut source)
    """
    cbrt :: Floating a => Quantity d a -> Quantity (Cbrt d) a
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(nroot)(3, x)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cbrt)  #165 (line in Coconut source)


_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #172 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #172 (line in Coconut source)

def sum(xs: _coconut.typing.Iterable[Quantity[_coconut_typevar_D_0, _coconut_typevar_A_2]]) -> Quantity[_coconut_typevar_D_0, _coconut_typevar_A_2]:  #172 (line in Coconut source)
    """
    sum :: (Num a, Foldable f) => f (Quantity d a) -> Quantity d a
    -- of none, it's 0 of any unit
    """  #176 (line in Coconut source)
    return reduce((_coconut.operator.add), toList(xs), T.cast(T.Any, _0))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum)  #172 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #180 (line in Coconut source)

def product(xs: _coconut.typing.Iterable[Quantity[T.Any, _coconut_typevar_A_3]]) -> Quantity[T.Any, _coconut_typevar_A_3]:  #180 (line in Coconut source)
    """
    product :: (Num a, Foldable f) => f (Dimensionless a) -> Dimensionless a
    -- (Haskell's is only for plain numbers, since the result's type can't depend on how many there are)
    """  #184 (line in Coconut source)
    return reduce((_coconut.operator.mul), toList(xs), T.cast(T.Any, _1))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product)  #180 (line in Coconut source)


_coconut_typevar_D_1 = _coconut.typing.TypeVar("_coconut_typevar_D_1", infer_variance=True)  #188 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #188 (line in Coconut source)

def mean(xs: _coconut.typing.Iterable[Quantity[_coconut_typevar_D_1, _coconut_typevar_A_4]]) -> Quantity[_coconut_typevar_D_1, _coconut_typevar_A_4]:  #188 (line in Coconut source)
    """
    mean :: (Fractional a, Foldable f) => f (Quantity d a) -> Quantity d a
    """  #191 (line in Coconut source)
    every = [*toList(xs),]  #192 (line in Coconut source)
    return sum(every) / len(every)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mean)  #188 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def dimensionlessLength(xs: T.Any) -> Dimensionless[int]:  #196 (line in Coconut source)
    """
    dimensionlessLength :: (Num a, Foldable f) => f b -> Dimensionless a
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(Quantity)(len([*toList(xs),]))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dimensionlessLength)  #196 (line in Coconut source)


_coconut_typevar_D_2 = _coconut.typing.TypeVar("_coconut_typevar_D_2", infer_variance=True)  #203 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #203 (line in Coconut source)

def nFromTo(  #203 (line in Coconut source)
    first: Quantity[_coconut_typevar_D_2, _coconut_typevar_A_5],  #204 (line in Coconut source)
    last: Quantity[_coconut_typevar_D_2, _coconut_typevar_A_5],  #205 (line in Coconut source)
    n: int  #206 (line in Coconut source)
    ) -> T.List[Quantity[_coconut_typevar_D_2, _coconut_typevar_A_5]]:  #207 (line in Coconut source)
    """
    nFromTo :: (Fractional a, Integral b) => Quantity d a -> Quantity d a -> b -> [Quantity d a]
    -- the first, n between them, and the last, equally far apart
    """  #211 (line in Coconut source)
    between = max(0, n)  #212 (line in Coconut source)
    return [  #213 (line in Coconut source)
        *(first + (last - first) * (i / (between + 1)) for i in range(between + 1)), last]  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nFromTo)  #203 (line in Coconut source)


_coconut_typevar_D_3 = _coconut.typing.TypeVar("_coconut_typevar_D_3", infer_variance=True)  #218 (line in Coconut source)

@_coconut_tco  #222 (line in Coconut source)
def changeRep(func: _coconut.typing.Callable[[T.Any], T.Any], x: Quantity[_coconut_typevar_D_3, T.Any]) -> Quantity[_coconut_typevar_D_3, T.Any]:  #218 (line in Coconut source)
    """
    changeRep :: (KnownVariant v, Real a, Fractional b) => Dimensional v d a -> Dimensional v d b
    -- with another type of number: changeRep(Fraction, x)
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(Quantity)(func(x.value), x.dim)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(changeRep)  #218 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def asLens(unit: Unit[T.Any]) -> Iso:  #226 (line in Coconut source)
    """
    asLens :: Fractional a => Unit m d a -> Lens' (Quantity d a) a
    -- how many of a unit something is, as an optic: over(asLens(hour), (.+1), t)
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(iso)(_coconut_complex_partial(numberOf, {1: unit}, 2, ()), _coconut_complex_partial(measured, {1: unit}, 2, ()))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asLens)  #226 (line in Coconut source)


__all__ = ["_coconut_op_U2a_U7e", "_coconut_op_U2f_U7e", "_coconut_op_U2a_U7e_U7e", "_coconut_op_U2f_U7e_U7e",  #234 (line in Coconut source)
    "acos",  #239 (line in Coconut source)
    "acosh",  #240 (line in Coconut source)
    "asin",  #241 (line in Coconut source)
    "asinh",  #242 (line in Coconut source)
    "atan",  #243 (line in Coconut source)
    "atan2",  #244 (line in Coconut source)
    "atanh",  #245 (line in Coconut source)
    "cos",  #246 (line in Coconut source)
    "cosh",  #247 (line in Coconut source)
    "exp",  #248 (line in Coconut source)
    "expm1",  #249 (line in Coconut source)
    "log",  #250 (line in Coconut source)
    "log1p",  #251 (line in Coconut source)
    "logBase",  #252 (line in Coconut source)
    "negate",  #253 (line in Coconut source)
    "pi",  #254 (line in Coconut source)
    "signum",  #255 (line in Coconut source)
    "sin",  #256 (line in Coconut source)
    "sinh",  #257 (line in Coconut source)
    "sqrt",  #258 (line in Coconut source)
    "tan",  #259 (line in Coconut source)
    "tanh",  #260 (line in Coconut source)
    "Approximate",  #261 (line in Coconut source)
    "asExactPi",  #262 (line in Coconut source)
    "Exact",  #263 (line in Coconut source)
    "ExactPi",  #264 (line in Coconut source)
    "log1mexp",  #265 (line in Coconut source)
    "log1pexp",  #266 (line in Coconut source)
    "DAmountOfSubstance",  #267 (line in Coconut source)
    "DElectricCurrent",  #268 (line in Coconut source)
    "Dim",  #269 (line in Coconut source)
    "Dimension",  #270 (line in Coconut source)
    "dimension",  #271 (line in Coconut source)
    "DimensionError",  #272 (line in Coconut source)
    "DLength",  #273 (line in Coconut source)
    "DLuminousIntensity",  #274 (line in Coconut source)
    "DMass",  #275 (line in Coconut source)
    "DOne",  #276 (line in Coconut source)
    "DThermodynamicTemperature",  #277 (line in Coconut source)
    "DTime",  #278 (line in Coconut source)
    "Dimensionless",  #279 (line in Coconut source)
    "measured",  #280 (line in Coconut source)
    "mkUnitQ",  #281 (line in Coconut source)
    "mkUnitR",  #282 (line in Coconut source)
    "mkUnitZ",  #283 (line in Coconut source)
    "nroot",  #284 (line in Coconut source)
    "numberOf",  #285 (line in Coconut source)
    "one",  #286 (line in Coconut source)
    "Quantity",  #287 (line in Coconut source)
    "showIn",  #288 (line in Coconut source)
    "siUnit",  #289 (line in Coconut source)
    "strengthen",  #290 (line in Coconut source)
    "Unit",  #291 (line in Coconut source)
    "AmountOfSubstance",  #292 (line in Coconut source)
    "ElectricCurrent",  #293 (line in Coconut source)
    "Length",  #294 (line in Coconut source)
    "LuminousIntensity",  #295 (line in Coconut source)
    "Mass",  #296 (line in Coconut source)
    "ThermodynamicTemperature",  #297 (line in Coconut source)
    "Time",  #298 (line in Coconut source)
    "recip",  #299 (line in Coconut source)
    "cbrt",  #300 (line in Coconut source)
    "sum",  #301 (line in Coconut source)
    "product",  #302 (line in Coconut source)
    "mean",  #303 (line in Coconut source)
    "dimensionlessLength",  #304 (line in Coconut source)
    "nFromTo",  #305 (line in Coconut source)
    "changeRep",  #306 (line in Coconut source)
    "asLens",  #307 (line in Coconut source)
    "_0",  #308 (line in Coconut source)
    "_1",  #309 (line in Coconut source)
    "_2",  #310 (line in Coconut source)
    "_3",  #311 (line in Coconut source)
    "_4",  #312 (line in Coconut source)
    "_5",  #313 (line in Coconut source)
    "_6",  #314 (line in Coconut source)
    "_7",  #315 (line in Coconut source)
    "_8",  #316 (line in Coconut source)
    "_9",  #317 (line in Coconut source)
    "tau"]  #318 (line in Coconut source)

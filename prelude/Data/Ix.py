#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9777a6f1

# Compiled with Coconut version 3.3.1-post_dev3
# This file was compiled from Ix.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Ix: types whose values can be used as array indices: ints, chars,
Bools, Orderings, other Enum types, and tuples of them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev3', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
_coconut_pop_path = False
if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
    if _coconut_cached__coconut__ is not None:
        _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_cached__coconut__
        del _coconut_sys.modules['__coconut__']
    _coconut_sys.path.insert(0, _coconut_file_dir)
    _coconut_pop_path = True
    _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
    if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_reiterable, _coconut_self_match_types, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)
import itertools as _itertools  #7 (line in Coconut source)
import math as _math  #8 (line in Coconut source)

from prelude.base.enum import enumFromTo  #10 (line in Coconut source)
from prelude.base.enum import fromEnum  #10 (line in Coconut source)


@_coconut_tco  #13 (line in Coconut source)
def range_(bounds: (_coconut.typing.Tuple[T.Any, T.Any])) -> T.List[T.Any]:  #13 (line in Coconut source)
    """
    range :: Ix a => (a, a) -> [a]
    -- all the indices between the bounds, in order (tuples vary their
    --  last component fastest)
    """  #18 (line in Coconut source)
    lo, hi = bounds  #19 (line in Coconut source)
    if (isinstance)(lo, tuple):  #20 (line in Coconut source)
        return [tuple(ix) for ix in _itertools.product(*(range_((l, h)) for l, h in zip(lo, hi)))]  #21 (line in Coconut source)
    return _coconut_tail_call(list, enumFromTo(lo, hi))  #22 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(range_)  #24 (line in Coconut source)

def inRange(bounds: (_coconut.typing.Tuple[T.Any, T.Any]), ix: T.Any) -> bool:  #25 (line in Coconut source)
    """
    inRange :: Ix a => (a, a) -> a -> Bool
    """  #28 (line in Coconut source)
    lo, hi = bounds  #29 (line in Coconut source)
    if (isinstance)(lo, tuple):  #30 (line in Coconut source)
        return len(ix) == len(lo) and all((inRange((l, h), i) for l, h, i in zip(lo, hi, ix)))  #31 (line in Coconut source)
    return fromEnum(lo) <= fromEnum(ix) <= fromEnum(hi)  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inRange)  #34 (line in Coconut source)

@_coconut_tco  #35 (line in Coconut source)
def rangeSize(bounds: (_coconut.typing.Tuple[T.Any, T.Any])) -> int:  #35 (line in Coconut source)
    """
    rangeSize :: Ix a => (a, a) -> Int
    """  #38 (line in Coconut source)
    lo, hi = bounds  #39 (line in Coconut source)
    if (isinstance)(lo, tuple):  #40 (line in Coconut source)
        return _coconut_tail_call(_math.prod, (rangeSize((l, h)) for l, h in zip(lo, hi)))  #41 (line in Coconut source)
    return _coconut_tail_call(max, 0, fromEnum(hi) - fromEnum(lo) + 1)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rangeSize)  #44 (line in Coconut source)

@_coconut_tco  #45 (line in Coconut source)
def index(bounds: (_coconut.typing.Tuple[T.Any, T.Any]), ix: T.Any) -> int:  #45 (line in Coconut source)
    """
    index :: Ix a => (a, a) -> a -> Int
    -- the position of ix in range(bounds); raises IndexError if ix is out
    --  of range
    """  #50 (line in Coconut source)
    if not inRange(bounds, ix):  #51 (line in Coconut source)
        raise IndexError("Ix.index: index {_coconut_format_0!r} out of range {_coconut_format_1!r}".format(_coconut_format_0=(ix), _coconut_format_1=(bounds)))  #52 (line in Coconut source)
    lo, hi = bounds  #53 (line in Coconut source)
    if (isinstance)(lo, tuple):  #54 (line in Coconut source)
        return _coconut_tail_call(reduce, lambda acc, lhi: acc * rangeSize((lhi[0], lhi[1])) + index((lhi[0], lhi[1]), lhi[2]), zip(lo, hi, ix), 0)  #55 (line in Coconut source)
    return fromEnum(ix) - fromEnum(lo)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #62 (line in Coconut source)

__all__ = ["range_", "inRange", "rangeSize", "index"]  #63 (line in Coconut source)

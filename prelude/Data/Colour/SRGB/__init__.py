#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1436324b

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Data/Colour/SRGB/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Colour.SRGB: colours as the numbers that screens, files, and most other
libraries use.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
import re as _re  #7 (line in Coconut source)

from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.types import error  #10 (line in Coconut source)
from prelude.Data.Colour import Colour  #11 (line in Coconut source)
from prelude.Data.Colour.RGBSpace import RGB  #12 (line in Coconut source)
from prelude.Data.Colour.SRGB.Linear import toRGB  #13 (line in Coconut source)


def _transfer(light: float) -> float:  #16 (line in Coconut source)
    return (  #18 (line in Coconut source)
        1.0  #17 (line in Coconut source)
        if light == 1  #18 (line in Coconut source)
        else 12.92 * light  #19 (line in Coconut source)
        if light <= 0.0031308  #20 (line in Coconut source)
        else 1.055 * light**(1 / 2.4) - 0.055)  #21 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_transfer)  #16 (line in Coconut source)


def _from_transfer(x: float) -> float:  #25 (line in Coconut source)
    return (1.0 if x == 1 else x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055)**2.4)  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_transfer)  #25 (line in Coconut source)


@_coconut_tco  #30 (line in Coconut source)
def sRGB(r: float, g: float, b: float) -> Colour:  #30 (line in Coconut source)
    """
    sRGB :: b -> b -> b -> Colour b
    -- from numbers from 0 to 1
    """  #34 (line in Coconut source)
    return _coconut_tail_call_of(Colour)(_from_transfer(r), _from_transfer(g), _from_transfer(b))  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sRGB)  #30 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def toSRGB(c: Colour) -> RGB[float]:  #38 (line in Coconut source)
    """
    toSRGB :: Colour b -> RGB b
    """  #41 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_transfer, toRGB(c))  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSRGB)  #38 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def sRGB24(r: int, g: int, b: int) -> Colour:  #45 (line in Coconut source)
    """
    sRGB24 :: Word8 -> Word8 -> Word8 -> Colour b
    -- from numbers from 0 to 255
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(sRGB)(r / 255, g / 255, b / 255)  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sRGB24)  #45 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def toSRGB24(c: Colour) -> RGB[int]:  #53 (line in Coconut source)
    """
    toSRGB24 :: Colour b -> RGB Word8
    -- the nearest that there is
    """  #57 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda x: max(0, min(255, round(255 * x))), toSRGB(c))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSRGB24)  #53 (line in Coconut source)


def sRGB24show(c: Colour) -> str:  #61 (line in Coconut source)
    """
    sRGB24show :: Colour b -> String
    -- as "#rrggbb"
    """  #65 (line in Coconut source)
    return "#" + "".join([f"{x:02x}" for x in tuple.__iter__(toSRGB24(c))])  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sRGB24show)  #61 (line in Coconut source)


def sRGB24shows(c: Colour, s: str) -> str:  #69 (line in Coconut source)
    """
    sRGB24shows :: Colour b -> ShowS
    """  #72 (line in Coconut source)
    return sRGB24show(c) + s  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sRGB24shows)  #69 (line in Coconut source)


def sRGB24reads(s: str) -> T.List[(_coconut.typing.Tuple[Colour, str])]:  #76 (line in Coconut source)
    """
    sRGB24reads :: ReadS (Colour b)
    """  #79 (line in Coconut source)
    _coconut_where_m_0 = _re.match("#?" + "([0-9a-fA-F]{2})" * 3, s)  #85 (line in Coconut source)


    return ([] if  #80 (line in Coconut source)
        _coconut_where_m_0 is None  #82 (line in Coconut source)
        else [(sRGB24(*[int(pair, 16) for pair in _coconut_where_m_0.groups()]), s[_coconut_where_m_0.end():]),])  #83 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sRGB24reads)  #76 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def sRGB24read(s: str) -> Colour:  #88 (line in Coconut source)
    """
    sRGB24read :: String -> Colour b
    -- of "#rrggbb" or "rrggbb"
    """  #92 (line in Coconut source)
    _coconut_case_match_to_0 = sRGB24reads(s)  #93 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #94 (line in Coconut source)
    if TYPE_CHECKING:  #94 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #94 (line in Coconut source)
        _coconut_match_set_name_c = _coconut.unmatched  #94 (line in Coconut source)
        c = _coconut.unmatched  #94 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #94 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #94 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2) and (_coconut_match_temp_0[1] == ""):  #94 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_match_temp_0[0]  #94 (line in Coconut source)
            _coconut_case_match_check_0 = True  #94 (line in Coconut source)
    if _coconut_case_match_check_0:  #94 (line in Coconut source)
        c = _coconut_match_set_name_c  #94 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #94 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [(c, "")]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #94 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #94 (line in Coconut source)
        return c  #94 (line in Coconut source)
    return _coconut_tail_call_of(error)("Data.Colour.SRGB.sRGB24read: no parse")  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sRGB24read)  #88 (line in Coconut source)


__all__ = [  #98 (line in Coconut source)
    "sRGB",  #99 (line in Coconut source)
    "toSRGB",  #100 (line in Coconut source)
    "sRGB24",  #101 (line in Coconut source)
    "toSRGB24",  #102 (line in Coconut source)
    "sRGB24show",  #103 (line in Coconut source)
    "sRGB24shows",  #104 (line in Coconut source)
    "sRGB24reads",  #105 (line in Coconut source)
    "sRGB24read"]  #106 (line in Coconut source)

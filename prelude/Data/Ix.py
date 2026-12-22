#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xea04f194

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../prelude-source/Data/Ix.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Ix: types whose values can be used as array indices: ints, chars,
Bools, Orderings, other Enum types, and tuples of them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
import math as _math  #7 (line in Coconut source)

from prelude.base.enum import enumFromTo  #9 (line in Coconut source)
from prelude.base.enum import fromEnum  #9 (line in Coconut source)


if TYPE_CHECKING:  #12 (line in Coconut source)
    def range_(bounds: (_coconut.typing.Tuple[T.Any, T.Any])) -> T.List[T.Any]:  #12 (line in Coconut source)
        """
    range :: Ix a => (a, a) -> [a]
    -- all the indices between the bounds, in order (tuples vary their
    --  last component fastest)
    """  #12 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    @_coconut_match_params('1 bounds', {"bounds": '(_coconut.typing.Tuple[T.Any, T.Any])', "return": 'T.List[T.Any]'})  #12 (line in Coconut source)
    def range_(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #12 (line in Coconut source)
        """
    range :: Ix a => (a, a) -> [a]
    -- all the indices between the bounds, in order (tuples vary their
    --  last component fastest)
    """  #12 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #12 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #12 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #12 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #12 (line in Coconut source)
        if TYPE_CHECKING:  #12 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #12 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #12 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #12 (line in Coconut source)
        if not _coconut_match_check_0:  #19 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) == 2):  #19 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #19 (line in Coconut source)
                _coconut_match_temp_0 = False  #19 (line in Coconut source)
                _coconut_match_set_name_lo = _coconut_sentinel  #19 (line in Coconut source)
                _coconut_match_set_name_hi = _coconut_sentinel  #19 (line in Coconut source)
                if TYPE_CHECKING:  #19 (line in Coconut source)
                    lo = _coconut_sentinel  #19 (line in Coconut source)
                    hi = _coconut_sentinel  #19 (line in Coconut source)
                if _coconut_match_args_len == 1:  #19 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #19 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2) and ((isinstance)(_coconut_match_temp_1[0], tuple)):  #19 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)  #19 (line in Coconut source)
                        _coconut_match_set_name_lo = _coconut_match_temp_1[0]  #19 (line in Coconut source)
                        _coconut_match_set_name_hi = _coconut_match_temp_1[1]  #19 (line in Coconut source)
                        if not _coconut_match_kwargs:  #19 (line in Coconut source)
                            _coconut_match_check_0 = True  #19 (line in Coconut source)
                if _coconut_match_check_0:  #19 (line in Coconut source)
                    if _coconut_match_set_name_lo is not _coconut_sentinel:  #19 (line in Coconut source)
                        lo = _coconut_match_set_name_lo  #19 (line in Coconut source)
                    if _coconut_match_set_name_hi is not _coconut_sentinel:  #19 (line in Coconut source)
                        hi = _coconut_match_set_name_hi  #19 (line in Coconut source)
                if _coconut_match_check_0 and (_coconut_match_temp_0):  #19 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def range_:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #19 (line in Coconut source)

            if _coconut_match_check_0:  #19 (line in Coconut source)

                    return (list)(cartesian_product(*(range_((l, h)) for l, h in zip(lo, hi))))  #19 (line in Coconut source)

        if not _coconut_match_check_0:  #20 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) == 2):  #20 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #20 (line in Coconut source)
                _coconut_match_temp_2 = False  #20 (line in Coconut source)
                _coconut_match_set_name_lo = _coconut_sentinel  #20 (line in Coconut source)
                _coconut_match_set_name_hi = _coconut_sentinel  #20 (line in Coconut source)
                if TYPE_CHECKING:  #20 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #20 (line in Coconut source)
                    lo = _coconut_sentinel  #20 (line in Coconut source)
                    hi = _coconut_sentinel  #20 (line in Coconut source)
                if _coconut_match_args_len == 1:  #20 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #20 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #20 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)  #20 (line in Coconut source)
                        _coconut_match_set_name_lo = _coconut_match_temp_3[0]  #20 (line in Coconut source)
                        _coconut_match_set_name_hi = _coconut_match_temp_3[1]  #20 (line in Coconut source)
                        if not _coconut_match_kwargs:  #20 (line in Coconut source)
                            _coconut_match_check_0 = True  #20 (line in Coconut source)
                if _coconut_match_check_0:  #20 (line in Coconut source)
                    if _coconut_match_set_name_lo is not _coconut_sentinel:  #20 (line in Coconut source)
                        lo = _coconut_match_set_name_lo  #20 (line in Coconut source)
                    if _coconut_match_set_name_hi is not _coconut_sentinel:  #20 (line in Coconut source)
                        hi = _coconut_match_set_name_hi  #20 (line in Coconut source)
                if _coconut_match_check_0 and (_coconut_match_temp_2):  #20 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def range_:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #20 (line in Coconut source)

            if _coconut_match_check_0:  #20 (line in Coconut source)

                    return list(enumFromTo(lo, hi))  #20 (line in Coconut source)



        if _coconut_match_check_0 is False:  #12 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def range_:', _coconut_match_args)  #12 (line in Coconut source)




if TYPE_CHECKING:  #23 (line in Coconut source)
    def inRange(bounds: (_coconut.typing.Tuple[T.Any, T.Any]), ix: T.Any) -> bool:  #23 (line in Coconut source)
        """
    inRange :: Ix a => (a, a) -> a -> Bool
    """  #23 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    @_coconut_match_params('1 bounds, ix', {"bounds": '(_coconut.typing.Tuple[T.Any, T.Any])', "ix": 'T.Any', "return": 'bool'})  #23 (line in Coconut source)
    def inRange(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #23 (line in Coconut source)
        """
    inRange :: Ix a => (a, a) -> a -> Bool
    """  #23 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #23 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #23 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #23 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #23 (line in Coconut source)
        if TYPE_CHECKING:  #23 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #23 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #23 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #23 (line in Coconut source)
        if not _coconut_match_check_1:  #28 (line in Coconut source)
            if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) == 2):  #28 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #28 (line in Coconut source)
                _coconut_match_temp_4 = False  #28 (line in Coconut source)
                _coconut_match_set_name_lo = _coconut_sentinel  #28 (line in Coconut source)
                _coconut_match_set_name_hi = _coconut_sentinel  #28 (line in Coconut source)
                _coconut_match_set_name_ix = _coconut_sentinel  #28 (line in Coconut source)
                if TYPE_CHECKING:  #28 (line in Coconut source)
                    lo = _coconut_sentinel  #28 (line in Coconut source)
                    hi = _coconut_sentinel  #28 (line in Coconut source)
                    ix = _coconut_sentinel  #28 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("ix" in _coconut_match_kwargs)):  #28 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #28 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ix")  #28 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2) and ((isinstance)(_coconut_match_temp_5[0], tuple)):  #28 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)  #28 (line in Coconut source)
                        _coconut_match_set_name_lo = _coconut_match_temp_5[0]  #28 (line in Coconut source)
                        _coconut_match_set_name_hi = _coconut_match_temp_5[1]  #28 (line in Coconut source)
                        _coconut_match_set_name_ix = _coconut_match_temp_6  #28 (line in Coconut source)
                        if not _coconut_match_kwargs:  #28 (line in Coconut source)
                            _coconut_match_check_1 = True  #28 (line in Coconut source)
                if _coconut_match_check_1:  #28 (line in Coconut source)
                    if _coconut_match_set_name_lo is not _coconut_sentinel:  #28 (line in Coconut source)
                        lo = _coconut_match_set_name_lo  #28 (line in Coconut source)
                    if _coconut_match_set_name_hi is not _coconut_sentinel:  #28 (line in Coconut source)
                        hi = _coconut_match_set_name_hi  #28 (line in Coconut source)
                    if _coconut_match_set_name_ix is not _coconut_sentinel:  #28 (line in Coconut source)
                        ix = _coconut_match_set_name_ix  #28 (line in Coconut source)
                if _coconut_match_check_1 and (_coconut_match_temp_4):  #28 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def inRange:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #28 (line in Coconut source)

            if _coconut_match_check_1:  #28 (line in Coconut source)

                    return len(ix) == len(lo) and all((inRange((l, h), i) for l, h, i in zip(lo, hi, ix)))  #28 (line in Coconut source)

        if not _coconut_match_check_1:  #31 (line in Coconut source)
            if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) == 2):  #31 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #31 (line in Coconut source)
                _coconut_match_temp_7 = False  #31 (line in Coconut source)
                _coconut_match_set_name_lo = _coconut_sentinel  #31 (line in Coconut source)
                _coconut_match_set_name_hi = _coconut_sentinel  #31 (line in Coconut source)
                _coconut_match_set_name_ix = _coconut_sentinel  #31 (line in Coconut source)
                if TYPE_CHECKING:  #31 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #31 (line in Coconut source)
                    lo = _coconut_sentinel  #31 (line in Coconut source)
                    hi = _coconut_sentinel  #31 (line in Coconut source)
                    ix = _coconut_sentinel  #31 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("ix" in _coconut_match_kwargs)):  #31 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #31 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ix")  #31 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_8, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 2):  #31 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)  #31 (line in Coconut source)
                        _coconut_match_set_name_lo = _coconut_match_temp_8[0]  #31 (line in Coconut source)
                        _coconut_match_set_name_hi = _coconut_match_temp_8[1]  #31 (line in Coconut source)
                        _coconut_match_set_name_ix = _coconut_match_temp_9  #31 (line in Coconut source)
                        if not _coconut_match_kwargs:  #31 (line in Coconut source)
                            _coconut_match_check_1 = True  #31 (line in Coconut source)
                if _coconut_match_check_1:  #31 (line in Coconut source)
                    if _coconut_match_set_name_lo is not _coconut_sentinel:  #31 (line in Coconut source)
                        lo = _coconut_match_set_name_lo  #31 (line in Coconut source)
                    if _coconut_match_set_name_hi is not _coconut_sentinel:  #31 (line in Coconut source)
                        hi = _coconut_match_set_name_hi  #31 (line in Coconut source)
                    if _coconut_match_set_name_ix is not _coconut_sentinel:  #31 (line in Coconut source)
                        ix = _coconut_match_set_name_ix  #31 (line in Coconut source)
                if _coconut_match_check_1 and (_coconut_match_temp_7):  #31 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def inRange:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #31 (line in Coconut source)

            if _coconut_match_check_1:  #31 (line in Coconut source)

                    return fromEnum(lo) <= fromEnum(ix) <= fromEnum(hi)  #31 (line in Coconut source)



        if _coconut_match_check_1 is False:  #23 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def inRange:', _coconut_match_args)  #23 (line in Coconut source)




if TYPE_CHECKING:  #34 (line in Coconut source)
    @_coconut_tco  #34 (line in Coconut source)
    def rangeSize(bounds: (_coconut.typing.Tuple[T.Any, T.Any])) -> int:  #34 (line in Coconut source)
        """
    rangeSize :: Ix a => (a, a) -> Int
    """  #34 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    @_coconut_tco  #34 (line in Coconut source)
    @_coconut_match_params('1 bounds', {"bounds": '(_coconut.typing.Tuple[T.Any, T.Any])', "return": 'int'})  #37 (line in Coconut source)
    def rangeSize(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #34 (line in Coconut source)
        """
    rangeSize :: Ix a => (a, a) -> Int
    """  #34 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #34 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #34 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #34 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #34 (line in Coconut source)
        if TYPE_CHECKING:  #34 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #34 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #34 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #34 (line in Coconut source)
        if not _coconut_match_check_2:  #39 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) == 2):  #39 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #39 (line in Coconut source)
                _coconut_match_temp_10 = False  #39 (line in Coconut source)
                _coconut_match_set_name_lo = _coconut_sentinel  #39 (line in Coconut source)
                _coconut_match_set_name_hi = _coconut_sentinel  #39 (line in Coconut source)
                if TYPE_CHECKING:  #39 (line in Coconut source)
                    lo = _coconut_sentinel  #39 (line in Coconut source)
                    hi = _coconut_sentinel  #39 (line in Coconut source)
                if _coconut_match_args_len == 1:  #39 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #39 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2) and ((isinstance)(_coconut_match_temp_11[0], tuple)):  #39 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)  #39 (line in Coconut source)
                        _coconut_match_set_name_lo = _coconut_match_temp_11[0]  #39 (line in Coconut source)
                        _coconut_match_set_name_hi = _coconut_match_temp_11[1]  #39 (line in Coconut source)
                        if not _coconut_match_kwargs:  #39 (line in Coconut source)
                            _coconut_match_check_2 = True  #39 (line in Coconut source)
                if _coconut_match_check_2:  #39 (line in Coconut source)
                    if _coconut_match_set_name_lo is not _coconut_sentinel:  #39 (line in Coconut source)
                        lo = _coconut_match_set_name_lo  #39 (line in Coconut source)
                    if _coconut_match_set_name_hi is not _coconut_sentinel:  #39 (line in Coconut source)
                        hi = _coconut_match_set_name_hi  #39 (line in Coconut source)
                if _coconut_match_check_2 and (_coconut_match_temp_10):  #39 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def rangeSize:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #39 (line in Coconut source)

            if _coconut_match_check_2:  #39 (line in Coconut source)

                    return _coconut_tail_call_of(_math.prod)((rangeSize((l, h)) for l, h in zip(lo, hi)))  #39 (line in Coconut source)

        if not _coconut_match_check_2:  #40 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) == 2):  #40 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #40 (line in Coconut source)
                _coconut_match_temp_12 = False  #40 (line in Coconut source)
                _coconut_match_set_name_lo = _coconut_sentinel  #40 (line in Coconut source)
                _coconut_match_set_name_hi = _coconut_sentinel  #40 (line in Coconut source)
                if TYPE_CHECKING:  #40 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #40 (line in Coconut source)
                    lo = _coconut_sentinel  #40 (line in Coconut source)
                    hi = _coconut_sentinel  #40 (line in Coconut source)
                if _coconut_match_args_len == 1:  #40 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #40 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_13, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) == 2):  #40 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)  #40 (line in Coconut source)
                        _coconut_match_set_name_lo = _coconut_match_temp_13[0]  #40 (line in Coconut source)
                        _coconut_match_set_name_hi = _coconut_match_temp_13[1]  #40 (line in Coconut source)
                        if not _coconut_match_kwargs:  #40 (line in Coconut source)
                            _coconut_match_check_2 = True  #40 (line in Coconut source)
                if _coconut_match_check_2:  #40 (line in Coconut source)
                    if _coconut_match_set_name_lo is not _coconut_sentinel:  #40 (line in Coconut source)
                        lo = _coconut_match_set_name_lo  #40 (line in Coconut source)
                    if _coconut_match_set_name_hi is not _coconut_sentinel:  #40 (line in Coconut source)
                        hi = _coconut_match_set_name_hi  #40 (line in Coconut source)
                if _coconut_match_check_2 and (_coconut_match_temp_12):  #40 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def rangeSize:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #40 (line in Coconut source)

            if _coconut_match_check_2:  #40 (line in Coconut source)

                    return max(0, fromEnum(hi) - fromEnum(lo) + 1)  #40 (line in Coconut source)



        if _coconut_match_check_2 is False:  #34 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def rangeSize:', _coconut_match_args)  #34 (line in Coconut source)




if TYPE_CHECKING:  #43 (line in Coconut source)
    def index(bounds: (_coconut.typing.Tuple[T.Any, T.Any]), ix: T.Any) -> int:  #43 (line in Coconut source)
        """
    index :: Ix a => (a, a) -> a -> Int
    -- the position of ix in range(bounds); raises IndexError if ix is out
    --  of range
    """  #43 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    @_coconut_match_params('0 bounds, ix', {"bounds": '(_coconut.typing.Tuple[T.Any, T.Any])', "ix": 'T.Any', "return": 'int'})  #43 (line in Coconut source)
    def index(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #43 (line in Coconut source)
        """
    index :: Ix a => (a, a) -> a -> Int
    -- the position of ix in range(bounds); raises IndexError if ix is out
    --  of range
    """  #43 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #43 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #43 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #43 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #43 (line in Coconut source)
        if TYPE_CHECKING:  #43 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #43 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #43 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #43 (line in Coconut source)
        if not _coconut_match_check_3:  #50 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #50 (line in Coconut source)
            _coconut_match_set_name_bounds = _coconut_sentinel  #50 (line in Coconut source)
            _coconut_match_set_name_ix = _coconut_sentinel  #50 (line in Coconut source)
            if TYPE_CHECKING:  #50 (line in Coconut source)
                bounds = _coconut_sentinel  #50 (line in Coconut source)
                ix = _coconut_sentinel  #50 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("bounds" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ix" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("bounds")  #50 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ix")  #50 (line in Coconut source)
                _coconut_match_set_name_bounds = _coconut_match_temp_14  #50 (line in Coconut source)
                _coconut_match_set_name_ix = _coconut_match_temp_15  #50 (line in Coconut source)
                if not _coconut_match_kwargs:  #50 (line in Coconut source)
                    _coconut_match_check_3 = True  #50 (line in Coconut source)
            if _coconut_match_check_3:  #50 (line in Coconut source)
                if _coconut_match_set_name_bounds is not _coconut_sentinel:  #50 (line in Coconut source)
                    bounds = _coconut_match_set_name_bounds  #50 (line in Coconut source)
                if _coconut_match_set_name_ix is not _coconut_sentinel:  #50 (line in Coconut source)
                    ix = _coconut_match_set_name_ix  #50 (line in Coconut source)
            if _coconut_match_check_3 and not (not inRange(bounds, ix)):  #50 (line in Coconut source)
                _coconut_match_check_3 = False  #50 (line in Coconut source)

            if _coconut_match_check_3:  #50 (line in Coconut source)

                    if TYPE_CHECKING:  #50 (line in Coconut source)
                        assert not inRange(bounds, ix)  #50 (line in Coconut source)
                    raise IndexError("Ix.index: index {_coconut_format_0!r} out of range {_coconut_format_1!r}".format(_coconut_format_0=(ix), _coconut_format_1=(bounds)))  #51 (line in Coconut source)
# the indices of tuples are in row-major order

        if not _coconut_match_check_3:  #53 (line in Coconut source)
            if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) == 2):  #53 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #53 (line in Coconut source)
                _coconut_match_temp_16 = False  #53 (line in Coconut source)
                _coconut_match_set_name_lo = _coconut_sentinel  #53 (line in Coconut source)
                _coconut_match_set_name_hi = _coconut_sentinel  #53 (line in Coconut source)
                _coconut_match_set_name_ix = _coconut_sentinel  #53 (line in Coconut source)
                if TYPE_CHECKING:  #53 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #53 (line in Coconut source)
                    lo = _coconut_sentinel  #53 (line in Coconut source)
                    hi = _coconut_sentinel  #53 (line in Coconut source)
                    ix = _coconut_sentinel  #53 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("ix" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #53 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ix")  #53 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_17, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 2) and ((isinstance)(_coconut_match_temp_17[0], tuple)):  #53 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)  #53 (line in Coconut source)
                        _coconut_match_set_name_lo = _coconut_match_temp_17[0]  #53 (line in Coconut source)
                        _coconut_match_set_name_hi = _coconut_match_temp_17[1]  #53 (line in Coconut source)
                        _coconut_match_set_name_ix = _coconut_match_temp_18  #53 (line in Coconut source)
                        if not _coconut_match_kwargs:  #53 (line in Coconut source)
                            _coconut_match_check_3 = True  #53 (line in Coconut source)
                if _coconut_match_check_3:  #53 (line in Coconut source)
                    if _coconut_match_set_name_lo is not _coconut_sentinel:  #53 (line in Coconut source)
                        lo = _coconut_match_set_name_lo  #53 (line in Coconut source)
                    if _coconut_match_set_name_hi is not _coconut_sentinel:  #53 (line in Coconut source)
                        hi = _coconut_match_set_name_hi  #53 (line in Coconut source)
                    if _coconut_match_set_name_ix is not _coconut_sentinel:  #53 (line in Coconut source)
                        ix = _coconut_match_set_name_ix  #53 (line in Coconut source)
                if _coconut_match_check_3 and (_coconut_match_temp_16):  #53 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def index:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #53 (line in Coconut source)

            if _coconut_match_check_3:  #53 (line in Coconut source)

                    if TYPE_CHECKING:  #58 (line in Coconut source)
                        _coconut_lambda_0 = (lambda acc, _coconut_lambda_arg_1: ([(acc * rangeSize((l, h)) + index((l, h), i)) for [l, h, i] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #58 (line in Coconut source)
                    else:  #58 (line in Coconut source)
                        @_coconut_match_params('2 acc, _coconut_match_arg_1')  #58 (line in Coconut source)
                        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #58 (line in Coconut source)
                            _coconut_match_check_4 = False  #58 (line in Coconut source)
                            _coconut_match_temp_19 = False  #58 (line in Coconut source)
                            _coconut_match_set_name_acc = _coconut_sentinel  #58 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_sentinel  #58 (line in Coconut source)
                            _coconut_match_set_name_h = _coconut_sentinel  #58 (line in Coconut source)
                            _coconut_match_set_name_i = _coconut_sentinel  #58 (line in Coconut source)
                            if TYPE_CHECKING:  #58 (line in Coconut source)
                                acc = _coconut_sentinel  #58 (line in Coconut source)
                                l = _coconut_sentinel  #58 (line in Coconut source)
                                h = _coconut_sentinel  #58 (line in Coconut source)
                                i = _coconut_sentinel  #58 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #58 (line in Coconut source)
                            if _coconut_match_first_arg is not _coconut_sentinel:  #58 (line in Coconut source)
                                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #58 (line in Coconut source)
                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #58 (line in Coconut source)
                            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #58 (line in Coconut source)
                                _coconut_match_set_name_acc = _coconut_match_args[0]  #58 (line in Coconut source)
                                _coconut_match_temp_20 = _coconut_match_args[1]  #58 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_20, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 3):  #58 (line in Coconut source)
                                    _coconut_match_temp_19 = _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)  #58 (line in Coconut source)
                                    _coconut_match_set_name_l = _coconut_match_temp_20[0]  #58 (line in Coconut source)
                                    _coconut_match_set_name_h = _coconut_match_temp_20[1]  #58 (line in Coconut source)
                                    _coconut_match_set_name_i = _coconut_match_temp_20[2]  #58 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #58 (line in Coconut source)
                                        _coconut_match_check_4 = True  #58 (line in Coconut source)
                            if _coconut_match_check_4:  #58 (line in Coconut source)
                                if _coconut_match_set_name_acc is not _coconut_sentinel:  #58 (line in Coconut source)
                                    acc = _coconut_match_set_name_acc  #58 (line in Coconut source)
                                if _coconut_match_set_name_l is not _coconut_sentinel:  #58 (line in Coconut source)
                                    l = _coconut_match_set_name_l  #58 (line in Coconut source)
                                if _coconut_match_set_name_h is not _coconut_sentinel:  #58 (line in Coconut source)
                                    h = _coconut_match_set_name_h  #58 (line in Coconut source)
                                if _coconut_match_set_name_i is not _coconut_sentinel:  #58 (line in Coconut source)
                                    i = _coconut_match_set_name_i  #58 (line in Coconut source)
                            if _coconut_match_check_4 and (_coconut_match_temp_19):  #58 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def (acc, (l, h, i)) => acc * rangeSize((l, h)) + index((l, h), i)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #58 (line in Coconut source)
                            if _coconut_match_check_4 is False:  #58 (line in Coconut source)
                                raise _coconut_FunctionMatchError('(def (acc, (l, h, i)) => acc * rangeSize((l, h)) + index((l, h), i)),', _coconut_match_args)  #58 (line in Coconut source)
                            return acc * rangeSize((l, h)) + index((l, h), i)  #58 (line in Coconut source)

                    return reduce((((lambda acc, _coconut_lambda_arg_1: ([(acc * rangeSize((l, h)) + index((l, h), i)) for [l, h, i] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), zip(lo, hi, ix), 0)  #53 (line in Coconut source)

        if not _coconut_match_check_3:  #58 (line in Coconut source)
            if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) == 2):  #58 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #58 (line in Coconut source)
                _coconut_match_temp_21 = False  #58 (line in Coconut source)
                _coconut_match_set_name_lo = _coconut_sentinel  #58 (line in Coconut source)
                _coconut_match_set_name_ix = _coconut_sentinel  #58 (line in Coconut source)
                if TYPE_CHECKING:  #58 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #58 (line in Coconut source)
                    lo = _coconut_sentinel  #58 (line in Coconut source)
                    ix = _coconut_sentinel  #58 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("ix" in _coconut_match_kwargs)):  #58 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #58 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ix")  #58 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_22, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_22) == 2):  #58 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)  #58 (line in Coconut source)
                        _coconut_match_set_name_lo = _coconut_match_temp_22[0]  #58 (line in Coconut source)
                        _coconut_match_set_name_ix = _coconut_match_temp_23  #58 (line in Coconut source)
                        if not _coconut_match_kwargs:  #58 (line in Coconut source)
                            _coconut_match_check_3 = True  #58 (line in Coconut source)
                if _coconut_match_check_3:  #58 (line in Coconut source)
                    if _coconut_match_set_name_lo is not _coconut_sentinel:  #58 (line in Coconut source)
                        lo = _coconut_match_set_name_lo  #58 (line in Coconut source)
                    if _coconut_match_set_name_ix is not _coconut_sentinel:  #58 (line in Coconut source)
                        ix = _coconut_match_set_name_ix  #58 (line in Coconut source)
                if _coconut_match_check_3 and (_coconut_match_temp_21):  #58 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def index:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #58 (line in Coconut source)

            if _coconut_match_check_3:  #58 (line in Coconut source)

                    return fromEnum(ix) - fromEnum(lo)  #58 (line in Coconut source)



        if _coconut_match_check_3 is False:  #43 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def index:', _coconut_match_args)  #43 (line in Coconut source)




__all__ = ["range_", "inRange", "rangeSize", "index"]  #61 (line in Coconut source)

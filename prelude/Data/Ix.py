#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x43a8a065

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Data/Ix.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Ix: types whose values can be used as array indices: ints, chars,
Bools, Orderings, other Enum types, and tuples of them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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
import math as _math  #7 (line in Coconut source)

from prelude.base.classes import _is_plain_tuple  #9 (line in Coconut source)
from prelude.base.enum import enumFromTo  #10 (line in Coconut source)
from prelude.base.enum import fromEnum  #10 (line in Coconut source)


if TYPE_CHECKING:  #13 (line in Coconut source)
    def range_(bounds: (_coconut.typing.Tuple[T.Any, T.Any])) -> T.List[T.Any]:  #13 (line in Coconut source)
        """
    range :: Ix a => (a, a) -> [a]
    -- all the indices between the bounds, in order (tuples vary their
    --  last component fastest)
    """  #13 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((bounds,)))  #20 (line in Coconut source)
        _coconut_case_item_0 = bounds  #20 (line in Coconut source)
        if _coconut.bool():  #20 (line in Coconut source)
            _coconut_case_lo_0 = _coconut_sentinel  #20 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #20 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #20 (line in Coconut source)
            _coconut_case_item_1 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #20 (line in Coconut source)
            _coconut_case_hi_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #20 (line in Coconut source)
            return ((list)(cartesian_product(*(range_((l, h)) for l, h in zip(_coconut_case_lo_0, _coconut_case_hi_0)))))  #21 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((bounds,)))  #23 (line in Coconut source)
        if _coconut.isinstance(bounds, _coconut.abc.Sequence) and _coconut.len(bounds) == 2:  #23 (line in Coconut source)
            _coconut_case_lo_1 = _coconut_sentinel  #23 (line in Coconut source)
            _coconut_case_hi_1 = bounds[1]  # pyright: ignore[reportGeneralTypeIssues]  #23 (line in Coconut source)
            return list(enumFromTo(_coconut_case_lo_1, _coconut_case_hi_1))  #23 (line in Coconut source)


        raise _coconut.NotImplementedError  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    @_coconut_match_params('1 bounds', {"bounds": '(_coconut.typing.Tuple[T.Any, T.Any])', "return": 'T.List[T.Any]'})  #13 (line in Coconut source)
    def range_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #13 (line in Coconut source)
        """
    range :: Ix a => (a, a) -> [a]
    -- all the indices between the bounds, in order (tuples vary their
    --  last component fastest)
    """  #13 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #13 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #13 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #13 (line in Coconut source)
        if not _coconut_match_check_0:  #20 (line in Coconut source)
            if _coconut_match_args_len == 1:  #20 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #20 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2) and ((_is_plain_tuple)(_coconut_match_temp_0[0])):  #20 (line in Coconut source)
                    _coconut_match_set_name_lo = _coconut_match_temp_0[0]  #20 (line in Coconut source)
                    _coconut_match_set_name_hi = _coconut_match_temp_0[1]  #20 (line in Coconut source)
                    if not _coconut_match_kwargs:  #20 (line in Coconut source)
                        _coconut_match_check_0 = True  #20 (line in Coconut source)
            if _coconut_match_check_0:  #20 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #20 (line in Coconut source)
                hi = _coconut_match_set_name_hi  #20 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #20 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((lo `_is_plain_tuple`, hi))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #20 (line in Coconut source)

                return ((list)(cartesian_product(*(range_((l, h)) for l, h in zip(lo, hi)))))  #21 (line in Coconut source)

        if not _coconut_match_check_0:  #23 (line in Coconut source)
            if _coconut_match_args_len == 1:  #23 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #23 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #23 (line in Coconut source)
                    _coconut_match_set_name_lo = _coconut_match_temp_1[0]  #23 (line in Coconut source)
                    _coconut_match_set_name_hi = _coconut_match_temp_1[1]  #23 (line in Coconut source)
                    if not _coconut_match_kwargs:  #23 (line in Coconut source)
                        _coconut_match_check_0 = True  #23 (line in Coconut source)
            if _coconut_match_check_0:  #23 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #23 (line in Coconut source)
                hi = _coconut_match_set_name_hi  #23 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #23 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((lo, hi))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #23 (line in Coconut source)

                return list(enumFromTo(lo, hi))  #23 (line in Coconut source)



        if _coconut_match_check_0 is False:  #13 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def range_', _coconut_match_args, _coconut_match_kwargs)  #13 (line in Coconut source)




if TYPE_CHECKING:  #26 (line in Coconut source)
    def inRange(bounds: (_coconut.typing.Tuple[T.Any, T.Any]), ix: T.Any) -> bool:  #26 (line in Coconut source)
        """
    inRange :: Ix a => (a, a) -> a -> Bool
    """  #26 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((bounds,)))  #31 (line in Coconut source)
        _coconut_case_item_2 = bounds  #31 (line in Coconut source)
        if _coconut.bool():  #31 (line in Coconut source)
            _coconut_case_lo_2 = _coconut_sentinel  #31 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence)  #31 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #31 (line in Coconut source)
            _coconut_case_item_3 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #31 (line in Coconut source)
            _coconut_case_hi_2 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #31 (line in Coconut source)
            return len(ix) == len(_coconut_case_lo_2) and all(  #31 (line in Coconut source)
                (inRange((l, h), i) for l, h, i in zip(_coconut_case_lo_2, _coconut_case_hi_2, ix)))  #32 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((bounds,)))  #34 (line in Coconut source)
        if _coconut.isinstance(bounds, _coconut.abc.Sequence) and _coconut.len(bounds) == 2:  #34 (line in Coconut source)
            _coconut_case_lo_3 = _coconut_sentinel  #34 (line in Coconut source)
            _coconut_case_hi_3 = bounds[1]  # pyright: ignore[reportGeneralTypeIssues]  #34 (line in Coconut source)
            return fromEnum(_coconut_case_lo_3) <= fromEnum(ix) <= fromEnum(_coconut_case_hi_3)  #34 (line in Coconut source)


        raise _coconut.NotImplementedError  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    @_coconut_match_params('1 bounds, ix', {"bounds": '(_coconut.typing.Tuple[T.Any, T.Any])', "ix": 'T.Any', "return": 'bool'})  #26 (line in Coconut source)
    def inRange(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #26 (line in Coconut source)
        """
    inRange :: Ix a => (a, a) -> a -> Bool
    """  #26 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #26 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #26 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #26 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #26 (line in Coconut source)
        if not _coconut_match_check_1:  #31 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #31 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("ix" in _coconut_match_kwargs)):  #31 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #31 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ix")  #31 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2) and ((_is_plain_tuple)(_coconut_match_temp_2[0])):  #31 (line in Coconut source)
                    _coconut_match_set_name_lo = _coconut_match_temp_2[0]  #31 (line in Coconut source)
                    _coconut_match_set_name_hi = _coconut_match_temp_2[1]  #31 (line in Coconut source)
                    _coconut_match_set_name_ix = _coconut_match_temp_3  #31 (line in Coconut source)
                    if not _coconut_match_kwargs:  #31 (line in Coconut source)
                        _coconut_match_check_1 = True  #31 (line in Coconut source)
            if _coconut_match_check_1:  #31 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #31 (line in Coconut source)
                hi = _coconut_match_set_name_hi  #31 (line in Coconut source)
                ix = _coconut_match_set_name_ix  #31 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #31 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((lo `_is_plain_tuple`, hi), ix)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #31 (line in Coconut source)

                return len(ix) == len(lo) and all(  #31 (line in Coconut source)
                    (inRange((l, h), i) for l, h, i in zip(lo, hi, ix)))  #32 (line in Coconut source)

        if not _coconut_match_check_1:  #34 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #34 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("ix" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #34 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ix")  #34 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2):  #34 (line in Coconut source)
                    _coconut_match_set_name_lo = _coconut_match_temp_4[0]  #34 (line in Coconut source)
                    _coconut_match_set_name_hi = _coconut_match_temp_4[1]  #34 (line in Coconut source)
                    _coconut_match_set_name_ix = _coconut_match_temp_5  #34 (line in Coconut source)
                    if not _coconut_match_kwargs:  #34 (line in Coconut source)
                        _coconut_match_check_1 = True  #34 (line in Coconut source)
            if _coconut_match_check_1:  #34 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #34 (line in Coconut source)
                hi = _coconut_match_set_name_hi  #34 (line in Coconut source)
                ix = _coconut_match_set_name_ix  #34 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #34 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((lo, hi), ix)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #34 (line in Coconut source)

                return fromEnum(lo) <= fromEnum(ix) <= fromEnum(hi)  #34 (line in Coconut source)



        if _coconut_match_check_1 is False:  #26 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def inRange', _coconut_match_args, _coconut_match_kwargs)  #26 (line in Coconut source)




if TYPE_CHECKING:  #37 (line in Coconut source)
    @_coconut_tco  #37 (line in Coconut source)
    def rangeSize(bounds: (_coconut.typing.Tuple[T.Any, T.Any])) -> int:  #37 (line in Coconut source)
        """
    rangeSize :: Ix a => (a, a) -> Int
    """  #37 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((bounds,)))  #42 (line in Coconut source)
        _coconut_case_item_4 = bounds  #42 (line in Coconut source)
        if _coconut.bool():  #42 (line in Coconut source)
            _coconut_case_lo_4 = _coconut_sentinel  #42 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence)  #42 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #42 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #42 (line in Coconut source)
            _coconut_case_hi_4 = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #42 (line in Coconut source)
            return _math.prod(  #42 (line in Coconut source)
                (rangeSize((l, h)) for l, h in zip(_coconut_case_lo_4, _coconut_case_hi_4)))  #43 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((bounds,)))  #45 (line in Coconut source)
        if _coconut.isinstance(bounds, _coconut.abc.Sequence) and _coconut.len(bounds) == 2:  #45 (line in Coconut source)
            _coconut_case_lo_5 = _coconut_sentinel  #45 (line in Coconut source)
            _coconut_case_hi_5 = bounds[1]  # pyright: ignore[reportGeneralTypeIssues]  #45 (line in Coconut source)
            return max(0, fromEnum(_coconut_case_hi_5) - fromEnum(_coconut_case_lo_5) + 1)  #45 (line in Coconut source)


        raise _coconut.NotImplementedError  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    @_coconut_tco  #37 (line in Coconut source)
    @_coconut_match_params('1 bounds', {"bounds": '(_coconut.typing.Tuple[T.Any, T.Any])', "return": 'int'})  #37 (line in Coconut source)
    def rangeSize(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #37 (line in Coconut source)
        """
    rangeSize :: Ix a => (a, a) -> Int
    """  #37 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #37 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #37 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #37 (line in Coconut source)
        if not _coconut_match_check_2:  #42 (line in Coconut source)
            if _coconut_match_args_len == 1:  #42 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #42 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2) and ((_is_plain_tuple)(_coconut_match_temp_6[0])):  #42 (line in Coconut source)
                    _coconut_match_set_name_lo = _coconut_match_temp_6[0]  #42 (line in Coconut source)
                    _coconut_match_set_name_hi = _coconut_match_temp_6[1]  #42 (line in Coconut source)
                    if not _coconut_match_kwargs:  #42 (line in Coconut source)
                        _coconut_match_check_2 = True  #42 (line in Coconut source)
            if _coconut_match_check_2:  #42 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #42 (line in Coconut source)
                hi = _coconut_match_set_name_hi  #42 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #42 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((lo `_is_plain_tuple`, hi))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #42 (line in Coconut source)

                return _coconut_tail_call_of(_math.prod)(  #42 (line in Coconut source)
                    (rangeSize((l, h)) for l, h in zip(lo, hi)))  #43 (line in Coconut source)

        if not _coconut_match_check_2:  #45 (line in Coconut source)
            if _coconut_match_args_len == 1:  #45 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #45 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2):  #45 (line in Coconut source)
                    _coconut_match_set_name_lo = _coconut_match_temp_7[0]  #45 (line in Coconut source)
                    _coconut_match_set_name_hi = _coconut_match_temp_7[1]  #45 (line in Coconut source)
                    if not _coconut_match_kwargs:  #45 (line in Coconut source)
                        _coconut_match_check_2 = True  #45 (line in Coconut source)
            if _coconut_match_check_2:  #45 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #45 (line in Coconut source)
                hi = _coconut_match_set_name_hi  #45 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #45 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((lo, hi))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #45 (line in Coconut source)

                return max(0, fromEnum(hi) - fromEnum(lo) + 1)  #45 (line in Coconut source)



        if _coconut_match_check_2 is False:  #37 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def rangeSize', _coconut_match_args, _coconut_match_kwargs)  #37 (line in Coconut source)




if TYPE_CHECKING:  #48 (line in Coconut source)
    def index(bounds: (_coconut.typing.Tuple[T.Any, T.Any]), ix: T.Any) -> int:  #48 (line in Coconut source)
        """
    index :: Ix a => (a, a) -> a -> Int
    -- the position of ix in range(bounds); raises IndexError if ix is out
    --  of range
    """  #48 (line in Coconut source)

        _coconut_case_ix_0 = ix  #55 (line in Coconut source)
        if not inRange(bounds, _coconut_case_ix_0):  #55 (line in Coconut source)
            raise IndexError(f"Ix.index: index {_coconut_case_ix_0!r} out of range {bounds!r}")  #56 (line in Coconut source)
        # the indices of tuples are in row-major order
        _coconut.must_not_be_text(_coconut.matched_text((bounds,)))  #58 (line in Coconut source)
        _coconut_case_item_6 = bounds  #58 (line in Coconut source)
        if _coconut.bool():  #58 (line in Coconut source)
            _coconut_case_lo_6 = _coconut_sentinel  #58 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence)  #58 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 2  #58 (line in Coconut source)
            _coconut_case_item_7 = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #58 (line in Coconut source)
            hi = _coconut_case_item_6[1]  # pyright: ignore[reportGeneralTypeIssues]  #58 (line in Coconut source)
            if TYPE_CHECKING:  #58 (line in Coconut source)
                _coconut_lambda_0 = (lambda acc, _coconut_lambda_arg_1: ([(acc * rangeSize((l, h)) + index((l, h), i)) for [l, h, i] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #59 (line in Coconut source)
            else:  #58 (line in Coconut source)
                @_coconut_match_params('2 acc, _coconut_match_arg_1')  #58 (line in Coconut source)
                def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #58 (line in Coconut source)
                    if TYPE_CHECKING:  #58 (line in Coconut source)
                        _coconut_match_set_name_acc = _coconut.unmatched  #58 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut.unmatched  #58 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut.unmatched  #58 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut.unmatched  #58 (line in Coconut source)
                        acc = _coconut.unmatched  #59 (line in Coconut source)
                        l = _coconut.unmatched  #59 (line in Coconut source)
                        h = _coconut.unmatched  #59 (line in Coconut source)
                        i = _coconut.unmatched  #59 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #58 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #58 (line in Coconut source)
                    if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs)):  #58 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def (acc, (l, h, i))', _coconut_match_args, _coconut_match_kwargs)  #58 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_match_args[0]  #58 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #58 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 3)):  #58 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def (acc, (l, h, i))', _coconut_match_args, _coconut_match_kwargs)  #58 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_match_temp_8[0]  #58 (line in Coconut source)
                    _coconut_match_set_name_h = _coconut_match_temp_8[1]  #58 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_8[2]  #58 (line in Coconut source)
                    if _coconut_match_kwargs:  #58 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def (acc, (l, h, i))', _coconut_match_args, _coconut_match_kwargs)  #58 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #58 (line in Coconut source)
                    l = _coconut_match_set_name_l  #58 (line in Coconut source)
                    h = _coconut_match_set_name_h  #58 (line in Coconut source)
                    i = _coconut_match_set_name_i  #58 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #58 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (acc, (l, h, i))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #58 (line in Coconut source)
                    return acc * rangeSize((l, h)) + index((l, h), i)  #59 (line in Coconut source)

            return reduce(  #58 (line in Coconut source)
                (((lambda acc, _coconut_lambda_arg_1: ([(acc * rangeSize((l, h)) + index((l, h), i)) for [l, h, i] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #59 (line in Coconut source)
                zip(_coconut_case_lo_6, hi, ix),  #60 (line in Coconut source)
                0)  #61 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((bounds,)))  #63 (line in Coconut source)
        if _coconut.isinstance(bounds, _coconut.abc.Sequence) and _coconut.len(bounds) == 2:  #63 (line in Coconut source)
            _coconut_case_lo_7 = _coconut_sentinel  #63 (line in Coconut source)
            return fromEnum(ix) - fromEnum(_coconut_case_lo_7)  #63 (line in Coconut source)


        raise _coconut.NotImplementedError  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    @_coconut_match_params('0 bounds, ix', {"bounds": '(_coconut.typing.Tuple[T.Any, T.Any])', "ix": 'T.Any', "return": 'int'})  #48 (line in Coconut source)
    def index(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #48 (line in Coconut source)
        """
    index :: Ix a => (a, a) -> a -> Int
    -- the position of ix in range(bounds); raises IndexError if ix is out
    --  of range
    """  #48 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #48 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #48 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #48 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #48 (line in Coconut source)
        if not _coconut_match_check_3:  #55 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #55 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("bounds" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ix" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("bounds")  #55 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ix")  #55 (line in Coconut source)
                _coconut_match_set_name_bounds = _coconut_match_temp_9  #55 (line in Coconut source)
                _coconut_match_set_name_ix = _coconut_match_temp_10  #55 (line in Coconut source)
                if not _coconut_match_kwargs:  #55 (line in Coconut source)
                    _coconut_match_check_3 = True  #55 (line in Coconut source)
            if _coconut_match_check_3:  #55 (line in Coconut source)
                bounds = _coconut_match_set_name_bounds  #55 (line in Coconut source)
                ix = _coconut_match_set_name_ix  #55 (line in Coconut source)
                if not inRange(bounds, ix):  #55 (line in Coconut source)

                    raise IndexError(f"Ix.index: index {ix!r} out of range {bounds!r}")  #56 (line in Coconut source)

                else:  #55 (line in Coconut source)
                    _coconut_match_check_3 = False  #55 (line in Coconut source)

        if not _coconut_match_check_3:  #58 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #58 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("ix" in _coconut_match_kwargs)):  #58 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #58 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ix")  #58 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 2) and ((_is_plain_tuple)(_coconut_match_temp_11[0])):  #58 (line in Coconut source)
                    _coconut_match_set_name_lo = _coconut_match_temp_11[0]  #58 (line in Coconut source)
                    _coconut_match_set_name_hi = _coconut_match_temp_11[1]  #58 (line in Coconut source)
                    _coconut_match_set_name_ix = _coconut_match_temp_12  #58 (line in Coconut source)
                    if not _coconut_match_kwargs:  #58 (line in Coconut source)
                        _coconut_match_check_3 = True  #58 (line in Coconut source)
            if _coconut_match_check_3:  #58 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #58 (line in Coconut source)
                hi = _coconut_match_set_name_hi  #58 (line in Coconut source)
                ix = _coconut_match_set_name_ix  #58 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #58 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((lo `_is_plain_tuple`, hi), ix)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #58 (line in Coconut source)

                if TYPE_CHECKING:  #58 (line in Coconut source)
                    _coconut_lambda_0 = (lambda acc, _coconut_lambda_arg_1: ([(acc * rangeSize((l, h)) + index((l, h), i)) for [l, h, i] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #59 (line in Coconut source)
                else:  #58 (line in Coconut source)
                    @_coconut_match_params('2 acc, _coconut_match_arg_1')  #58 (line in Coconut source)
                    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #58 (line in Coconut source)
                        if TYPE_CHECKING:  #58 (line in Coconut source)
                            _coconut_match_set_name_acc = _coconut.unmatched  #58 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut.unmatched  #58 (line in Coconut source)
                            _coconut_match_set_name_h = _coconut.unmatched  #58 (line in Coconut source)
                            _coconut_match_set_name_i = _coconut.unmatched  #58 (line in Coconut source)
                            acc = _coconut.unmatched  #59 (line in Coconut source)
                            l = _coconut.unmatched  #59 (line in Coconut source)
                            h = _coconut.unmatched  #59 (line in Coconut source)
                            i = _coconut.unmatched  #59 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #58 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #58 (line in Coconut source)
                        if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs)):  #58 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def (acc, (l, h, i))', _coconut_match_args, _coconut_match_kwargs)  #58 (line in Coconut source)
                        _coconut_match_set_name_acc = _coconut_match_args[0]  #58 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[1]  #58 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 3)):  #58 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def (acc, (l, h, i))', _coconut_match_args, _coconut_match_kwargs)  #58 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_8[0]  #58 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_8[1]  #58 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_8[2]  #58 (line in Coconut source)
                        if _coconut_match_kwargs:  #58 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def (acc, (l, h, i))', _coconut_match_args, _coconut_match_kwargs)  #58 (line in Coconut source)
                        acc = _coconut_match_set_name_acc  #58 (line in Coconut source)
                        l = _coconut_match_set_name_l  #58 (line in Coconut source)
                        h = _coconut_match_set_name_h  #58 (line in Coconut source)
                        i = _coconut_match_set_name_i  #58 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #58 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (acc, (l, h, i))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #58 (line in Coconut source)
                        return acc * rangeSize((l, h)) + index((l, h), i)  #59 (line in Coconut source)

                return reduce(  #58 (line in Coconut source)
                    (((lambda acc, _coconut_lambda_arg_1: ([(acc * rangeSize((l, h)) + index((l, h), i)) for [l, h, i] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #59 (line in Coconut source)
                    zip(lo, hi, ix),  #60 (line in Coconut source)
                    0)  #61 (line in Coconut source)

        if not _coconut_match_check_3:  #63 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #63 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("ix" in _coconut_match_kwargs)):  #63 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #63 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ix")  #63 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2):  #63 (line in Coconut source)
                    _coconut_match_set_name_lo = _coconut_match_temp_13[0]  #63 (line in Coconut source)
                    _coconut_match_set_name_ix = _coconut_match_temp_14  #63 (line in Coconut source)
                    if not _coconut_match_kwargs:  #63 (line in Coconut source)
                        _coconut_match_check_3 = True  #63 (line in Coconut source)
            if _coconut_match_check_3:  #63 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #63 (line in Coconut source)
                ix = _coconut_match_set_name_ix  #63 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #63 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((lo, _), ix)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #63 (line in Coconut source)

                return fromEnum(ix) - fromEnum(lo)  #63 (line in Coconut source)



        if _coconut_match_check_3 is False:  #48 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def index', _coconut_match_args, _coconut_match_kwargs)  #48 (line in Coconut source)




__all__ = [  #66 (line in Coconut source)
    "range_",  #67 (line in Coconut source)
    "inRange",  #68 (line in Coconut source)
    "rangeSize",  #69 (line in Coconut source)
    "index"]  #70 (line in Coconut source)

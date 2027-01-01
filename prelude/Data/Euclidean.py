#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6f1eb913

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/Data/Euclidean.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Euclidean: semirings with greatest common divisors (GcdDomain), with a
division with remainder (Euclidean), and with exact division (Field), from
the semirings package. gcd, gcdExt, and the rest then work for polynomials
or Gaussian integers as well as for ints.

Instances: ints, where quotRem truncates toward zero; floats, Fractions,
complex numbers, and any other fractional numbers, which are Fields; Mod2;
and (). Another type implements __quotRem__ (and __degree__), or, to be only
a GcdDomain, __divide__ and __gcd__; __lcm__ and __coprime__ have defaults.
(So WrappedIntegral and WrappedFractional aren't needed.)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.instances import defines  #16 (line in Coconut source)
from prelude.base.instances import method  #16 (line in Coconut source)
from prelude.base.instances import noInstance  #16 (line in Coconut source)
from prelude.base.classes import asTypeOf  #17 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #17 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Nothing  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
from prelude.base import num as _num  #19 (line in Coconut source)
from prelude.Data.Semiring import Mod2  #20 (line in Coconut source)
from prelude.Data.Semiring import Ring  #20 (line in Coconut source)
from prelude.Data.Semiring import times  #20 (line in Coconut source)
from prelude.Data.Semiring import minus  #20 (line in Coconut source)
from prelude.Data.Semiring import zero  #20 (line in Coconut source)
from prelude.Data.Semiring import one  #20 (line in Coconut source)
from prelude.Data.Semiring import isZero  #20 (line in Coconut source)
from prelude.Data.Semiring import _is_num  #20 (line in Coconut source)


if TYPE_CHECKING:  #23 (line in Coconut source)
    @_coconut_tco  #23 (line in Coconut source)
    def quotRem(x: T.Any, y: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #23 (line in Coconut source)
        """
    quotRem :: Euclidean a => a -> a -> (a, a)
    -- quotRem(x, y) is (q, r) with x == q*y + r, where r is zero or has a
    --  smaller degree than y. In a Field, r is always zero
    """  #23 (line in Coconut source)

        _coconut_case_x_0 = x  #30 (line in Coconut source)
        _coconut_case_y_0 = y  #30 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__quotRem__"):  #30 (line in Coconut source)
            return method(_coconut_case_x_0, "__quotRem__")(_coconut_case_y_0)  #30 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #31 (line in Coconut source)
        _coconut_case_y_1 = y  #31 (line in Coconut source)
        if isZero(_coconut_case_y_1) and not (_is_plain_tuple)(_coconut_case_x_1):  #31 (line in Coconut source)
            raise ZeroDivisionError("divide by zero")  #32 (line in Coconut source)
        _coconut_case_item_0 = x  #33 (line in Coconut source)
        _coconut_case_item_1 = y  #33 (line in Coconut source)
        if _coconut.bool():  #33 (line in Coconut source)
            _coconut_case_x_2 = _coconut_case_y_2 = _coconut_sentinel  #33 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, int)  #33 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, int)  #33 (line in Coconut source)
            return _num.quotRem(_coconut_case_x_2, _coconut_case_y_2)  #33 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Mod2, _coconut.typing.cast(Mod2, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #34 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #34 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #34 (line in Coconut source)
            return (_coconut_case_x_3, Mod2(False))  #34 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((x,)))  #35 (line in Coconut source)
        _coconut_case_item_2 = x  #35 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((y,)))  #35 (line in Coconut source)
        _coconut_case_item_3 = y  #35 (line in Coconut source)
        if _coconut.bool():  #35 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #35 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 0  #35 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #35 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 0  #35 (line in Coconut source)
            return ((), ())  #35 (line in Coconut source)
        _coconut_case_x_4 = _coconut_case_y_3 = _coconut_sentinel  #36 (line in Coconut source)
        if (_is_num)(_coconut_case_x_4):  #36 (line in Coconut source)
            return (_coconut_case_x_4 / _coconut_case_y_3, (asTypeOf)(zero, _coconut_case_x_4))  #36 (line in Coconut source)
        _coconut_case_x_5 = _coconut_sentinel  #37 (line in Coconut source)
        return noInstance("Euclidean", _coconut_case_x_5)  #37 (line in Coconut source)


else:  #23 (line in Coconut source)
    @_coconut_tco  #23 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": '(_coconut.typing.Tuple[T.Any, T.Any])'})  #23 (line in Coconut source)
    def quotRem(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #23 (line in Coconut source)
        """
    quotRem :: Euclidean a => a -> a -> (a, a)
    -- quotRem(x, y) is (q, r) with x == q*y + r, where r is zero or has a
    --  smaller degree than y. In a Field, r is always zero
    """  #23 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #23 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #23 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #23 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #23 (line in Coconut source)
        if not _coconut_match_check_0:  #30 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #30 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #30 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #30 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #30 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #30 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_1  #30 (line in Coconut source)
                if not _coconut_match_kwargs:  #30 (line in Coconut source)
                    _coconut_match_check_0 = True  #30 (line in Coconut source)
            if _coconut_match_check_0:  #30 (line in Coconut source)
                x = _coconut_match_set_name_x  #30 (line in Coconut source)
                y = _coconut_match_set_name_y  #30 (line in Coconut source)
                if (defines)(x, "__quotRem__"):  #30 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__quotRem__"))(y)  #30 (line in Coconut source)
                else:  #30 (line in Coconut source)
                    _coconut_match_check_0 = False  #30 (line in Coconut source)

        if not _coconut_match_check_0:  #31 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #31 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #31 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #31 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #31 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #31 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_3  #31 (line in Coconut source)
                if not _coconut_match_kwargs:  #31 (line in Coconut source)
                    _coconut_match_check_0 = True  #31 (line in Coconut source)
            if _coconut_match_check_0:  #31 (line in Coconut source)
                x = _coconut_match_set_name_x  #31 (line in Coconut source)
                y = _coconut_match_set_name_y  #31 (line in Coconut source)
                if isZero(y) and not (_is_plain_tuple)(x):  #31 (line in Coconut source)

                    raise ZeroDivisionError("divide by zero")  #32 (line in Coconut source)
                else:  #31 (line in Coconut source)
                    _coconut_match_check_0 = False  #31 (line in Coconut source)

        if not _coconut_match_check_0:  #33 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #33 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #33 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #33 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #33 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_4, int):  #33 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #33 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_5, int):  #33 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_5  #33 (line in Coconut source)
                        if not _coconut_match_kwargs:  #33 (line in Coconut source)
                            _coconut_match_check_0 = True  #33 (line in Coconut source)
            if _coconut_match_check_0:  #33 (line in Coconut source)
                x = _coconut_match_set_name_x  #33 (line in Coconut source)
                y = _coconut_match_set_name_y  #33 (line in Coconut source)

                return _coconut_tail_call_of(_num.quotRem)(x, y)  #33 (line in Coconut source)

        if not _coconut_match_check_0:  #34 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #34 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #34 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Mod2):  #34 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #34 (line in Coconut source)
                    if not _coconut_match_kwargs:  #34 (line in Coconut source)
                        _coconut_match_check_0 = True  #34 (line in Coconut source)
            if _coconut_match_check_0:  #34 (line in Coconut source)
                x = _coconut_match_set_name_x  #34 (line in Coconut source)

                return (x, Mod2(False))  #34 (line in Coconut source)

        if not _coconut_match_check_0:  #35 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #35 (line in Coconut source)
            if _coconut_match_args_len == 2:  #35 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #35 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #35 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 0) and ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 0):  #35 (line in Coconut source)
                    if not _coconut_match_kwargs:  #35 (line in Coconut source)
                        _coconut_match_check_0 = True  #35 (line in Coconut source)
            if _coconut_match_check_0:  #35 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #35 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((), ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #35 (line in Coconut source)

                return ((), ())  #35 (line in Coconut source)

        if not _coconut_match_check_0:  #36 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #36 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #36 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #36 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #36 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_8  #36 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_9  #36 (line in Coconut source)
                if not _coconut_match_kwargs:  #36 (line in Coconut source)
                    _coconut_match_check_0 = True  #36 (line in Coconut source)
            if _coconut_match_check_0:  #36 (line in Coconut source)
                x = _coconut_match_set_name_x  #36 (line in Coconut source)
                y = _coconut_match_set_name_y  #36 (line in Coconut source)
                if (_is_num)(x):  #36 (line in Coconut source)

                    return (x / y, (asTypeOf)(zero, x))  #36 (line in Coconut source)
                else:  #36 (line in Coconut source)
                    _coconut_match_check_0 = False  #36 (line in Coconut source)

        if not _coconut_match_check_0:  #37 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #37 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #37 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #37 (line in Coconut source)
                if not _coconut_match_kwargs:  #37 (line in Coconut source)
                    _coconut_match_check_0 = True  #37 (line in Coconut source)
            if _coconut_match_check_0:  #37 (line in Coconut source)
                x = _coconut_match_set_name_x  #37 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Euclidean", x)  #37 (line in Coconut source)



        if _coconut_match_check_0 is False:  #23 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def quotRem', _coconut_match_args, _coconut_match_kwargs)  #23 (line in Coconut source)




def quot(x: T.Any, y: T.Any) -> T.Any:  #40 (line in Coconut source)
    """
    quot :: Euclidean a => a -> a -> a
    """  #43 (line in Coconut source)
    return quotRem(x, y)[0]  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quot)  #40 (line in Coconut source)


def rem(x: T.Any, y: T.Any) -> T.Any:  #47 (line in Coconut source)
    """
    rem :: Euclidean a => a -> a -> a
    """  #50 (line in Coconut source)
    return quotRem(x, y)[1]  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rem)  #47 (line in Coconut source)


if TYPE_CHECKING:  #54 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    def degree(x: T.Any) -> int:  #54 (line in Coconut source)
        """
    degree :: Euclidean a => a -> Natural
    """  #54 (line in Coconut source)

        _coconut_case_x_6 = x  #59 (line in Coconut source)
        if (defines)(_coconut_case_x_6, "__degree__"):  #59 (line in Coconut source)
            return method(_coconut_case_x_6, "__degree__")()  #59 (line in Coconut source)
        if _coconut.isinstance(x, int):  #60 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #60 (line in Coconut source)
            return abs(_coconut_case_x_7)  #60 (line in Coconut source)
        return 0  #61 (line in Coconut source)


else:  #54 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'int'})  #54 (line in Coconut source)
    def degree(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #54 (line in Coconut source)
        """
    degree :: Euclidean a => a -> Natural
    """  #54 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #54 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #54 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #54 (line in Coconut source)
        if not _coconut_match_check_1:  #59 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #59 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #59 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #59 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #59 (line in Coconut source)
                if not _coconut_match_kwargs:  #59 (line in Coconut source)
                    _coconut_match_check_1 = True  #59 (line in Coconut source)
            if _coconut_match_check_1:  #59 (line in Coconut source)
                x = _coconut_match_set_name_x  #59 (line in Coconut source)
                if (defines)(x, "__degree__"):  #59 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__degree__"))()  #59 (line in Coconut source)
                else:  #59 (line in Coconut source)
                    _coconut_match_check_1 = False  #59 (line in Coconut source)

        if not _coconut_match_check_1:  #60 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #60 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #60 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_11, int):  #60 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #60 (line in Coconut source)
                    if not _coconut_match_kwargs:  #60 (line in Coconut source)
                        _coconut_match_check_1 = True  #60 (line in Coconut source)
            if _coconut_match_check_1:  #60 (line in Coconut source)
                x = _coconut_match_set_name_x  #60 (line in Coconut source)

                return abs(x)  #60 (line in Coconut source)

        if not _coconut_match_check_1:  #61 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #61 (line in Coconut source)
            if _coconut_match_args_len == 1:  #61 (line in Coconut source)
                if not _coconut_match_kwargs:  #61 (line in Coconut source)
                    _coconut_match_check_1 = True  #61 (line in Coconut source)
            if _coconut_match_check_1:  #61 (line in Coconut source)

                return 0  #61 (line in Coconut source)



        if _coconut_match_check_1 is False:  #54 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def degree', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)




if TYPE_CHECKING:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    def divide(x: T.Any, y: T.Any) -> Maybe[T.Any]:  #64 (line in Coconut source)
        """
    divide :: GcdDomain a => a -> a -> Maybe a
    -- x / y, if it's exact. (Data.Field's divide gives the quotient itself)
    """  #64 (line in Coconut source)

        _coconut_case_x_8 = x  #70 (line in Coconut source)
        _coconut_case_y_4 = y  #70 (line in Coconut source)
        if (defines)(_coconut_case_x_8, "__divide__"):  #70 (line in Coconut source)
            return method(_coconut_case_x_8, "__divide__")(_coconut_case_y_4)  #70 (line in Coconut source)
        _coconut_case_x_9 = _coconut_sentinel  #71 (line in Coconut source)
        _coconut_where_q_0, _coconut_where_r_0 = quotRem(_coconut_case_x_9, y)  #72 (line in Coconut source)


        return Just(_coconut_where_q_0) if isZero(_coconut_where_r_0) else nothing  #71 (line in Coconut source)

else:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'Maybe[T.Any]'})  #64 (line in Coconut source)
    def divide(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #64 (line in Coconut source)
        """
    divide :: GcdDomain a => a -> a -> Maybe a
    -- x / y, if it's exact. (Data.Field's divide gives the quotient itself)
    """  #64 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #64 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #64 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #64 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #64 (line in Coconut source)
        if not _coconut_match_check_2:  #70 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #70 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #70 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #70 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #70 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12  #70 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_13  #70 (line in Coconut source)
                if not _coconut_match_kwargs:  #70 (line in Coconut source)
                    _coconut_match_check_2 = True  #70 (line in Coconut source)
            if _coconut_match_check_2:  #70 (line in Coconut source)
                x = _coconut_match_set_name_x  #70 (line in Coconut source)
                y = _coconut_match_set_name_y  #70 (line in Coconut source)
                if (defines)(x, "__divide__"):  #70 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__divide__"))(y)  #70 (line in Coconut source)
                else:  #70 (line in Coconut source)
                    _coconut_match_check_2 = False  #70 (line in Coconut source)

        if not _coconut_match_check_2:  #71 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #71 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #71 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #71 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_14  #71 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_15  #71 (line in Coconut source)
                if not _coconut_match_kwargs:  #71 (line in Coconut source)
                    _coconut_match_check_2 = True  #71 (line in Coconut source)
            if _coconut_match_check_2:  #71 (line in Coconut source)
                x = _coconut_match_set_name_x  #71 (line in Coconut source)
                y = _coconut_match_set_name_y  #71 (line in Coconut source)

                _coconut_where_q_0, _coconut_where_r_0 = quotRem(x, y)  #72 (line in Coconut source)


                if isZero(_coconut_where_r_0):  #71 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(_coconut_where_q_0)  #71 (line in Coconut source)
                return nothing  #71 (line in Coconut source)


        if _coconut_match_check_2 is False:  #64 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def divide', _coconut_match_args, _coconut_match_kwargs)  #64 (line in Coconut source)




if TYPE_CHECKING:  #75 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    def gcd(x: T.Any, y: T.Any) -> T.Any:  #75 (line in Coconut source)
        """
    gcd :: GcdDomain a => a -> a -> a
    -- by Euclid's algorithm; in a Field, it's always one
    """  #75 (line in Coconut source)

        _coconut_case_x_10 = x  #81 (line in Coconut source)
        _coconut_case_y_5 = y  #81 (line in Coconut source)
        if (defines)(_coconut_case_x_10, "__gcd__"):  #81 (line in Coconut source)
            return method(_coconut_case_x_10, "__gcd__")(_coconut_case_y_5)  #81 (line in Coconut source)
        _coconut_case_item_4 = x  #82 (line in Coconut source)
        _coconut_case_item_5 = y  #82 (line in Coconut source)
        if _coconut.bool():  #82 (line in Coconut source)
            _coconut_case_x_11 = _coconut_sentinel  #82 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, int)  #82 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, int)  #82 (line in Coconut source)
            _coconut_case_y_6 = _coconut_case_item_5  #82 (line in Coconut source)
            return _num.gcd(_coconut_case_x_11, _coconut_case_y_6)  #82 (line in Coconut source)
        _coconut_case_x_12 = _coconut_sentinel  #83 (line in Coconut source)
        if not (defines)(_coconut_case_x_12, "__quotRem__"):  #83 (line in Coconut source)
            return (asTypeOf)(one, _coconut_case_x_12)  #83 (line in Coconut source)
        _coconut_case_x_13 = _coconut_case_y_7 = _coconut_sentinel  #84 (line in Coconut source)
        return _coconut_case_x_13 if isZero(_coconut_case_y_7) else gcd(_coconut_case_y_7, rem(_coconut_case_x_13, _coconut_case_y_7))  #85 (line in Coconut source)


else:  #75 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #75 (line in Coconut source)
    def gcd(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #75 (line in Coconut source)
        """
    gcd :: GcdDomain a => a -> a -> a
    -- by Euclid's algorithm; in a Field, it's always one
    """  #75 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #75 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #75 (line in Coconut source)
        while True:  #75 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #75 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #75 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #75 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #75 (line in Coconut source)
            if not _coconut_match_check_3:  #81 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #81 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #81 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #81 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_16  #81 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_17  #81 (line in Coconut source)
                    if not _coconut_match_kwargs:  #81 (line in Coconut source)
                        _coconut_match_check_3 = True  #81 (line in Coconut source)
                if _coconut_match_check_3:  #81 (line in Coconut source)
                    x = _coconut_match_set_name_x  #81 (line in Coconut source)
                    y = _coconut_match_set_name_y  #81 (line in Coconut source)
                    if (defines)(x, "__gcd__"):  #81 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__gcd__"))(y)  #81 (line in Coconut source)
                    else:  #81 (line in Coconut source)
                        _coconut_match_check_3 = False  #81 (line in Coconut source)

            if not _coconut_match_check_3:  #82 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #82 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #82 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #82 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #82 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_18, int):  #82 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_18  #82 (line in Coconut source)
                        if (_coconut.isinstance)(_coconut_match_temp_19, int):  #82 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_19  #82 (line in Coconut source)
                            if not _coconut_match_kwargs:  #82 (line in Coconut source)
                                _coconut_match_check_3 = True  #82 (line in Coconut source)
                if _coconut_match_check_3:  #82 (line in Coconut source)
                    x = _coconut_match_set_name_x  #82 (line in Coconut source)
                    y = _coconut_match_set_name_y  #82 (line in Coconut source)

                    return _coconut_tail_call_of(_num.gcd)(x, y)  #82 (line in Coconut source)

            if not _coconut_match_check_3:  #83 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #83 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #83 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #83 (line in Coconut source)
                    if not _coconut_match_kwargs:  #83 (line in Coconut source)
                        _coconut_match_check_3 = True  #83 (line in Coconut source)
                if _coconut_match_check_3:  #83 (line in Coconut source)
                    x = _coconut_match_set_name_x  #83 (line in Coconut source)
                    if not (defines)(x, "__quotRem__"):  #83 (line in Coconut source)

                        return _coconut_tail_call_of((asTypeOf))(one, x)  #83 (line in Coconut source)
                    else:  #83 (line in Coconut source)
                        _coconut_match_check_3 = False  #83 (line in Coconut source)

            if not _coconut_match_check_3:  #84 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #84 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #84 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #84 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20  #84 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_21  #84 (line in Coconut source)
                    if not _coconut_match_kwargs:  #84 (line in Coconut source)
                        _coconut_match_check_3 = True  #84 (line in Coconut source)
                if _coconut_match_check_3:  #84 (line in Coconut source)
                    x = _coconut_match_set_name_x  #84 (line in Coconut source)
                    y = _coconut_match_set_name_y  #84 (line in Coconut source)

                    if isZero(y):  #85 (line in Coconut source)
                        return x  #85 (line in Coconut source)
                    try:  #85 (line in Coconut source)
                        _coconut_tre_check_0 = gcd is _coconut_recursive_func_0  #85 (line in Coconut source)
                    except _coconut.NameError:  #85 (line in Coconut source)
                        _coconut_tre_check_0 = False  #85 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #85 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(y, rem(x, y))  #85 (line in Coconut source)
                        continue  #85 (line in Coconut source)
                    else:  #85 (line in Coconut source)
                        return _coconut_tail_call_of(gcd)(y, rem(x, y))  #85 (line in Coconut source)




            if _coconut_match_check_3 is False:  #75 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def \\gcd', _coconut_match_args, _coconut_match_kwargs)  #75 (line in Coconut source)
            return None  #75 (line in Coconut source)

    _coconut_recursive_func_0 = gcd  #75 (line in Coconut source)



if TYPE_CHECKING:  #88 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    def lcm(x: T.Any, y: T.Any) -> T.Any:  #88 (line in Coconut source)
        """
    lcm :: GcdDomain a => a -> a -> a
    """  #88 (line in Coconut source)

        _coconut_case_x_14 = x  #93 (line in Coconut source)
        _coconut_case_y_8 = y  #93 (line in Coconut source)
        if (defines)(_coconut_case_x_14, "__lcm__"):  #93 (line in Coconut source)
            return method(_coconut_case_x_14, "__lcm__")(_coconut_case_y_8)  #93 (line in Coconut source)
        _coconut_case_item_6 = x  #94 (line in Coconut source)
        _coconut_case_item_7 = y  #94 (line in Coconut source)
        if _coconut.bool():  #94 (line in Coconut source)
            _coconut_case_x_15 = _coconut_sentinel  #94 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, int)  #94 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, int)  #94 (line in Coconut source)
            _coconut_case_y_9 = _coconut_case_item_7  #94 (line in Coconut source)
            return _num.lcm(_coconut_case_x_15, _coconut_case_y_9)  #94 (line in Coconut source)
        _coconut_case_x_16 = _coconut_case_y_10 = _coconut_sentinel  #95 (line in Coconut source)
        if isZero(_coconut_case_x_16) or isZero(_coconut_case_y_10):  #95 (line in Coconut source)
            return (asTypeOf)(zero, _coconut_case_x_16)  #95 (line in Coconut source)
        _coconut_case_x_17 = _coconut_sentinel  #96 (line in Coconut source)
        if not (defines)(_coconut_case_x_17, "__quotRem__") and not (defines)(_coconut_case_x_17, "__gcd__"):  #99 (line in Coconut source)
            return (asTypeOf)(one, _coconut_case_x_17)  #100 (line in Coconut source)
        _coconut_case_x_18 = _coconut_case_y_11 = _coconut_sentinel  #101 (line in Coconut source)
        return (times)(_exact(divide(_coconut_case_x_18, gcd(_coconut_case_x_18, _coconut_case_y_11))), _coconut_case_y_11)  #101 (line in Coconut source)


else:  #88 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #88 (line in Coconut source)
    def lcm(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #88 (line in Coconut source)
        """
    lcm :: GcdDomain a => a -> a -> a
    """  #88 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #88 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #88 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #88 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #88 (line in Coconut source)
        if not _coconut_match_check_4:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #93 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #93 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #93 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_22  #93 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_23  #93 (line in Coconut source)
                if not _coconut_match_kwargs:  #93 (line in Coconut source)
                    _coconut_match_check_4 = True  #93 (line in Coconut source)
            if _coconut_match_check_4:  #93 (line in Coconut source)
                x = _coconut_match_set_name_x  #93 (line in Coconut source)
                y = _coconut_match_set_name_y  #93 (line in Coconut source)
                if (defines)(x, "__lcm__"):  #93 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__lcm__"))(y)  #93 (line in Coconut source)
                else:  #93 (line in Coconut source)
                    _coconut_match_check_4 = False  #93 (line in Coconut source)

        if not _coconut_match_check_4:  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #94 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #94 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #94 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_24, int):  #94 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_24  #94 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_25, int):  #94 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_25  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_4 = True  #94 (line in Coconut source)
            if _coconut_match_check_4:  #94 (line in Coconut source)
                x = _coconut_match_set_name_x  #94 (line in Coconut source)
                y = _coconut_match_set_name_y  #94 (line in Coconut source)

                return _coconut_tail_call_of(_num.lcm)(x, y)  #94 (line in Coconut source)

        if not _coconut_match_check_4:  #95 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #95 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #95 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #95 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_26  #95 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_27  #95 (line in Coconut source)
                if not _coconut_match_kwargs:  #95 (line in Coconut source)
                    _coconut_match_check_4 = True  #95 (line in Coconut source)
            if _coconut_match_check_4:  #95 (line in Coconut source)
                x = _coconut_match_set_name_x  #95 (line in Coconut source)
                y = _coconut_match_set_name_y  #95 (line in Coconut source)
                if isZero(x) or isZero(y):  #95 (line in Coconut source)

                    return _coconut_tail_call_of((asTypeOf))(zero, x)  #95 (line in Coconut source)
                else:  #95 (line in Coconut source)
                    _coconut_match_check_4 = False  #95 (line in Coconut source)

        if not _coconut_match_check_4:  #96 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #96 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #96 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #96 (line in Coconut source)
                if not _coconut_match_kwargs:  #96 (line in Coconut source)
                    _coconut_match_check_4 = True  #96 (line in Coconut source)
            if _coconut_match_check_4:  #96 (line in Coconut source)
                x = _coconut_match_set_name_x  #96 (line in Coconut source)
                if not (defines)(x, "__quotRem__") and not (defines)(x, "__gcd__"):  #99 (line in Coconut source)

                    return _coconut_tail_call_of((asTypeOf))(one, x)  #100 (line in Coconut source)
                else:  #99 (line in Coconut source)
                    _coconut_match_check_4 = False  #96 (line in Coconut source)

        if not _coconut_match_check_4:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #101 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #101 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #101 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_28  #101 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_29  #101 (line in Coconut source)
                if not _coconut_match_kwargs:  #101 (line in Coconut source)
                    _coconut_match_check_4 = True  #101 (line in Coconut source)
            if _coconut_match_check_4:  #101 (line in Coconut source)
                x = _coconut_match_set_name_x  #101 (line in Coconut source)
                y = _coconut_match_set_name_y  #101 (line in Coconut source)

                return _coconut_tail_call_of((times))(_exact(divide(x, gcd(x, y))), y)  #101 (line in Coconut source)



        if _coconut_match_check_4 is False:  #88 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\lcm', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)




if TYPE_CHECKING:  #104 (line in Coconut source)
    def _exact(quotient: Maybe[T.Any]) -> T.Any:  #104 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #104 (line in Coconut source)
            if _coconut.isinstance(quotient, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(quotient, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #104 (line in Coconut source)
                pass  #104 (line in Coconut source)
            else:  #104 (line in Coconut source)
                _coconut.match_must_be_total(quotient)  #104 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #106 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #107 (line in Coconut source)
        if _coconut.isinstance(quotient, Just):  #106 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(quotient))[0]  #106 (line in Coconut source)
            return x  #106 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #107 (line in Coconut source)
        if _coconut.is_instance(quotient, _coconut_case_instance_1):  #107 (line in Coconut source)
            raise ValueError("lcm: violated gcd invariant")  #108 (line in Coconut source)


        raise _coconut.NotImplementedError  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    @_coconut_match_params('1 quotient', {"quotient": 'Maybe[T.Any]', "return": 'T.Any'})  #104 (line in Coconut source)
    def _exact(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #104 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
        if not _coconut_match_check_5:  #106 (line in Coconut source)
            if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #106 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #106 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, Just, 'Just', 1)  # type: _coconut_matched_fields  #106 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #106 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_31[0]  #106 (line in Coconut source)
                        if not _coconut_match_kwargs:  #106 (line in Coconut source)
                            _coconut_match_check_5 = True  #106 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #106 (line in Coconut source)
                        _coconut_match_check_5 = None  #106 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_30, Just, 'Just', 1, ())  #106 (line in Coconut source)
            if _coconut_match_check_5:  #106 (line in Coconut source)
                x = _coconut_match_set_name_x  #106 (line in Coconut source)

                return x  #106 (line in Coconut source)

        if not _coconut_match_check_5:  #107 (line in Coconut source)
            if _coconut_match_args_len == 1:  #107 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #107 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #107 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #107 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #107 (line in Coconut source)
                        if not _coconut_match_kwargs:  #107 (line in Coconut source)
                            _coconut_match_check_5 = True  #107 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #107 (line in Coconut source)
                        _coconut_match_check_5 = None  #107 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_32, Nothing, 'Nothing', 0, ())  #107 (line in Coconut source)
            if _coconut_match_check_5:  #107 (line in Coconut source)

                raise ValueError("lcm: violated gcd invariant")  #108 (line in Coconut source)



        if not _coconut_match_check_5:  #104 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _exact', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_0)  #104 (line in Coconut source)




if TYPE_CHECKING:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    def coprime(x: T.Any, y: T.Any) -> bool:  #111 (line in Coconut source)
        """
    coprime :: GcdDomain a => a -> a -> Bool
    -- whether only units divide both
    """  #111 (line in Coconut source)

        _coconut_case_x_19 = x  #117 (line in Coconut source)
        _coconut_case_y_12 = y  #117 (line in Coconut source)
        if (defines)(_coconut_case_x_19, "__coprime__"):  #117 (line in Coconut source)
            return method(_coconut_case_x_19, "__coprime__")(_coconut_case_y_12)  #117 (line in Coconut source)
        _coconut_case_x_20 = _coconut_sentinel  #118 (line in Coconut source)
        _coconut_where_common_0 = gcd(_coconut_case_x_20, y)  #121 (line in Coconut source)


        return (  #118 (line in Coconut source)
            bool(divide((asTypeOf)(one, _coconut_case_x_20), _coconut_where_common_0)) if not isZero(_coconut_where_common_0) else False)  #119 (line in Coconut source)

else:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'bool'})  #111 (line in Coconut source)
    def coprime(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #111 (line in Coconut source)
        """
    coprime :: GcdDomain a => a -> a -> Bool
    -- whether only units divide both
    """  #111 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #111 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #111 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #111 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #111 (line in Coconut source)
        if not _coconut_match_check_6:  #117 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #117 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #117 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #117 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_34  #117 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_35  #117 (line in Coconut source)
                if not _coconut_match_kwargs:  #117 (line in Coconut source)
                    _coconut_match_check_6 = True  #117 (line in Coconut source)
            if _coconut_match_check_6:  #117 (line in Coconut source)
                x = _coconut_match_set_name_x  #117 (line in Coconut source)
                y = _coconut_match_set_name_y  #117 (line in Coconut source)
                if (defines)(x, "__coprime__"):  #117 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__coprime__"))(y)  #117 (line in Coconut source)
                else:  #117 (line in Coconut source)
                    _coconut_match_check_6 = False  #117 (line in Coconut source)

        if not _coconut_match_check_6:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #118 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #118 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #118 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_36  #118 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_37  #118 (line in Coconut source)
                if not _coconut_match_kwargs:  #118 (line in Coconut source)
                    _coconut_match_check_6 = True  #118 (line in Coconut source)
            if _coconut_match_check_6:  #118 (line in Coconut source)
                x = _coconut_match_set_name_x  #118 (line in Coconut source)
                y = _coconut_match_set_name_y  #118 (line in Coconut source)

                _coconut_where_common_0 = gcd(x, y)  #121 (line in Coconut source)


                return (bool(divide((asTypeOf)(one, x), _coconut_where_common_0)) if not isZero(_coconut_where_common_0) else False)  #119 (line in Coconut source)


        if _coconut_match_check_6 is False:  #111 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def coprime', _coconut_match_args, _coconut_match_kwargs)  #111 (line in Coconut source)




@_coconut_tco  #124 (line in Coconut source)
def gcdExt(x: T.Any, y: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #124 (line in Coconut source)
    """
    gcdExt :: (Eq a, Euclidean a, Ring a) => a -> a -> (a, a)
    -- (g, s) with s*x + t*y == g for some t, where g is the gcd (or its
    --  negative)
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(_gcd_ext)((asTypeOf)(one, x), (asTypeOf)(zero, x), x, y)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gcdExt)  #124 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def _gcd_ext(s1: T.Any, s2: T.Any, r1: T.Any, r2: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #133 (line in Coconut source)
    while True:  #133 (line in Coconut source)
        if isZero(r2):  #134 (line in Coconut source)
            return r1, s1  #135 (line in Coconut source)
        q, r3 = quotRem(r1, r2)  #136 (line in Coconut source)
        try:  #137 (line in Coconut source)
            _coconut_tre_check_0 = _gcd_ext is _coconut_recursive_func_1  #137 (line in Coconut source)
        except _coconut.NameError:  #137 (line in Coconut source)
            _coconut_tre_check_0 = False  #137 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #137 (line in Coconut source)
            (s1, s2, r1, r2,) = (s2, (minus)(s1, ((times)(q, s2))), r2, r3,)  #137 (line in Coconut source)
            continue  #137 (line in Coconut source)
        else:  #137 (line in Coconut source)
            return _coconut_tail_call_of(_gcd_ext)(s2, (minus)(s1, ((times)(q, s2))), r2, r3)  #137 (line in Coconut source)
        return None  #133 (line in Coconut source)


_coconut_recursive_func_1 = _gcd_ext  #133 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gcd_ext)  #133 (line in Coconut source)


class GcdDomain(T.Protocol):  #140 (line in Coconut source)
    """
    class Semiring a => GcdDomain a where
        divide  :: a -> a -> Maybe a
        gcd     :: a -> a -> a
        lcm     :: a -> a -> a
        coprime :: a -> a -> Bool
    """  #147 (line in Coconut source)
    def __divide__(self, other: T.Any, /) -> Maybe[T.Any]:  #148 (line in Coconut source)
        ...  #148 (line in Coconut source)

    def __gcd__(self, other: T.Any, /) -> T.Any:  #149 (line in Coconut source)
        ...  #149 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #149 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #149 (line in Coconut source)

class Euclidean(T.Protocol):  #152 (line in Coconut source)
    """
    class GcdDomain a => Euclidean a where
        quotRem :: a -> a -> (a, a)
        degree  :: a -> Natural
    """  #157 (line in Coconut source)
    def __quotRem__(self, other: T.Any, /) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #158 (line in Coconut source)
        ...  #158 (line in Coconut source)

    def __degree__(self) -> int:  #159 (line in Coconut source)
        ...  #159 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #159 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #159 (line in Coconut source)

class Field(Euclidean, Ring, T.Protocol):  #162 (line in Coconut source)
    """
    class (Euclidean a, Ring a) => Field a
    -- where every remainder is zero
    """  #166 (line in Coconut source)


__all__ = [  #169 (line in Coconut source)
    "Euclidean",  #170 (line in Coconut source)
    "Field",  #171 (line in Coconut source)
    "GcdDomain",  #172 (line in Coconut source)
    "divide",  #173 (line in Coconut source)
    "gcd",  #174 (line in Coconut source)
    "lcm",  #175 (line in Coconut source)
    "coprime",  #176 (line in Coconut source)
    "quotRem",  #177 (line in Coconut source)
    "quot",  #178 (line in Coconut source)
    "rem",  #179 (line in Coconut source)
    "degree",  #180 (line in Coconut source)
    "gcdExt"]  #181 (line in Coconut source)

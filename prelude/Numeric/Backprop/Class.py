#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4606399b

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../prelude-source/Numeric/Backprop/Class.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric.Backprop.Class: the types that can have gradients. The gradient by a
value of a type is another value of that type, with what each of its parts
contributes.

Numbers, vectors, lists, mappings, Maybes, and data types whose fields are such
types all have this already. Anything else can define __bpZero__, __bpAdd__,
and __bpOne__, and what doesn't is treated as a number with + and *.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)
from fractions import Fraction  #12 (line in Coconut source)

from prelude.base.classes import _is_data  # NOQA (private)  #14 (line in Coconut source)
from prelude.base.classes import fmap  # NOQA (private)  #14 (line in Coconut source)
from prelude.base.classes import rebuild  # NOQA (private)  #14 (line in Coconut source)
from prelude.base.foldable import toList  #15 (line in Coconut source)
from prelude.base.instances import defines  #16 (line in Coconut source)
from prelude.base.instances import method  #16 (line in Coconut source)
from prelude.base.newtype import Newtype  #17 (line in Coconut source)
from prelude.base.num import ExactNumber  #18 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import Nothing  #19 (line in Coconut source)
from prelude.Numeric.AD.Internal import ADNumber  #20 (line in Coconut source)
from prelude.Numeric.AD.Internal import value  #20 (line in Coconut source)


def elements(xs: T.Any) -> T.List[T.Any]:  #23 (line in Coconut source)
    """toList, as a list."""  #24 (line in Coconut source)
    return list(toList(xs))  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elements)  #23 (line in Coconut source)


def _is_plain(x: T.Any) -> bool:  #28 (line in Coconut source)
    return (isinstance)(x, (int, float, complex, Fraction, ExactNumber))  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_plain)  #28 (line in Coconut source)


if TYPE_CHECKING:  #32 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    def _filled(name: str, n: int, x: T.Any) -> T.Any:  #32 (line in Coconut source)
        """A value with the same number in place of all of its numbers."""  #32 (line in Coconut source)

        _coconut_case_x_0 = x  #35 (line in Coconut source)
        if (defines)(_coconut_case_x_0, name):  #35 (line in Coconut source)
            return method(_coconut_case_x_0, name)()  #35 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(ADNumber, _coconut.typing.cast(ADNumber, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #36 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #36 (line in Coconut source)
            _coconut_case_x_1 = x  #36 (line in Coconut source)
            return _filled(name, n, value(_coconut_case_x_1))  #36 (line in Coconut source)
        if _coconut.isinstance(x, bool):  #37 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #37 (line in Coconut source)
            return n  #37 (line in Coconut source)
        _coconut_case_item_0 = x  #38 (line in Coconut source)
        if _coconut.bool():  #38 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #38 (line in Coconut source)
            return type(_coconut_case_x_3)(n)  #38 (line in Coconut source)
        if x is None:  #39 (line in Coconut source)
            return None  #39 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(T.Mapping, _coconut.typing.cast(T.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #40 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #40 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #40 (line in Coconut source)
            return type(_coconut_case_x_4)({key: _filled(name, n, y) for key, y in _coconut_case_x_4.items()})  # type: ignore  #41 (line in Coconut source)
        _coconut_case_item_1 = x  #42 (line in Coconut source)
        if _coconut.bool():  #42 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #42 (line in Coconut source)
            return makedata(type(_coconut_case_x_5), *(_filled(name, n, y) for y in _coconut_case_x_5))  #42 (line in Coconut source)
        _coconut_case_x_6 = _coconut_sentinel  #43 (line in Coconut source)
        if (hasattr)(_coconut_case_x_6, "__iter__") and not (hasattr)(_coconut_case_x_6, "__mul__"):  #43 (line in Coconut source)
            return (fmap(_coconut_partial(_filled, name, n), _coconut_case_x_6))  #44 (line in Coconut source)
        _coconut_case_item_2 = x  #46 (line in Coconut source)
        if _coconut.bool():  #46 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #46 (line in Coconut source)
            return rebuild(  #46 (line in Coconut source)
                _coconut_case_x_7, [_filled(name, n, y) for y in _coconut_case_x_7])  #47 (line in Coconut source)
        _coconut_case_x_8 = _coconut_sentinel  #49 (line in Coconut source)
        return _coconut_case_x_8 * 0 + n if n else _coconut_case_x_8 * 0  #49 (line in Coconut source)


else:  #32 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    @_coconut_match_params('0 name, n, x', {"name": 'str', "n": 'int', "x": 'T.Any', "return": 'T.Any'})  #32 (line in Coconut source)
    def _filled(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #32 (line in Coconut source)
        """A value with the same number in place of all of its numbers."""  #32 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #32 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #32 (line in Coconut source)
        while True:  #32 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #32 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #32 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #32 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #32 (line in Coconut source)
            if not _coconut_match_check_0:  #35 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #35 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("name" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #35 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[0]  #35 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #35 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #35 (line in Coconut source)
                    if not _coconut_match_kwargs:  #35 (line in Coconut source)
                        _coconut_match_check_0 = True  #35 (line in Coconut source)
                if _coconut_match_check_0:  #35 (line in Coconut source)
                    name = _coconut_match_set_name_name  #35 (line in Coconut source)
                    x = _coconut_match_set_name_x  #35 (line in Coconut source)
                    if (defines)(x, name):  #35 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, name))()  #35 (line in Coconut source)
                    else:  #35 (line in Coconut source)
                        _coconut_match_check_0 = False  #35 (line in Coconut source)

            if not _coconut_match_check_0:  #36 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #36 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #36 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #36 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #36 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #36 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_1  #36 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_2  #36 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_3, ADNumber):  #36 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3  #36 (line in Coconut source)
                        if not _coconut_match_kwargs:  #36 (line in Coconut source)
                            _coconut_match_check_0 = True  #36 (line in Coconut source)
                if _coconut_match_check_0:  #36 (line in Coconut source)
                    name = _coconut_match_set_name_name  #36 (line in Coconut source)
                    n = _coconut_match_set_name_n  #36 (line in Coconut source)
                    x = _coconut_match_set_name_x  #36 (line in Coconut source)

                    try:  #36 (line in Coconut source)
                        _coconut_tre_check_0 = _filled is _coconut_recursive_func_0  #36 (line in Coconut source)
                    except _coconut.NameError:  #36 (line in Coconut source)
                        _coconut_tre_check_0 = False  #36 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #36 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(name, n, value(x))  #36 (line in Coconut source)
                        continue  #36 (line in Coconut source)
                    else:  #36 (line in Coconut source)
                        return _coconut_tail_call_of(_filled)(name, n, value(x))  #36 (line in Coconut source)


            if not _coconut_match_check_0:  #37 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #37 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #37 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #37 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #37 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_4  #37 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_5, bool):  #37 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5  #37 (line in Coconut source)
                        if not _coconut_match_kwargs:  #37 (line in Coconut source)
                            _coconut_match_check_0 = True  #37 (line in Coconut source)
                if _coconut_match_check_0:  #37 (line in Coconut source)
                    n = _coconut_match_set_name_n  #37 (line in Coconut source)
                    x = _coconut_match_set_name_x  #37 (line in Coconut source)

                    return n  #37 (line in Coconut source)

            if not _coconut_match_check_0:  #38 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #38 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #38 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_6  #38 (line in Coconut source)
                    if (_is_plain)(_coconut_match_temp_7):  #38 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7  #38 (line in Coconut source)
                        if not _coconut_match_kwargs:  #38 (line in Coconut source)
                            _coconut_match_check_0 = True  #38 (line in Coconut source)
                if _coconut_match_check_0:  #38 (line in Coconut source)
                    n = _coconut_match_set_name_n  #38 (line in Coconut source)
                    x = _coconut_match_set_name_x  #38 (line in Coconut source)

                    return _coconut_tail_call_of(type(x))(n)  #38 (line in Coconut source)

            if not _coconut_match_check_0:  #39 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #39 (line in Coconut source)
                if _coconut_match_args_len == 3:  #39 (line in Coconut source)
                    if _coconut_match_args[2] is None:  #39 (line in Coconut source)
                        if not _coconut_match_kwargs:  #39 (line in Coconut source)
                            _coconut_match_check_0 = True  #39 (line in Coconut source)
                if _coconut_match_check_0:  #39 (line in Coconut source)

                    return None  #39 (line in Coconut source)

            if not _coconut_match_check_0:  #40 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #40 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #40 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #40 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #40 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_8  #40 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_9  #40 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_10, T.Mapping):  #40 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10  #40 (line in Coconut source)
                        if not _coconut_match_kwargs:  #40 (line in Coconut source)
                            _coconut_match_check_0 = True  #40 (line in Coconut source)
                if _coconut_match_check_0:  #40 (line in Coconut source)
                    name = _coconut_match_set_name_name  #40 (line in Coconut source)
                    n = _coconut_match_set_name_n  #40 (line in Coconut source)
                    x = _coconut_match_set_name_x  #40 (line in Coconut source)

                    return _coconut_tail_call_of(type(x))({key: _filled(name, n, y) for key, y in x.items()})  # type: ignore  #41 (line in Coconut source)

            if not _coconut_match_check_0:  #42 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #42 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #42 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #42 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #42 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_11  #42 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_12  #42 (line in Coconut source)
                    if (_is_data)(_coconut_match_temp_13):  #42 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_13  #42 (line in Coconut source)
                        if not _coconut_match_kwargs:  #42 (line in Coconut source)
                            _coconut_match_check_0 = True  #42 (line in Coconut source)
                if _coconut_match_check_0:  #42 (line in Coconut source)
                    name = _coconut_match_set_name_name  #42 (line in Coconut source)
                    n = _coconut_match_set_name_n  #42 (line in Coconut source)
                    x = _coconut_match_set_name_x  #42 (line in Coconut source)

                    return makedata(type(x), *(_filled(name, n, y) for y in x))  #42 (line in Coconut source)

            if not _coconut_match_check_0:  #43 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #43 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #43 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #43 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #43 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_14  #43 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_15  #43 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_16  #43 (line in Coconut source)
                    if not _coconut_match_kwargs:  #43 (line in Coconut source)
                        _coconut_match_check_0 = True  #43 (line in Coconut source)
                if _coconut_match_check_0:  #43 (line in Coconut source)
                    name = _coconut_match_set_name_name  #43 (line in Coconut source)
                    n = _coconut_match_set_name_n  #43 (line in Coconut source)
                    x = _coconut_match_set_name_x  #43 (line in Coconut source)
                    if (hasattr)(x, "__iter__") and not (hasattr)(x, "__mul__"):  #43 (line in Coconut source)

                        return _coconut_tail_call_of(fmap)(_coconut_partial(_filled, name, n), x)  #44 (line in Coconut source)
                    else:  #43 (line in Coconut source)
                        _coconut_match_check_0 = False  #43 (line in Coconut source)

            if not _coconut_match_check_0:  #46 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #46 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #46 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #46 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #46 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #46 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_17  #46 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_18  #46 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_19, (list, tuple)):  #46 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_19  #46 (line in Coconut source)
                        if not _coconut_match_kwargs:  #46 (line in Coconut source)
                            _coconut_match_check_0 = True  #46 (line in Coconut source)
                if _coconut_match_check_0:  #46 (line in Coconut source)
                    name = _coconut_match_set_name_name  #46 (line in Coconut source)
                    n = _coconut_match_set_name_n  #46 (line in Coconut source)
                    x = _coconut_match_set_name_x  #46 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(  #46 (line in Coconut source)
                        x, [_filled(name, n, y) for y in x])  #47 (line in Coconut source)

            if not _coconut_match_check_0:  #49 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #49 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #49 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #49 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_20  #49 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_21  #49 (line in Coconut source)
                    if not _coconut_match_kwargs:  #49 (line in Coconut source)
                        _coconut_match_check_0 = True  #49 (line in Coconut source)
                if _coconut_match_check_0:  #49 (line in Coconut source)
                    n = _coconut_match_set_name_n  #49 (line in Coconut source)
                    x = _coconut_match_set_name_x  #49 (line in Coconut source)

                    return x * 0 + n if n else x * 0  #49 (line in Coconut source)



            if _coconut_match_check_0 is False:  #32 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _filled', _coconut_match_args, _coconut_match_kwargs)  #32 (line in Coconut source)
            return None  #32 (line in Coconut source)

    _coconut_recursive_func_0 = _filled  #32 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #52 (line in Coconut source)

@_coconut_tco  #57 (line in Coconut source)
def zero(x: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #52 (line in Coconut source)
    """
    class Backprop a where
        zero :: a -> a
    -- a value like this one (as long, for a list) that's all zeros
    """  #57 (line in Coconut source)
    return _coconut_tail_call_of(_filled)("__bpZero__", 0, x)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zero)  #52 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #61 (line in Coconut source)

@_coconut_tco  #66 (line in Coconut source)
def one(x: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #61 (line in Coconut source)
    """
    class Backprop a where
        one :: a -> a
    -- a value like this one that's all ones
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(_filled)("__bpOne__", 1, x)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(one)  #61 (line in Coconut source)


if TYPE_CHECKING:  #70 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    def add(x: _coconut_typevar_A_2, y: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #70 (line in Coconut source)
        """
    class Backprop a where
        add :: a -> a -> a
    -- the sum of two gradients. If one of two lists is shorter, it's zeros after its end
    """  #70 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #82 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #83 (line in Coconut source)
        if (defines)(x, "__bpAdd__"):  #77 (line in Coconut source)
            return method(x, "__bpAdd__")(y)  #77 (line in Coconut source)
        _coconut_case_x_9 = _coconut_sentinel  # type: ignore  #78 (line in Coconut source)
        if (isinstance)(_coconut_case_x_9, ADNumber) or (isinstance)(y, ADNumber):  # type: ignore  #78 (line in Coconut source)
            return _coconut_case_x_9 + y  # type: ignore  #78 (line in Coconut source)
        if x is None:  #79 (line in Coconut source)
            return y  #79 (line in Coconut source)
        if y is None:  #80 (line in Coconut source)
            _coconut_case_x_10 = _coconut_sentinel  #80 (line in Coconut source)
            return _coconut_case_x_10  #80 (line in Coconut source)
        if _coconut.isinstance(x, Just) and _coconut.isinstance(y, Just):  #81 (line in Coconut source)
            _coconut_case_x_11 = _coconut_case_y_0 = _coconut_sentinel  #81 (line in Coconut source)
            return T.cast(T.Any, Just(add(_coconut_case_x_11, _coconut_case_y_0)))  #81 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #82 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #82 (line in Coconut source)
            _coconut_case_y_1 = _coconut_sentinel  #82 (line in Coconut source)
            return _coconut_case_y_1  #82 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #83 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_3):  #83 (line in Coconut source)
            _coconut_case_x_12 = _coconut_sentinel  #83 (line in Coconut source)
            return _coconut_case_x_12  #83 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(T.Mapping, _coconut.typing.cast(T.Mapping, None))  # type: ignore  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #84 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(T.Mapping, _coconut.typing.cast(T.Mapping, None))  # type: ignore  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #84 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_4) and _coconut.is_instance(y, _coconut_case_instance_5):  # type: ignore  #84 (line in Coconut source)
            _coconut_case_x_13 = _coconut_case_y_2 = _coconut_sentinel  # type: ignore  #84 (line in Coconut source)
            return type(_coconut_case_x_13)({**_coconut_case_x_13, **{key: add(_coconut_case_x_13[key], d) if key in _coconut_case_x_13 else d for key, d in _coconut_case_y_2.items()}})  # type: ignore  #84 (line in Coconut source)
        if _coconut.bool():  #87 (line in Coconut source)
            _coconut_case_x_14 = _coconut_case_y_3 = _coconut_sentinel  #87 (line in Coconut source)
            return _fieldwise(_coconut_case_x_14, _coconut_case_y_3)  #87 (line in Coconut source)
        if _coconut.bool():  #88 (line in Coconut source)
            _coconut_case_x_15 = _coconut_case_y_4 = _coconut_sentinel  #88 (line in Coconut source)
            return rebuild(_coconut_case_x_15, _longest(_coconut_case_x_15, _coconut_case_y_4))  #88 (line in Coconut source)
        _coconut_case_x_16 = _coconut_case_y_5 = _coconut_sentinel  #89 (line in Coconut source)
        if (hasattr)(_coconut_case_x_16, "__iter__") and not (hasattr)(_coconut_case_x_16, "__mul__"):  #89 (line in Coconut source)
            return (rebuild(_coconut_case_x_16, _longest(elements(_coconut_case_x_16), elements(_coconut_case_y_5))))  #90 (line in Coconut source)
        _coconut_case_x_17 = _coconut_case_y_6 = _coconut_sentinel  # type: ignore  #92 (line in Coconut source)
        return _coconut_case_x_17 + _coconut_case_y_6  # type: ignore  #92 (line in Coconut source)


else:  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    @_coconut_match_params('0 x, y')  #70 (line in Coconut source)
    def add(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #70 (line in Coconut source)
        """
    class Backprop a where
        add :: a -> a -> a
    -- the sum of two gradients. If one of two lists is shorter, it's zeros after its end
    """  #70 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #70 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #70 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #70 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #70 (line in Coconut source)
        if not _coconut_match_check_1:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #77 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #77 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #77 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_22  #77 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_23  #77 (line in Coconut source)
                if not _coconut_match_kwargs:  #77 (line in Coconut source)
                    _coconut_match_check_1 = True  #77 (line in Coconut source)
            if _coconut_match_check_1:  #77 (line in Coconut source)
                x = _coconut_match_set_name_x  #77 (line in Coconut source)
                y = _coconut_match_set_name_y  #77 (line in Coconut source)
                if (defines)(x, "__bpAdd__"):  #77 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__bpAdd__"))(y)  #77 (line in Coconut source)
                else:  #77 (line in Coconut source)
                    _coconut_match_check_1 = False  #77 (line in Coconut source)

        if not _coconut_match_check_1:  # type: ignore  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #78 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  # type: ignore  #78 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #78 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  # type: ignore  #78 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_24  # type: ignore  #78 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_25  # type: ignore  #78 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #78 (line in Coconut source)
                    _coconut_match_check_1 = True  # type: ignore  #78 (line in Coconut source)
            if _coconut_match_check_1:  # type: ignore  #78 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #78 (line in Coconut source)
                y = _coconut_match_set_name_y  # type: ignore  #78 (line in Coconut source)
                if (isinstance)(x, ADNumber) or (isinstance)(y, ADNumber):  # type: ignore  #78 (line in Coconut source)

                    return x + y  # type: ignore  #78 (line in Coconut source)
                else:  # type: ignore  #78 (line in Coconut source)
                    _coconut_match_check_1 = False  # type: ignore  #78 (line in Coconut source)

        if not _coconut_match_check_1:  #79 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #79 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                if _coconut_match_args[0] is None:  #79 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #79 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_26  #79 (line in Coconut source)
                    if not _coconut_match_kwargs:  #79 (line in Coconut source)
                        _coconut_match_check_1 = True  #79 (line in Coconut source)
            if _coconut_match_check_1:  #79 (line in Coconut source)
                y = _coconut_match_set_name_y  #79 (line in Coconut source)

                return y  #79 (line in Coconut source)

        if not _coconut_match_check_1:  #80 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #80 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #80 (line in Coconut source)
                if _coconut_match_args[1] is None:  #80 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #80 (line in Coconut source)
                    if not _coconut_match_kwargs:  #80 (line in Coconut source)
                        _coconut_match_check_1 = True  #80 (line in Coconut source)
            if _coconut_match_check_1:  #80 (line in Coconut source)
                x = _coconut_match_set_name_x  #80 (line in Coconut source)

                return x  #80 (line in Coconut source)

        if not _coconut_match_check_1:  #81 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #81 (line in Coconut source)
            if _coconut_match_args_len == 2:  #81 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #81 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #81 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_27, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_28, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #81 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_27, Just, 'Just', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_28, Just, 'Just', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                    if (_coconut_match_temp_29 is not None) and (_coconut_match_temp_30 is not None):  #81 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_29[0]  #81 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_30[0]  #81 (line in Coconut source)
                        if not _coconut_match_kwargs:  #81 (line in Coconut source)
                            _coconut_match_check_1 = True  #81 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #81 (line in Coconut source)
                        _coconut_match_check_1 = None  #81 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_27, Just, 'Just', 1, ())  #81 (line in Coconut source)
            if _coconut_match_check_1:  #81 (line in Coconut source)
                x = _coconut_match_set_name_x  #81 (line in Coconut source)
                y = _coconut_match_set_name_y  #81 (line in Coconut source)

                return T.cast(T.Any, Just(add(x, y)))  #81 (line in Coconut source)

        if not _coconut_match_check_1:  #82 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #82 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #82 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #82 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #82 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #82 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_31, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_32  #82 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #82 (line in Coconut source)
                        if not _coconut_match_kwargs:  #82 (line in Coconut source)
                            _coconut_match_check_1 = True  #82 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #82 (line in Coconut source)
                        _coconut_match_check_1 = None  #82 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_31, Nothing, 'Nothing', 0, ())  #82 (line in Coconut source)
            if _coconut_match_check_1:  #82 (line in Coconut source)
                y = _coconut_match_set_name_y  #82 (line in Coconut source)

                return y  #82 (line in Coconut source)

        if not _coconut_match_check_1:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #83 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #83 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #83 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1]  #83 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #83 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #83 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_1 = True  #83 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #83 (line in Coconut source)
                        _coconut_match_check_1 = None  #83 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_34, Nothing, 'Nothing', 0, ())  #83 (line in Coconut source)
            if _coconut_match_check_1:  #83 (line in Coconut source)
                x = _coconut_match_set_name_x  #83 (line in Coconut source)

                return x  #83 (line in Coconut source)

        if not _coconut_match_check_1:  # type: ignore  #84 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #84 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  # type: ignore  #84 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #84 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  # type: ignore  #84 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_36, T.Mapping):  # type: ignore  #84 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_36  # type: ignore  #84 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_37, T.Mapping):  # type: ignore  #84 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_37  # type: ignore  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  # type: ignore  #84 (line in Coconut source)
                            _coconut_match_check_1 = True  # type: ignore  #84 (line in Coconut source)
            if _coconut_match_check_1:  # type: ignore  #84 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #84 (line in Coconut source)
                y = _coconut_match_set_name_y  # type: ignore  #84 (line in Coconut source)

                return _coconut_tail_call_of(type(x))({**x, **{key: add(x[key], d) if key in x else d for key, d in y.items()}})  # type: ignore  #84 (line in Coconut source)

        if not _coconut_match_check_1:  #87 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #87 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #87 (line in Coconut source)
                if (_is_data)(_coconut_match_temp_38):  #87 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_38  #87 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_39  #87 (line in Coconut source)
                    if not _coconut_match_kwargs:  #87 (line in Coconut source)
                        _coconut_match_check_1 = True  #87 (line in Coconut source)
            if _coconut_match_check_1:  #87 (line in Coconut source)
                x = _coconut_match_set_name_x  #87 (line in Coconut source)
                y = _coconut_match_set_name_y  #87 (line in Coconut source)

                return _coconut_tail_call_of(_fieldwise)(x, y)  #87 (line in Coconut source)

        if not _coconut_match_check_1:  #88 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #88 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #88 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #88 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_40, (list, tuple)):  #88 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_40  #88 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_41  #88 (line in Coconut source)
                    if not _coconut_match_kwargs:  #88 (line in Coconut source)
                        _coconut_match_check_1 = True  #88 (line in Coconut source)
            if _coconut_match_check_1:  #88 (line in Coconut source)
                x = _coconut_match_set_name_x  #88 (line in Coconut source)
                y = _coconut_match_set_name_y  #88 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(x, _longest(x, y))  #88 (line in Coconut source)

        if not _coconut_match_check_1:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #89 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #89 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #89 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_42  #89 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_43  #89 (line in Coconut source)
                if not _coconut_match_kwargs:  #89 (line in Coconut source)
                    _coconut_match_check_1 = True  #89 (line in Coconut source)
            if _coconut_match_check_1:  #89 (line in Coconut source)
                x = _coconut_match_set_name_x  #89 (line in Coconut source)
                y = _coconut_match_set_name_y  #89 (line in Coconut source)
                if (hasattr)(x, "__iter__") and not (hasattr)(x, "__mul__"):  #89 (line in Coconut source)

                    return _coconut_tail_call_of(rebuild)(x, _longest(elements(x), elements(y)))  #90 (line in Coconut source)
                else:  #89 (line in Coconut source)
                    _coconut_match_check_1 = False  #89 (line in Coconut source)

        if not _coconut_match_check_1:  # type: ignore  #92 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #92 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  # type: ignore  #92 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #92 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  # type: ignore  #92 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_44  # type: ignore  #92 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_45  # type: ignore  #92 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #92 (line in Coconut source)
                    _coconut_match_check_1 = True  # type: ignore  #92 (line in Coconut source)
            if _coconut_match_check_1:  # type: ignore  #92 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #92 (line in Coconut source)
                y = _coconut_match_set_name_y  # type: ignore  #92 (line in Coconut source)

                return x + y  # type: ignore  #92 (line in Coconut source)



        if not _coconut_match_check_1:  #70 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def add[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #70 (line in Coconut source)




def _fieldwise(x: T.Any, y: T.Any) -> T.Any:  #95 (line in Coconut source)
    if type(x) is not type(y):  #96 (line in Coconut source)
        raise TypeError(f"there's no sum of the gradients {x!r} and {y!r}")  #97 (line in Coconut source)
    return makedata(type(x), *map(add, x, y))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fieldwise)  #95 (line in Coconut source)


def _longest(xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #101 (line in Coconut source)
    return [  #102 (line in Coconut source)
        x if y is _END else y if x is _END else add(x, y)  #103 (line in Coconut source)
        for x, y in zip_longest(xs, ys, fillvalue=_END)]  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_longest)  #101 (line in Coconut source)


_END: T.Any = object()  #108 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #108 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #111 (line in Coconut source)
if TYPE_CHECKING:  #111 (line in Coconut source)
    class _coconut_data_fields_NumBP(_coconut.typing.Tuple['_coconut_typevar_A_3'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #111 (line in Coconut source)
        __match_args__ = ('runNumBP',)  #111 (line in Coconut source)
        def __new__(cls, runNumBP: '_coconut_typevar_A_3'):  #111 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #111 (line in Coconut source)
        @_coconut.property  #111 (line in Coconut source)
        def runNumBP(self) -> '_coconut_typevar_A_3':  #111 (line in Coconut source)
            raise _coconut.NotImplementedError()  #111 (line in Coconut source)
else:  #111 (line in Coconut source)
    class _coconut_data_fields_NumBP(_coconut.NamedTuple("NumBP", [("runNumBP", '_coconut_typevar_A_3')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #111 (line in Coconut source)
        __slots__ = ()  #111 (line in Coconut source)
class NumBP(_coconut_data_fields_NumBP[_coconut_typevar_A_3], Newtype, _coconut.typing.Generic[_coconut_typevar_A_3]):  #111 (line in Coconut source)
    """
    newtype NumBP a = NumBP {runNumBP :: a}
    -- whatever is in it, its gradients are made with + and *, not part by part
    """  #115 (line in Coconut source)
    __slots__ = ()  #111 (line in Coconut source)
    _coconut_is_data = True  #111 (line in Coconut source)
    __match_args__ = ('runNumBP',)  #111 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #111 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #111 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #111 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #111 (line in Coconut source)
    def __eq__(self, other):  #111 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #111 (line in Coconut source)
    def __hash__(self):  #111 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        runNumBP: _coconut_typevar_A_3  #111 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #111 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #111 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #111 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #111 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #111 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runNumBP,) = _coconut.data_field_getters(1)  #111 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #111 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #111 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #111 (line in Coconut source)
        __iter_getitem__ = None  #111 (line in Coconut source)

    def __bpZero__(self) -> NumBP[T.Any]:  # type: ignore  #116 (line in Coconut source)
        return NumBP(self.runNumBP * 0)  # type: ignore  #116 (line in Coconut source)


    def __bpOne__(self) -> NumBP[T.Any]:  # type: ignore  #118 (line in Coconut source)
        return NumBP(self.runNumBP * 0 + 1)  # type: ignore  #118 (line in Coconut source)


    def __bpAdd__(self, other: NumBP[T.Any]) -> NumBP[T.Any]:  #120 (line in Coconut source)
        return NumBP(self.runNumBP + other.runNumBP)  #121 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runNumBP',))  #121 (line in Coconut source)

__all__ = ["zero", "add", "one", "NumBP", "elements"]  #124 (line in Coconut source)

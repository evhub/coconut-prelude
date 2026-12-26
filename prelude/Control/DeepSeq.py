#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x41b28e63

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Control/DeepSeq.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.DeepSeq (the deepseq package): full evaluation.

Python is strict, so values are already in normal form, except for lazy
iterators: Coconut's map, filter, and zip, generators, and so on. force
evaluates those, into lists, everywhere inside a value (in containers,
data types' fields, Maybe and Either, ...) and returns the evaluated
value; deepseq and ($!!) evaluate their first argument that way and pass
on the second. A type can define __rnf__(self) to evaluate itself (any
result is ignored) and __force__(self) to return its evaluated form.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)
import collections.abc as _abc  #14 (line in Coconut source)

from prelude.base.instances import defines  #16 (line in Coconut source)
from prelude.base.instances import method  #16 (line in Coconut source)
from prelude.base.classes import fmap  #17 (line in Coconut source)
from prelude.base.foldable import toList  #18 (line in Coconut source)
from prelude.Data.Bifoldable import bifoldMap  #19 (line in Coconut source)


def _is_lazy(x: T.Any) -> bool:  #22 (line in Coconut source)
    # an iterator, or a lazy Coconut built-in like map or reiterable, rather than a container
    return (isinstance)(x, _abc.Iterator) or (  #24 (line in Coconut source)
        (isinstance)(x, _abc.Iterable) and  #25 (line in Coconut source)
        not (isinstance)(x, (_abc.Sequence, _abc.Set, _abc.Mapping, bytes, bytearray))  #26 (line in Coconut source)
        and type(x).__module__ != "builtins")  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_lazy)  #22 (line in Coconut source)


_atoms = frozenset((str, bytes, int, float, complex, bool, type(None)))  #31 (line in Coconut source)
_containers = frozenset((list, tuple, set, frozenset))  #32 (line in Coconut source)


if TYPE_CHECKING:  #35 (line in Coconut source)
    @_coconut_tco  #35 (line in Coconut source)
    def force(x: T.Any) -> T.Any:  #35 (line in Coconut source)
        """
    force :: NFData a => a -> a
    -- x with every lazy iterator inside it evaluated into a list
    """  #35 (line in Coconut source)

        _coconut_case_x_0 = x  #41 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__force__"):  #41 (line in Coconut source)
            return method(_coconut_case_x_0, "__force__")()  #41 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #42 (line in Coconut source)
        if (defines)(_coconut_case_x_1, "__rnf__"):  #42 (line in Coconut source)
            return ident(_coconut_case_x_1, side_effect=lambda _: method(_coconut_case_x_1, "__rnf__")())  #42 (line in Coconut source)
        _coconut_case_item_0 = x  #43 (line in Coconut source)
        if _coconut.bool():  #43 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #43 (line in Coconut source)
            return _coconut_case_x_2  #43 (line in Coconut source)
        # (a container of nothing else, which is common and can be large, is done already)
        _coconut_case_x_3 = _coconut_sentinel  #45 (line in Coconut source)
        if type(_coconut_case_x_3) in _containers and {*map(type, _coconut_case_x_3)} <= _atoms:  #45 (line in Coconut source)
            return _coconut_case_x_3  #45 (line in Coconut source)
        _coconut_case_x_4 = _coconut_sentinel  #46 (line in Coconut source)
        if (hasattr)(_coconut_case_x_4, "_fields"):  #46 (line in Coconut source)
            return type(_coconut_case_x_4)._make(map(force, _coconut_case_x_4))  #46 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #47 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #47 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #47 (line in Coconut source)
            return T.cast(T.Any, type(_coconut_case_x_5))(  #47 (line in Coconut source)
                {k: force(v) for k, v in _coconut_case_x_5.items()})  #48 (line in Coconut source)
        _coconut_case_item_1 = x  #50 (line in Coconut source)
        if _coconut.bool():  #52 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #50 (line in Coconut source)
            return T.cast(T.Any, type(_coconut_case_x_6))(map(force, _coconut_case_x_6))  #52 (line in Coconut source)
        _coconut_case_item_2 = x  #53 (line in Coconut source)
        if _coconut.bool():  #53 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #53 (line in Coconut source)
            return [force(y) for y in _coconut_case_x_7]  #53 (line in Coconut source)
        _coconut_case_x_8 = _coconut_sentinel  #54 (line in Coconut source)
        return _coconut_case_x_8  #54 (line in Coconut source)


else:  #35 (line in Coconut source)
    @_coconut_tco  #35 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'})  #35 (line in Coconut source)
    def force(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #35 (line in Coconut source)
        """
    force :: NFData a => a -> a
    -- x with every lazy iterator inside it evaluated into a list
    """  #35 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #35 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #35 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #35 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #35 (line in Coconut source)
        if not _coconut_match_check_0:  #41 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #41 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #41 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #41 (line in Coconut source)
                if not _coconut_match_kwargs:  #41 (line in Coconut source)
                    _coconut_match_check_0 = True  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                x = _coconut_match_set_name_x  #41 (line in Coconut source)
                if (defines)(x, "__force__"):  #41 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__force__"))()  #41 (line in Coconut source)
                else:  #41 (line in Coconut source)
                    _coconut_match_check_0 = False  #41 (line in Coconut source)

        if not _coconut_match_check_0:  #42 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #42 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #42 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #42 (line in Coconut source)
                if not _coconut_match_kwargs:  #42 (line in Coconut source)
                    _coconut_match_check_0 = True  #42 (line in Coconut source)
            if _coconut_match_check_0:  #42 (line in Coconut source)
                x = _coconut_match_set_name_x  #42 (line in Coconut source)
                if (defines)(x, "__rnf__"):  #42 (line in Coconut source)

                    return ident(x, side_effect=lambda _: method(x, "__rnf__")())  #42 (line in Coconut source)
                else:  #42 (line in Coconut source)
                    _coconut_match_check_0 = False  #42 (line in Coconut source)

        if not _coconut_match_check_0:  #43 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #43 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #43 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, (str, bytes, int, float, complex)):  #43 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #43 (line in Coconut source)
                    if not _coconut_match_kwargs:  #43 (line in Coconut source)
                        _coconut_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)
                x = _coconut_match_set_name_x  #43 (line in Coconut source)

                return x  #43 (line in Coconut source)


        if not _coconut_match_check_0:  #45 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #45 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #45 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #45 (line in Coconut source)
                if not _coconut_match_kwargs:  #45 (line in Coconut source)
                    _coconut_match_check_0 = True  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)
                x = _coconut_match_set_name_x  #45 (line in Coconut source)
                if type(x) in _containers and {*map(type, x)} <= _atoms:  #45 (line in Coconut source)

                    return x  #45 (line in Coconut source)
                else:  #45 (line in Coconut source)
                    _coconut_match_check_0 = False  #45 (line in Coconut source)

        if not _coconut_match_check_0:  #46 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #46 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #46 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #46 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #46 (line in Coconut source)
                if not _coconut_match_kwargs:  #46 (line in Coconut source)
                    _coconut_match_check_0 = True  #46 (line in Coconut source)
            if _coconut_match_check_0:  #46 (line in Coconut source)
                x = _coconut_match_set_name_x  #46 (line in Coconut source)
                if (hasattr)(x, "_fields"):  #46 (line in Coconut source)

                    return _coconut_tail_call_of(type(x)._make)(map(force, x))  #46 (line in Coconut source)
                else:  #46 (line in Coconut source)
                    _coconut_match_check_0 = False  #46 (line in Coconut source)

        if not _coconut_match_check_0:  #47 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #47 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #47 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_5, _abc.Mapping):  #47 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #47 (line in Coconut source)
                    if not _coconut_match_kwargs:  #47 (line in Coconut source)
                        _coconut_match_check_0 = True  #47 (line in Coconut source)
            if _coconut_match_check_0:  #47 (line in Coconut source)
                x = _coconut_match_set_name_x  #47 (line in Coconut source)

                return T.cast(T.Any, type(x))(  #47 (line in Coconut source)
                    {k: force(v) for k, v in x.items()})  #48 (line in Coconut source)

        if not _coconut_match_check_0:  #50 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #50 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #50 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_6, (tuple, list, frozenset, set)):  #50 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #50 (line in Coconut source)
                    if not _coconut_match_kwargs:  #50 (line in Coconut source)
                        _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)
                x = _coconut_match_set_name_x  #50 (line in Coconut source)

                return T.cast(T.Any, type(x))(map(force, x))  #52 (line in Coconut source)

        if not _coconut_match_check_0:  #53 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #53 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #53 (line in Coconut source)
                if (_is_lazy)(_coconut_match_temp_7):  #53 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #53 (line in Coconut source)
                    if not _coconut_match_kwargs:  #53 (line in Coconut source)
                        _coconut_match_check_0 = True  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)
                x = _coconut_match_set_name_x  #53 (line in Coconut source)

                return [force(y) for y in x]  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #54 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #54 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #54 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_8  #54 (line in Coconut source)
                if not _coconut_match_kwargs:  #54 (line in Coconut source)
                    _coconut_match_check_0 = True  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)
                x = _coconut_match_set_name_x  #54 (line in Coconut source)

                return x  #54 (line in Coconut source)



        if _coconut_match_check_0 is False:  #35 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def force', _coconut_match_args, _coconut_match_kwargs)  #35 (line in Coconut source)




@_coconut_tco  #57 (line in Coconut source)
def rnf(x: T.Any) -> None:  #57 (line in Coconut source)
    """
    rnf :: NFData a => a -> ()
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of((const(None)))(force(x))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rnf)  #57 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def deepseq(x: T.Any, y: T.Any) -> T.Any:  #64 (line in Coconut source)
    """
    deepseq :: NFData a => a -> b -> b
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of((const(y)))(force(x))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deepseq)  #64 (line in Coconut source)


def rwhnf(x: T.Any) -> None:  #71 (line in Coconut source)
    """
    rwhnf :: a -> ()
    -- (Python values are always in weak head normal form)
    """  #75 (line in Coconut source)
    return None  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rwhnf)  #71 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def rnf1(x: T.Any) -> None:  #79 (line in Coconut source)
    """
    rnf1 :: (NFData1 f, NFData a) => f a -> ()
    -- rnf, since rnf already works on every type constructor
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(rnf)(x)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rnf1)  #79 (line in Coconut source)


rnf2 = rnf1  #87 (line in Coconut source)


def liftRnf(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> None:  #90 (line in Coconut source)
    """
    liftRnf :: NFData1 f => (a -> ()) -> f a -> ()
    -- evaluates x's elements with func
    """  #94 (line in Coconut source)
    return ident(None, side_effect=lambda _: consume(map(func, toList(x))))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftRnf)  #90 (line in Coconut source)


def liftRnf2(func1: _coconut.typing.Callable[[T.Any], T.Any], func2: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> None:  #98 (line in Coconut source)
    """
    liftRnf2 :: NFData2 p => (a -> ()) -> (b -> ()) -> p a b -> ()
    """  #101 (line in Coconut source)
    return ident(None, side_effect=lambda _: bifoldMap((lambda y: [func1(y),]), (lambda y: [func2(y),]), x))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftRnf2)  #98 (line in Coconut source)


class Unit(_coconut.collections.namedtuple("Unit", ())):  #105 (line in Coconut source)
    """
    newtype Unit = Unit {runUnit :: ()}
    -- a Monoid whose (<>) is seq, for evaluating things with foldMap
    """  #109 (line in Coconut source)
    __slots__ = ()  #105 (line in Coconut source)
    _coconut_is_data = True  #105 (line in Coconut source)
    __match_args__ = ()  #105 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #105 (line in Coconut source)
    def __eq__(self, other):  #105 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #105 (line in Coconut source)
    def __hash__(self):  #105 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #105 (line in Coconut source)
    if not TYPE_CHECKING:  #105 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #105 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #105 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #105 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #105 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #105 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #105 (line in Coconut source)

    def __mappend__(self, other: Unit) -> Unit:  #110 (line in Coconut source)
        return other  #110 (line in Coconut source)


    @staticmethod  #112 (line in Coconut source)
    def __mempty__() -> Unit:  #113 (line in Coconut source)
        return Unit()  #113 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #113 (line in Coconut source)

def runUnit(unit: Unit) -> (_coconut.typing.Tuple[()]):  #116 (line in Coconut source)
    """
    runUnit :: Unit -> ()
    """  #119 (line in Coconut source)
    return ()  #120 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(runUnit)  #116 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def _coconut_op_U24_U21_U21(func, x):  #126 (line in Coconut source)
    """
    ($!!) :: NFData a => (a -> b) -> a -> b
    -- func applied to force(x)
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(func)(force(x))  #131 (line in Coconut source)





@_coconut_tco  #137 (line in Coconut source)
def _coconut_op_U3c_U24_U21_U21_U3e(func, m):  #137 (line in Coconut source)
    """
    (<$!!>) :: (Monad m, NFData b) => (a -> b) -> m a -> m b
    -- fmap, forcing the result
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_base_compose(func, (force, 0, False)), m)  #142 (line in Coconut source)



__all__ = [  #145 (line in Coconut source)
    "force",  #146 (line in Coconut source)
    "rnf",  #147 (line in Coconut source)
    "deepseq",  #148 (line in Coconut source)
    "rwhnf", "_coconut_op_U24_U21_U21", "_coconut_op_U3c_U24_U21_U21_U3e",  #149 (line in Coconut source)
    "rnf1",  #152 (line in Coconut source)
    "rnf2",  #153 (line in Coconut source)
    "liftRnf",  #154 (line in Coconut source)
    "liftRnf2",  #155 (line in Coconut source)
    "Unit",  #156 (line in Coconut source)
    "runUnit"]  #157 (line in Coconut source)

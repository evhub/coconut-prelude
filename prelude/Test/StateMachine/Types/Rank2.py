#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe0ebed18

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../../prelude-source/Test/StateMachine/Types/Rank2.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.StateMachine.Types.Rank2: the references in commands and responses.

Haskell's classes here are of types that are parameterized by what kind of references they have
(Symbolic, while commands are being made, or Concrete, while they run). Any data
type works here, without declaring anything: its References are found in its
fields, and in the lists, tuples, sets, and mappings in those.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

import prelude.base.classes as _C  #12 (line in Coconut source)
import prelude.base.foldable as _F  #13 (line in Coconut source)
from prelude.base.classes import _is_data  #14 (line in Coconut source)
from prelude.Test.StateMachine.Types.References import Reference  #15 (line in Coconut source)


if TYPE_CHECKING:  #18 (line in Coconut source)
    def references(x: T.Any) -> T.List[Reference[T.Any]]:  #18 (line in Coconut source)
        """The references in a value, in order."""  #18 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(Reference, _coconut.typing.cast(Reference, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #21 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #21 (line in Coconut source)
            _coconut_case_x_0 = x  #21 (line in Coconut source)
            return [_coconut_case_x_0,]  #21 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(T.Mapping, _coconut.typing.cast(T.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #22 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #22 (line in Coconut source)
            _coconut_case_x_1 = x  #22 (line in Coconut source)
            return [ref for y in _coconut_case_x_1.values() for ref in references(y)]  #22 (line in Coconut source)
        _coconut_case_item_0 = x  #23 (line in Coconut source)
        if _coconut.bool():  #24 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #23 (line in Coconut source)
            return [ref for y in _coconut_case_x_2 for ref in references(y)]  #24 (line in Coconut source)
        return []  #26 (line in Coconut source)


else:  #18 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.List[Reference[T.Any]]'})  #18 (line in Coconut source)
    def references(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #18 (line in Coconut source)
        """The references in a value, in order."""  #18 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #18 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #18 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #18 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #18 (line in Coconut source)
        if not _coconut_match_check_0:  #21 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #21 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #21 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #21 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, Reference):  #21 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #21 (line in Coconut source)
                    if not _coconut_match_kwargs:  #21 (line in Coconut source)
                        _coconut_match_check_0 = True  #21 (line in Coconut source)
            if _coconut_match_check_0:  #21 (line in Coconut source)
                x = _coconut_match_set_name_x  #21 (line in Coconut source)

                return [x,]  #21 (line in Coconut source)

        if not _coconut_match_check_0:  #22 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #22 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #22 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #22 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, T.Mapping):  #22 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #22 (line in Coconut source)
                    if not _coconut_match_kwargs:  #22 (line in Coconut source)
                        _coconut_match_check_0 = True  #22 (line in Coconut source)
            if _coconut_match_check_0:  #22 (line in Coconut source)
                x = _coconut_match_set_name_x  #22 (line in Coconut source)

                return [ref for y in x.values() for ref in references(y)]  #22 (line in Coconut source)

        if not _coconut_match_check_0:  #23 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #23 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #23 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #23 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_2, (tuple, list, set, frozenset)):  #23 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #23 (line in Coconut source)
                    if not _coconut_match_kwargs:  #23 (line in Coconut source)
                        _coconut_match_check_0 = True  #23 (line in Coconut source)
            if _coconut_match_check_0:  #23 (line in Coconut source)
                x = _coconut_match_set_name_x  #23 (line in Coconut source)

                return [ref for y in x for ref in references(y)]  #24 (line in Coconut source)

        if not _coconut_match_check_0:  #26 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #26 (line in Coconut source)
            if _coconut_match_args_len == 1:  #26 (line in Coconut source)
                if not _coconut_match_kwargs:  #26 (line in Coconut source)
                    _coconut_match_check_0 = True  #26 (line in Coconut source)
            if _coconut_match_check_0:  #26 (line in Coconut source)

                return []  #26 (line in Coconut source)



        if _coconut_match_check_0 is False:  #18 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def references', _coconut_match_args, _coconut_match_kwargs)  #18 (line in Coconut source)




if TYPE_CHECKING:  #29 (line in Coconut source)
    @_coconut_tco  #29 (line in Coconut source)
    def _refilled(refs: T.Any, x: T.Any) -> T.Any:  #29 (line in Coconut source)
        """The same value with other references, which are taken from an iterator."""  #29 (line in Coconut source)

        _coconut_case_instance_2 = _coconut.instance_of(Reference, _coconut.typing.cast(Reference, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #32 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #32 (line in Coconut source)
            _coconut_case_x_3 = x  #32 (line in Coconut source)
            return next(refs)  #32 (line in Coconut source)
        _coconut_case_x_4 = x  #33 (line in Coconut source)
        if not references(_coconut_case_x_4):  #33 (line in Coconut source)
            return _coconut_case_x_4  #33 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(T.Mapping, _coconut.typing.cast(T.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #34 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_3):  #34 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #34 (line in Coconut source)
            return type(_coconut_case_x_5)({key: _refilled(refs, y) for key, y in _coconut_case_x_5.items()})  # type: ignore  #35 (line in Coconut source)
        _coconut_case_item_1 = x  #36 (line in Coconut source)
        if _coconut.bool():  #36 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #36 (line in Coconut source)
            return makedata(type(_coconut_case_x_6), *(_refilled(refs, y) for y in _coconut_case_x_6))  #36 (line in Coconut source)
        _coconut_case_x_7 = _coconut_sentinel  #37 (line in Coconut source)
        return type(_coconut_case_x_7)([_refilled(refs, y) for y in _coconut_case_x_7])  #37 (line in Coconut source)


else:  #29 (line in Coconut source)
    @_coconut_tco  #29 (line in Coconut source)
    @_coconut_match_params('0 refs, x', {"refs": 'T.Any', "x": 'T.Any', "return": 'T.Any'})  #29 (line in Coconut source)
    def _refilled(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #29 (line in Coconut source)
        """The same value with other references, which are taken from an iterator."""  #29 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #29 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #29 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #29 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #29 (line in Coconut source)
        if not _coconut_match_check_1:  #32 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #32 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("refs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #32 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("refs")  #32 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #32 (line in Coconut source)
                _coconut_match_set_name_refs = _coconut_match_temp_3  #32 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, Reference):  #32 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #32 (line in Coconut source)
                    if not _coconut_match_kwargs:  #32 (line in Coconut source)
                        _coconut_match_check_1 = True  #32 (line in Coconut source)
            if _coconut_match_check_1:  #32 (line in Coconut source)
                refs = _coconut_match_set_name_refs  #32 (line in Coconut source)
                x = _coconut_match_set_name_x  #32 (line in Coconut source)

                return next(refs)  #32 (line in Coconut source)

        if not _coconut_match_check_1:  #33 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #33 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #33 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #33 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #33 (line in Coconut source)
                if not _coconut_match_kwargs:  #33 (line in Coconut source)
                    _coconut_match_check_1 = True  #33 (line in Coconut source)
            if _coconut_match_check_1:  #33 (line in Coconut source)
                x = _coconut_match_set_name_x  #33 (line in Coconut source)
                if not references(x):  #33 (line in Coconut source)

                    return x  #33 (line in Coconut source)
                else:  #33 (line in Coconut source)
                    _coconut_match_check_1 = False  #33 (line in Coconut source)

        if not _coconut_match_check_1:  #34 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #34 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("refs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("refs")  #34 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #34 (line in Coconut source)
                _coconut_match_set_name_refs = _coconut_match_temp_6  #34 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_7, T.Mapping):  #34 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #34 (line in Coconut source)
                    if not _coconut_match_kwargs:  #34 (line in Coconut source)
                        _coconut_match_check_1 = True  #34 (line in Coconut source)
            if _coconut_match_check_1:  #34 (line in Coconut source)
                refs = _coconut_match_set_name_refs  #34 (line in Coconut source)
                x = _coconut_match_set_name_x  #34 (line in Coconut source)

                return _coconut_tail_call_of(type(x))({key: _refilled(refs, y) for key, y in x.items()})  # type: ignore  #35 (line in Coconut source)

        if not _coconut_match_check_1:  #36 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #36 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("refs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #36 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("refs")  #36 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #36 (line in Coconut source)
                _coconut_match_set_name_refs = _coconut_match_temp_8  #36 (line in Coconut source)
                if (_is_data)(_coconut_match_temp_9):  #36 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #36 (line in Coconut source)
                    if not _coconut_match_kwargs:  #36 (line in Coconut source)
                        _coconut_match_check_1 = True  #36 (line in Coconut source)
            if _coconut_match_check_1:  #36 (line in Coconut source)
                refs = _coconut_match_set_name_refs  #36 (line in Coconut source)
                x = _coconut_match_set_name_x  #36 (line in Coconut source)

                return makedata(type(x), *(_refilled(refs, y) for y in x))  #36 (line in Coconut source)

        if not _coconut_match_check_1:  #37 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #37 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("refs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #37 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("refs")  #37 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #37 (line in Coconut source)
                _coconut_match_set_name_refs = _coconut_match_temp_10  #37 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11  #37 (line in Coconut source)
                if not _coconut_match_kwargs:  #37 (line in Coconut source)
                    _coconut_match_check_1 = True  #37 (line in Coconut source)
            if _coconut_match_check_1:  #37 (line in Coconut source)
                refs = _coconut_match_set_name_refs  #37 (line in Coconut source)
                x = _coconut_match_set_name_x  #37 (line in Coconut source)

                return _coconut_tail_call_of(type(x))([_refilled(refs, y) for y in x])  #37 (line in Coconut source)



        if _coconut_match_check_1 is False:  #29 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _refilled', _coconut_match_args, _coconut_match_kwargs)  #29 (line in Coconut source)




@_coconut_tco  #40 (line in Coconut source)
def fmap(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #40 (line in Coconut source)
    """
    fmap :: Rank2.Functor f => (forall x. p x -> q x) -> f p -> f q
    -- func gets what's in each Reference: a Symbolic or a Concrete
    """  #44 (line in Coconut source)
    return _coconut_tail_call_of(_refilled)(map(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.ref) if TYPE_CHECKING else _coconut.operator.attrgetter("ref")), (func, 0, False), (Reference, 0, False)), references(x)), x)  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmap)  #40 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def foldMap(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #48 (line in Coconut source)
    """
    foldMap :: (Rank2.Foldable f, Monoid m) => (forall x. p x -> m) -> f p -> m
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of(_F.foldMap)(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.ref) if TYPE_CHECKING else _coconut.operator.attrgetter("ref")), (func, 0, False)), references(x))  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMap)  #48 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def traverse(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #55 (line in Coconut source)
    """
    traverse ::
        (Rank2.Traversable t, Applicative f) => (forall a. p a -> f (q a)) -> t p -> f (t q)
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of((_C.fmap))(  #60 (line in Coconut source)
        lambda found: _refilled(map(Reference, found), x),  #61 (line in Coconut source)
        _F.traverse(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.ref) if TYPE_CHECKING else _coconut.operator.attrgetter("ref")), (func, 0, False)), references(  #60 (line in Coconut source)
        x)))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverse)  #55 (line in Coconut source)


__all__ = ["references", "fmap", "foldMap", "traverse"]  #65 (line in Coconut source)

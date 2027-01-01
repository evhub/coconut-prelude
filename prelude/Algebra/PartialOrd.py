#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbafc3333

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../prelude-source/Algebra/PartialOrd.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algebra.PartialOrd (from the lattices package): orders in which two values
might not be comparable, and the fixed points of functions that go one way.

    leq({1}, {1, 2}) and not comparable({1}, {2})

    # everywhere that can be reached from 1
    lfpFrom(frozenset({1}), seen => seen | frozenset(y for x in seen for y in edges[x]))

A set is less than those that contain it; a list (or a str), than those it's
a subsequence of; a tuple or a mapping, than those whose values are all
greater. A type of your own has a partial order if it has a __leq__ method,
or if it's a lattice (see Algebra.Lattice), in which x is less than y if
x | y is y.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #18 (line in Coconut source)
from collections.abc import Set as _Set  #18 (line in Coconut source)
from numbers import Number as _Number  #19 (line in Coconut source)

from prelude.base.instances import defines  #21 (line in Coconut source)
from prelude.base.instances import method  #21 (line in Coconut source)
from prelude.base.instances import noInstance  #21 (line in Coconut source)
from prelude.base.types import Either  #22 (line in Coconut source)
from prelude.base.types import Left  #22 (line in Coconut source)
from prelude.base.types import Right  #22 (line in Coconut source)
from prelude.base.types import error  #22 (line in Coconut source)
from prelude.Data.List import isSubsequenceOf  #23 (line in Coconut source)
from prelude.Data.Map import isSubmapOfBy  #24 (line in Coconut source)
from prelude.Data.Monoid import All  #25 (line in Coconut source)
from prelude.Data.Monoid import Any  #25 (line in Coconut source)


if TYPE_CHECKING:  #28 (line in Coconut source)
    @_coconut_tco  #28 (line in Coconut source)
    def leq(x: T.Any, y: T.Any) -> bool:  #28 (line in Coconut source)
        """
    leq :: PartialOrd a => a -> a -> Bool
    """  #28 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, All, 'All', 1)  # type: _coconut_matched_fields  #35 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Any, 'Any', 1)  # type: _coconut_matched_fields  #36 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #38 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #39 (line in Coconut source)
        _coconut_case_x_0 = x  #33 (line in Coconut source)
        _coconut_case_y_0 = y  #33 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__leq__"):  #33 (line in Coconut source)
            return method(_coconut_case_x_0, "__leq__")(_coconut_case_y_0)  #33 (line in Coconut source)
        _coconut_case_item_0 = x  # type: ignore  #34 (line in Coconut source)
        if _coconut.bool():  # type: ignore  #34 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  # type: ignore  #34 (line in Coconut source)
            return _coconut_case_x_1 <= y  # type: ignore  #34 (line in Coconut source)
        _coconut_case_item_1 = x  #35 (line in Coconut source)
        _coconut_case_item_2 = y  #35 (line in Coconut source)
        if _coconut.bool():  #35 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #35 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, All)  #35 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, All)  #35 (line in Coconut source)
            _coconut_case_y_1 = _coconut.data_fields_tuple(_coconut.fields_of(All)(_coconut_case_item_2))[0]  #35 (line in Coconut source)
            return _coconut_case_x_2 <= _coconut_case_y_1  #35 (line in Coconut source)
        _coconut_case_item_3 = x  #36 (line in Coconut source)
        _coconut_case_item_4 = y  #36 (line in Coconut source)
        if _coconut.bool():  #36 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #36 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Any)  #36 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Any)  #36 (line in Coconut source)
            _coconut_case_y_2 = _coconut.data_fields_tuple(_coconut.fields_of(Any)(_coconut_case_item_4))[0]  #36 (line in Coconut source)
            return _coconut_case_x_3 <= _coconut_case_y_2  #36 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #37 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #37 (line in Coconut source)
            _coconut_case_x_4 = _coconut_case_y_3 = _coconut_sentinel  #37 (line in Coconut source)
            return isSubmapOfBy(leq, _coconut_case_x_4, _coconut_case_y_3)  #37 (line in Coconut source)
        _coconut_case_item_5 = x  #38 (line in Coconut source)
        _coconut_case_item_6 = y  #38 (line in Coconut source)
        if _coconut.bool():  #38 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #38 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, Right)  #38 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, Right)  #38 (line in Coconut source)
            _coconut_case_y_4 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_item_6))[0]  #38 (line in Coconut source)
            return leq(_coconut_case_x_5, _coconut_case_y_4)  #38 (line in Coconut source)
        _coconut_case_item_7 = x  #39 (line in Coconut source)
        _coconut_case_item_8 = y  #39 (line in Coconut source)
        if _coconut.bool():  #39 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #39 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, Left)  #39 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, Left)  #39 (line in Coconut source)
            _coconut_case_y_5 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_item_8))[0]  #39 (line in Coconut source)
            return leq(_coconut_case_x_6, _coconut_case_y_5)  #39 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Either, _coconut.typing.cast(Either, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #40 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #40 (line in Coconut source)
            _coconut_case_x_7 = _coconut_case_y_6 = _coconut_sentinel  #40 (line in Coconut source)
            return (isinstance)(_coconut_case_x_7, Left)  #40 (line in Coconut source)
        _coconut_case_x_8 = _coconut_case_y_7 = _coconut_sentinel  #41 (line in Coconut source)
        if type(_coconut_case_x_8) is tuple:  #41 (line in Coconut source)
            return all(map(leq, _coconut_case_x_8, _coconut_case_y_7, strict=True))  #41 (line in Coconut source)
        _coconut_case_item_9 = x  #42 (line in Coconut source)
        if _coconut.bool():  #42 (line in Coconut source)
            _coconut_case_x_9 = _coconut_case_y_8 = _coconut_sentinel  #42 (line in Coconut source)
            return isSubsequenceOf(_coconut_case_x_9, _coconut_case_y_8)  #42 (line in Coconut source)
        _coconut_case_x_10 = _coconut_case_y_9 = _coconut_sentinel  #43 (line in Coconut source)
        if (defines)(_coconut_case_x_10, "__or__"):  #43 (line in Coconut source)
            return _coconut_case_x_10 | _coconut_case_y_9 == _coconut_case_y_9  #43 (line in Coconut source)
        _coconut_case_x_11 = _coconut_sentinel  #44 (line in Coconut source)
        return noInstance("PartialOrd", _coconut_case_x_11)  #44 (line in Coconut source)


else:  #28 (line in Coconut source)
    @_coconut_tco  #28 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'bool'})  #28 (line in Coconut source)
    def leq(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #28 (line in Coconut source)
        """
    leq :: PartialOrd a => a -> a -> Bool
    """  #28 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #28 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #28 (line in Coconut source)
        while True:  #28 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #28 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #28 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #28 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #28 (line in Coconut source)
            if not _coconut_match_check_0:  #33 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #33 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #33 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #33 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #33 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #33 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_1  #33 (line in Coconut source)
                    if not _coconut_match_kwargs:  #33 (line in Coconut source)
                        _coconut_match_check_0 = True  #33 (line in Coconut source)
                if _coconut_match_check_0:  #33 (line in Coconut source)
                    x = _coconut_match_set_name_x  #33 (line in Coconut source)
                    y = _coconut_match_set_name_y  #33 (line in Coconut source)
                    if (defines)(x, "__leq__"):  #33 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__leq__"))(y)  #33 (line in Coconut source)
                    else:  #33 (line in Coconut source)
                        _coconut_match_check_0 = False  #33 (line in Coconut source)

            if not _coconut_match_check_0:  # type: ignore  #34 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #34 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  # type: ignore  #34 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #34 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  # type: ignore  #34 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_2, (_Number, _Set)):  # type: ignore  #34 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2  # type: ignore  #34 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_3  # type: ignore  #34 (line in Coconut source)
                        if not _coconut_match_kwargs:  # type: ignore  #34 (line in Coconut source)
                            _coconut_match_check_0 = True  # type: ignore  #34 (line in Coconut source)
                if _coconut_match_check_0:  # type: ignore  #34 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #34 (line in Coconut source)
                    y = _coconut_match_set_name_y  # type: ignore  #34 (line in Coconut source)

                    return x <= y  # type: ignore  #34 (line in Coconut source)

            if not _coconut_match_check_0:  #35 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #35 (line in Coconut source)
                if _coconut_match_args_len == 2:  #35 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #35 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #35 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_4, All if TYPE_CHECKING or _coconut_type(All) is _coconut_type else _coconut_checkable(All))) and (_coconut.isinstance(_coconut_match_temp_5, All if TYPE_CHECKING or _coconut_type(All) is _coconut_type else _coconut_checkable(All))):  #35 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_4, All, 'All', 1)  # type: _coconut_matched_fields  #35 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_5, All, 'All', 1)  # type: _coconut_matched_fields  #35 (line in Coconut source)
                        if (_coconut_match_temp_6 is not None) and (_coconut_match_temp_7 is not None):  #35 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_6[0]  #35 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_7[0]  #35 (line in Coconut source)
                            if not _coconut_match_kwargs:  #35 (line in Coconut source)
                                _coconut_match_check_0 = True  #35 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #35 (line in Coconut source)
                            _coconut_match_check_0 = None  #35 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, All, 'All', 1, ())  #35 (line in Coconut source)
                if _coconut_match_check_0:  #35 (line in Coconut source)
                    x = _coconut_match_set_name_x  #35 (line in Coconut source)
                    y = _coconut_match_set_name_y  #35 (line in Coconut source)

                    return x <= y  #35 (line in Coconut source)

            if not _coconut_match_check_0:  #36 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #36 (line in Coconut source)
                if _coconut_match_args_len == 2:  #36 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #36 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1]  #36 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_8, Any if TYPE_CHECKING or _coconut_type(Any) is _coconut_type else _coconut_checkable(Any))) and (_coconut.isinstance(_coconut_match_temp_9, Any if TYPE_CHECKING or _coconut_type(Any) is _coconut_type else _coconut_checkable(Any))):  #36 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, Any, 'Any', 1)  # type: _coconut_matched_fields  #36 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_9, Any, 'Any', 1)  # type: _coconut_matched_fields  #36 (line in Coconut source)
                        if (_coconut_match_temp_10 is not None) and (_coconut_match_temp_11 is not None):  #36 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_10[0]  #36 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_11[0]  #36 (line in Coconut source)
                            if not _coconut_match_kwargs:  #36 (line in Coconut source)
                                _coconut_match_check_0 = True  #36 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #36 (line in Coconut source)
                            _coconut_match_check_0 = None  #36 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_8, Any, 'Any', 1, ())  #36 (line in Coconut source)
                if _coconut_match_check_0:  #36 (line in Coconut source)
                    x = _coconut_match_set_name_x  #36 (line in Coconut source)
                    y = _coconut_match_set_name_y  #36 (line in Coconut source)

                    return x <= y  #36 (line in Coconut source)

            if not _coconut_match_check_0:  #37 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #37 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #37 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #37 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #37 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_12, _Mapping):  #37 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12  #37 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_13  #37 (line in Coconut source)
                        if not _coconut_match_kwargs:  #37 (line in Coconut source)
                            _coconut_match_check_0 = True  #37 (line in Coconut source)
                if _coconut_match_check_0:  #37 (line in Coconut source)
                    x = _coconut_match_set_name_x  #37 (line in Coconut source)
                    y = _coconut_match_set_name_y  #37 (line in Coconut source)

                    return _coconut_tail_call_of(isSubmapOfBy)(leq, x, y)  #37 (line in Coconut source)

            if not _coconut_match_check_0:  #38 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #38 (line in Coconut source)
                if _coconut_match_args_len == 2:  #38 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #38 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1]  #38 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_14, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))) and (_coconut.isinstance(_coconut_match_temp_15, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #38 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_14, Right, 'Right', 1)  # type: _coconut_matched_fields  #38 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_15, Right, 'Right', 1)  # type: _coconut_matched_fields  #38 (line in Coconut source)
                        if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_17 is not None):  #38 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_16[0]  #38 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_17[0]  #38 (line in Coconut source)
                            if not _coconut_match_kwargs:  #38 (line in Coconut source)
                                _coconut_match_check_0 = True  #38 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #38 (line in Coconut source)
                            _coconut_match_check_0 = None  #38 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_14, Right, 'Right', 1, ())  #38 (line in Coconut source)
                if _coconut_match_check_0:  #38 (line in Coconut source)
                    x = _coconut_match_set_name_x  #38 (line in Coconut source)
                    y = _coconut_match_set_name_y  #38 (line in Coconut source)

                    try:  #38 (line in Coconut source)
                        _coconut_tre_check_0 = leq is _coconut_recursive_func_0  #38 (line in Coconut source)
                    except _coconut.NameError:  #38 (line in Coconut source)
                        _coconut_tre_check_0 = False  #38 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #38 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x, y)  #38 (line in Coconut source)
                        continue  #38 (line in Coconut source)
                    else:  #38 (line in Coconut source)
                        return _coconut_tail_call_of(leq)(x, y)  #38 (line in Coconut source)


            if not _coconut_match_check_0:  #39 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #39 (line in Coconut source)
                if _coconut_match_args_len == 2:  #39 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #39 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1]  #39 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_18, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))) and (_coconut.isinstance(_coconut_match_temp_19, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #39 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, Left, 'Left', 1)  # type: _coconut_matched_fields  #39 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_19, Left, 'Left', 1)  # type: _coconut_matched_fields  #39 (line in Coconut source)
                        if (_coconut_match_temp_20 is not None) and (_coconut_match_temp_21 is not None):  #39 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_20[0]  #39 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_21[0]  #39 (line in Coconut source)
                            if not _coconut_match_kwargs:  #39 (line in Coconut source)
                                _coconut_match_check_0 = True  #39 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #39 (line in Coconut source)
                            _coconut_match_check_0 = None  #39 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_18, Left, 'Left', 1, ())  #39 (line in Coconut source)
                if _coconut_match_check_0:  #39 (line in Coconut source)
                    x = _coconut_match_set_name_x  #39 (line in Coconut source)
                    y = _coconut_match_set_name_y  #39 (line in Coconut source)

                    try:  #39 (line in Coconut source)
                        _coconut_tre_check_0 = leq is _coconut_recursive_func_0  #39 (line in Coconut source)
                    except _coconut.NameError:  #39 (line in Coconut source)
                        _coconut_tre_check_0 = False  #39 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #39 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x, y)  #39 (line in Coconut source)
                        continue  #39 (line in Coconut source)
                    else:  #39 (line in Coconut source)
                        return _coconut_tail_call_of(leq)(x, y)  #39 (line in Coconut source)


            if not _coconut_match_check_0:  #40 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #40 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #40 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #40 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_22, Either):  #40 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_22  #40 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_23  #40 (line in Coconut source)
                        if not _coconut_match_kwargs:  #40 (line in Coconut source)
                            _coconut_match_check_0 = True  #40 (line in Coconut source)
                if _coconut_match_check_0:  #40 (line in Coconut source)
                    x = _coconut_match_set_name_x  #40 (line in Coconut source)
                    y = _coconut_match_set_name_y  #40 (line in Coconut source)

                    return (isinstance)(x, Left)  #40 (line in Coconut source)

            if not _coconut_match_check_0:  #41 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #41 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #41 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #41 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_24  #41 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_25  #41 (line in Coconut source)
                    if not _coconut_match_kwargs:  #41 (line in Coconut source)
                        _coconut_match_check_0 = True  #41 (line in Coconut source)
                if _coconut_match_check_0:  #41 (line in Coconut source)
                    x = _coconut_match_set_name_x  #41 (line in Coconut source)
                    y = _coconut_match_set_name_y  #41 (line in Coconut source)
                    if type(x) is tuple:  #41 (line in Coconut source)

                        return all(map(leq, x, y, strict=True))  #41 (line in Coconut source)
                    else:  #41 (line in Coconut source)
                        _coconut_match_check_0 = False  #41 (line in Coconut source)

            if not _coconut_match_check_0:  #42 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #42 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #42 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #42 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_26, (list, str)):  #42 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_26  #42 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_27  #42 (line in Coconut source)
                        if not _coconut_match_kwargs:  #42 (line in Coconut source)
                            _coconut_match_check_0 = True  #42 (line in Coconut source)
                if _coconut_match_check_0:  #42 (line in Coconut source)
                    x = _coconut_match_set_name_x  #42 (line in Coconut source)
                    y = _coconut_match_set_name_y  #42 (line in Coconut source)

                    return _coconut_tail_call_of(isSubsequenceOf)(x, y)  #42 (line in Coconut source)

            if not _coconut_match_check_0:  #43 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #43 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #43 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #43 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_28  #43 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_29  #43 (line in Coconut source)
                    if not _coconut_match_kwargs:  #43 (line in Coconut source)
                        _coconut_match_check_0 = True  #43 (line in Coconut source)
                if _coconut_match_check_0:  #43 (line in Coconut source)
                    x = _coconut_match_set_name_x  #43 (line in Coconut source)
                    y = _coconut_match_set_name_y  #43 (line in Coconut source)
                    if (defines)(x, "__or__"):  #43 (line in Coconut source)

                        return x | y == y  #43 (line in Coconut source)
                    else:  #43 (line in Coconut source)
                        _coconut_match_check_0 = False  #43 (line in Coconut source)

            if not _coconut_match_check_0:  #44 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #44 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #44 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #44 (line in Coconut source)
                    if not _coconut_match_kwargs:  #44 (line in Coconut source)
                        _coconut_match_check_0 = True  #44 (line in Coconut source)
                if _coconut_match_check_0:  #44 (line in Coconut source)
                    x = _coconut_match_set_name_x  #44 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("PartialOrd", x)  #44 (line in Coconut source)



            if not _coconut_match_check_0:  #28 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def leq', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #28 (line in Coconut source)
            return None  #28 (line in Coconut source)

    _coconut_recursive_func_0 = leq  #28 (line in Coconut source)



@_coconut_tco  #47 (line in Coconut source)
def comparable(x: T.Any, y: T.Any) -> bool:  #47 (line in Coconut source)
    """comparable :: PartialOrd a => a -> a -> Bool"""  #48 (line in Coconut source)
    if TYPE_CHECKING:  #49 (line in Coconut source)
        return leq(x, y) or leq(y, x)  #49 (line in Coconut source)
    else:  #49 (line in Coconut source)
        _coconut_tail_operand_0 = leq(x, y)  #49 (line in Coconut source)
        if _coconut_tail_operand_0:  #49 (line in Coconut source)
            return _coconut_tail_operand_0  #49 (line in Coconut source)
        return _coconut_tail_call_of(leq)(y, x)  #49 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(comparable)  #47 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def partialOrdEq(x: T.Any, y: T.Any) -> bool:  #52 (line in Coconut source)
    """
    partialOrdEq :: PartialOrd a => a -> a -> Bool
    -- the (==) that goes with leq
    """  #56 (line in Coconut source)
    if TYPE_CHECKING:  #57 (line in Coconut source)
        return leq(x, y) and leq(y, x)  #57 (line in Coconut source)
    else:  #57 (line in Coconut source)
        _coconut_tail_operand_1 = leq(x, y)  #57 (line in Coconut source)
        if not _coconut_tail_operand_1:  #57 (line in Coconut source)
            return _coconut_tail_operand_1  #57 (line in Coconut source)
        return _coconut_tail_call_of(leq)(y, x)  #57 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(partialOrdEq)  #52 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #60 (line in Coconut source)

@_coconut_tco  #61 (line in Coconut source)
def _until_fixed(name: str, goes_on: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], bool], start: _coconut_typevar_A_0, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #60 (line in Coconut source)
    while True:  #60 (line in Coconut source)
        following = func(start)  #61 (line in Coconut source)
        if following == start:  #62 (line in Coconut source)
            return start  #63 (line in Coconut source)
        if not goes_on(start, following):  #64 (line in Coconut source)
            error(f"{name}: the function doesn't go one way")  #65 (line in Coconut source)
        try:  #66 (line in Coconut source)
            _coconut_tre_check_0 = _until_fixed is _coconut_recursive_func_1  #66 (line in Coconut source)
        except _coconut.NameError:  #66 (line in Coconut source)
            _coconut_tre_check_0 = False  #66 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #66 (line in Coconut source)
            (name, goes_on, start, func,) = (name, goes_on, following, func,)  #66 (line in Coconut source)
            continue  #66 (line in Coconut source)
        else:  #66 (line in Coconut source)
            return _coconut_tail_call_of(_until_fixed)(name, goes_on, following, func)  #66 (line in Coconut source)
        return None  #60 (line in Coconut source)


_coconut_recursive_func_1 = _until_fixed  #60 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_until_fixed)  #60 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #69 (line in Coconut source)

@_coconut_tco  #74 (line in Coconut source)
def lfpFrom(start: _coconut_typevar_A_1, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_A_1]) -> _coconut_typevar_A_1:  #69 (line in Coconut source)
    """
    lfpFrom :: PartialOrd a => a -> (a -> a) -> a
    -- applies a function until nothing changes, for one that only makes
    --  values greater (an error if it doesn't)
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(_until_fixed)("lfpFrom", leq, start, func)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lfpFrom)  #69 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #78 (line in Coconut source)

@_coconut_tco  #82 (line in Coconut source)
def unsafeLfpFrom(start: _coconut_typevar_A_2, func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_A_2]) -> _coconut_typevar_A_2:  #78 (line in Coconut source)
    """
    unsafeLfpFrom :: Eq a => a -> (a -> a) -> a
    -- lfpFrom, without looking at which way the function goes
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(_until_fixed)("unsafeLfpFrom", lambda x, y: True, start, func)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeLfpFrom)  #78 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #86 (line in Coconut source)

@_coconut_tco  #91 (line in Coconut source)
def gfpFrom(start: _coconut_typevar_A_3, func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_A_3]) -> _coconut_typevar_A_3:  #86 (line in Coconut source)
    """
    gfpFrom :: PartialOrd a => a -> (a -> a) -> a
    -- applies a function until nothing changes, for one that only makes
    --  values less
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(_until_fixed)("gfpFrom", lambda x, y: leq(y, x), start, func)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gfpFrom)  #86 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #95 (line in Coconut source)

@_coconut_tco  #96 (line in Coconut source)
def unsafeGfpFrom(start: _coconut_typevar_A_4, func: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #95 (line in Coconut source)
    """unsafeGfpFrom :: Eq a => a -> (a -> a) -> a"""  #96 (line in Coconut source)
    return _coconut_tail_call_of(_until_fixed)("unsafeGfpFrom", lambda x, y: True, start, func)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeGfpFrom)  #95 (line in Coconut source)


__all__ = [  #100 (line in Coconut source)
    "leq",  #101 (line in Coconut source)
    "comparable",  #102 (line in Coconut source)
    "partialOrdEq",  #103 (line in Coconut source)
    "lfpFrom",  #104 (line in Coconut source)
    "unsafeLfpFrom",  #105 (line in Coconut source)
    "gfpFrom",  #106 (line in Coconut source)
    "unsafeGfpFrom"]  #107 (line in Coconut source)

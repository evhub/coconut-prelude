#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf3093797

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/Ersatz/Orderable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Ersatz.Orderable: comparisons, as Bits.

They work on the same types as Ersatz.Equatable's, whose elements or fields are
compared from the first one (false is less than true, and a union's variants are
in order). For a type of yours that has another order, define __below__ (<?)
and __notAbove__ (<=?), which take another value and return a Bit.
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.deriving import constructors_of  #12 (line in Coconut source)
from prelude.base.foldable import toList  #13 (line in Coconut source)
from prelude.base.instances import defines  #14 (line in Coconut source)
from prelude.base.instances import method  #14 (line in Coconut source)
from prelude.Ersatz.Bit import asBit  #15 (line in Coconut source)
from prelude.Ersatz.Bit import Bit  #15 (line in Coconut source)
from prelude.Ersatz.Bit import bool_  #15 (line in Coconut source)
from prelude.Ersatz.Bit import false  #15 (line in Coconut source)
from prelude.Ersatz.Bit import true  #15 (line in Coconut source)
from prelude.Ersatz.Equatable import fieldsOf  #16 (line in Coconut source)
from prelude.Ersatz.Equatable import isList  #16 (line in Coconut source)
from prelude.Ersatz.Equatable import isRecord  #16 (line in Coconut source)
from prelude.Ersatz.Equatable import _coconut_op_U3d_U3d_U3d  #16 (line in Coconut source)




if TYPE_CHECKING:  #25 (line in Coconut source)
    @_coconut_tco  #25 (line in Coconut source)
    def _compared(orEqual: bool, x: T.Any, y: T.Any) -> Bit:  #25 (line in Coconut source)
        """Whether x is less than y, or also whether they're equal if orEqual."""  #25 (line in Coconut source)

        _coconut_case_x_0 = x  #28 (line in Coconut source)
        _coconut_case_y_0 = y  #28 (line in Coconut source)
        if (isinstance)(_coconut_case_x_0, Bit) or (isinstance)(_coconut_case_y_0, Bit):  #28 (line in Coconut source)
            return (~asBit(_coconut_case_x_0) | _coconut_case_y_0 if orEqual else ~asBit(_coconut_case_x_0) & _coconut_case_y_0)  #29 (line in Coconut source)
        _coconut_case_x_1 = x  #31 (line in Coconut source)
        _coconut_case_y_1 = y  #31 (line in Coconut source)
        if (defines)(_coconut_case_x_1, "__below__"):  #31 (line in Coconut source)
            return (method(_coconut_case_x_1, "__notAbove__" if orEqual else "__below__")(_coconut_case_y_1))  #32 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #34 (line in Coconut source)
        _coconut_case_y_2 = y  #34 (line in Coconut source)
        if (defines)(_coconut_case_y_2, "__below__"):  #34 (line in Coconut source)
            return (~method(_coconut_case_y_2, "__below__" if orEqual else "__notAbove__")(_coconut_case_x_2))  #35 (line in Coconut source)
        _coconut_case_x_3 = _coconut_case_y_3 = _coconut_sentinel  #37 (line in Coconut source)
        if (isinstance)(_coconut_case_x_3, T.Mapping):  #37 (line in Coconut source)
            return _lexicographic(  #37 (line in Coconut source)
                orEqual, sorted(_coconut_case_x_3.items(), key=_coconut.operator.itemgetter((0))), sorted(_coconut_case_y_3.items(), key=_coconut.operator.itemgetter((0))))  #38 (line in Coconut source)
        _coconut_case_x_4 = _coconut_case_y_4 = _coconut_sentinel  #40 (line in Coconut source)
        if (isRecord)(_coconut_case_x_4):  #40 (line in Coconut source)
            return (_lexicographic(orEqual, fieldsOf(_coconut_case_x_4), fieldsOf(_coconut_case_y_4)) if  #41 (line in Coconut source)
                type(_coconut_case_x_4) is type(_coconut_case_y_4)  #42 (line in Coconut source)
                else bool_(_constructor(_coconut_case_x_4) < _constructor(_coconut_case_y_4)))  #43 (line in Coconut source)
        _coconut_case_x_5 = _coconut_case_y_5 = _coconut_sentinel  #45 (line in Coconut source)
        if (isList)(_coconut_case_x_5):  #45 (line in Coconut source)
            return _lexicographic(  #45 (line in Coconut source)
                orEqual, list(toList(_coconut_case_x_5)), list(toList(_coconut_case_y_5)))  #46 (line in Coconut source)
        _coconut_case_x_6 = _coconut_case_y_6 = _coconut_sentinel  #48 (line in Coconut source)
        return bool_(_coconut_case_x_6 <= _coconut_case_y_6 if orEqual else _coconut_case_x_6 < _coconut_case_y_6)  #48 (line in Coconut source)


else:  #25 (line in Coconut source)
    @_coconut_tco  #25 (line in Coconut source)
    @_coconut_match_params('0 orEqual, x, y', {"orEqual": 'bool', "x": 'T.Any', "y": 'T.Any', "return": 'Bit'})  #25 (line in Coconut source)
    def _compared(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #25 (line in Coconut source)
        """Whether x is less than y, or also whether they're equal if orEqual."""  #25 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #25 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #25 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #25 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #25 (line in Coconut source)
        if not _coconut_match_check_0:  #28 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #28 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("orEqual" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #28 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("orEqual")  #28 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #28 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #28 (line in Coconut source)
                _coconut_match_set_name_orEqual = _coconut_match_temp_0  #28 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #28 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_2  #28 (line in Coconut source)
                if not _coconut_match_kwargs:  #28 (line in Coconut source)
                    _coconut_match_check_0 = True  #28 (line in Coconut source)
            if _coconut_match_check_0:  #28 (line in Coconut source)
                orEqual = _coconut_match_set_name_orEqual  #28 (line in Coconut source)
                x = _coconut_match_set_name_x  #28 (line in Coconut source)
                y = _coconut_match_set_name_y  #28 (line in Coconut source)
                if (isinstance)(x, Bit) or (isinstance)(y, Bit):  #28 (line in Coconut source)

                    return (~asBit(x) | y if orEqual else ~asBit(x) & y)  #29 (line in Coconut source)
                else:  #28 (line in Coconut source)
                    _coconut_match_check_0 = False  #28 (line in Coconut source)

        if not _coconut_match_check_0:  #31 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #31 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("orEqual" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #31 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("orEqual")  #31 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #31 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #31 (line in Coconut source)
                _coconut_match_set_name_orEqual = _coconut_match_temp_3  #31 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #31 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_5  #31 (line in Coconut source)
                if not _coconut_match_kwargs:  #31 (line in Coconut source)
                    _coconut_match_check_0 = True  #31 (line in Coconut source)
            if _coconut_match_check_0:  #31 (line in Coconut source)
                orEqual = _coconut_match_set_name_orEqual  #31 (line in Coconut source)
                x = _coconut_match_set_name_x  #31 (line in Coconut source)
                y = _coconut_match_set_name_y  #31 (line in Coconut source)
                if (defines)(x, "__below__"):  #31 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__notAbove__" if orEqual else "__below__"))(y)  #32 (line in Coconut source)
                else:  #31 (line in Coconut source)
                    _coconut_match_check_0 = False  #31 (line in Coconut source)

        if not _coconut_match_check_0:  #34 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #34 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("orEqual" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("orEqual")  #34 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #34 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #34 (line in Coconut source)
                _coconut_match_set_name_orEqual = _coconut_match_temp_6  #34 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #34 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_8  #34 (line in Coconut source)
                if not _coconut_match_kwargs:  #34 (line in Coconut source)
                    _coconut_match_check_0 = True  #34 (line in Coconut source)
            if _coconut_match_check_0:  #34 (line in Coconut source)
                orEqual = _coconut_match_set_name_orEqual  #34 (line in Coconut source)
                x = _coconut_match_set_name_x  #34 (line in Coconut source)
                y = _coconut_match_set_name_y  #34 (line in Coconut source)
                if (defines)(y, "__below__"):  #34 (line in Coconut source)

                    return (~method(y, "__below__" if orEqual else "__notAbove__")(x))  #35 (line in Coconut source)
                else:  #34 (line in Coconut source)
                    _coconut_match_check_0 = False  #34 (line in Coconut source)

        if not _coconut_match_check_0:  #37 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #37 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("orEqual" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #37 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("orEqual")  #37 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #37 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #37 (line in Coconut source)
                _coconut_match_set_name_orEqual = _coconut_match_temp_9  #37 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #37 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_11  #37 (line in Coconut source)
                if not _coconut_match_kwargs:  #37 (line in Coconut source)
                    _coconut_match_check_0 = True  #37 (line in Coconut source)
            if _coconut_match_check_0:  #37 (line in Coconut source)
                orEqual = _coconut_match_set_name_orEqual  #37 (line in Coconut source)
                x = _coconut_match_set_name_x  #37 (line in Coconut source)
                y = _coconut_match_set_name_y  #37 (line in Coconut source)
                if (isinstance)(x, T.Mapping):  #37 (line in Coconut source)

                    return _coconut_tail_call_of(_lexicographic)(  #37 (line in Coconut source)
                        orEqual, sorted(x.items(), key=_coconut.operator.itemgetter((0))), sorted(y.items(), key=_coconut.operator.itemgetter((0))))  #38 (line in Coconut source)
                else:  #37 (line in Coconut source)
                    _coconut_match_check_0 = False  #37 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #40 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("orEqual" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("orEqual")  #40 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #40 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #40 (line in Coconut source)
                _coconut_match_set_name_orEqual = _coconut_match_temp_12  #40 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_13  #40 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_14  #40 (line in Coconut source)
                if not _coconut_match_kwargs:  #40 (line in Coconut source)
                    _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                orEqual = _coconut_match_set_name_orEqual  #40 (line in Coconut source)
                x = _coconut_match_set_name_x  #40 (line in Coconut source)
                y = _coconut_match_set_name_y  #40 (line in Coconut source)
                if (isRecord)(x):  #40 (line in Coconut source)

                    if type(x) is type(y):  #42 (line in Coconut source)
                        return _coconut_tail_call_of(_lexicographic)(orEqual, fieldsOf(x), fieldsOf(y))  #41 (line in Coconut source)
                    return _coconut_tail_call_of(bool_)(_constructor(x) < _constructor(y))  #43 (line in Coconut source)
                else:  #40 (line in Coconut source)
                    _coconut_match_check_0 = False  #40 (line in Coconut source)

        if not _coconut_match_check_0:  #45 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #45 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("orEqual" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("orEqual")  #45 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #45 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #45 (line in Coconut source)
                _coconut_match_set_name_orEqual = _coconut_match_temp_15  #45 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_16  #45 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_17  #45 (line in Coconut source)
                if not _coconut_match_kwargs:  #45 (line in Coconut source)
                    _coconut_match_check_0 = True  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)
                orEqual = _coconut_match_set_name_orEqual  #45 (line in Coconut source)
                x = _coconut_match_set_name_x  #45 (line in Coconut source)
                y = _coconut_match_set_name_y  #45 (line in Coconut source)
                if (isList)(x):  #45 (line in Coconut source)

                    return _coconut_tail_call_of(_lexicographic)(  #45 (line in Coconut source)
                        orEqual, list(toList(x)), list(toList(y)))  #46 (line in Coconut source)
                else:  #45 (line in Coconut source)
                    _coconut_match_check_0 = False  #45 (line in Coconut source)

        if not _coconut_match_check_0:  #48 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #48 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("orEqual" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("orEqual")  #48 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #48 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #48 (line in Coconut source)
                _coconut_match_set_name_orEqual = _coconut_match_temp_18  #48 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_19  #48 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_20  #48 (line in Coconut source)
                if not _coconut_match_kwargs:  #48 (line in Coconut source)
                    _coconut_match_check_0 = True  #48 (line in Coconut source)
            if _coconut_match_check_0:  #48 (line in Coconut source)
                orEqual = _coconut_match_set_name_orEqual  #48 (line in Coconut source)
                x = _coconut_match_set_name_x  #48 (line in Coconut source)
                y = _coconut_match_set_name_y  #48 (line in Coconut source)

                return _coconut_tail_call_of(bool_)(x <= y if orEqual else x < y)  #48 (line in Coconut source)



        if _coconut_match_check_0 is False:  #25 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _compared', _coconut_match_args, _coconut_match_kwargs)  #25 (line in Coconut source)




@_coconut_tco  #51 (line in Coconut source)
def _constructor(x: T.Any) -> int:  #51 (line in Coconut source)
    """A union's variants are in order."""  #52 (line in Coconut source)
    return _coconut_tail_call_of(constructors_of(getattr(type(x), "__union__", type(x))).index)(type(x))  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constructor)  #51 (line in Coconut source)


def _lexicographic(orEqual: bool, xs: _coconut.typing.Sequence[T.Any], ys: _coconut.typing.Sequence[T.Any]) -> Bit:  #56 (line in Coconut source)
    """Compare the first elements that differ, or else the lengths."""  #57 (line in Coconut source)
    return reduce(  #58 (line in Coconut source)
        lambda rest, pair: ((_coconut_op_U3d_U3d_U3d)(pair[0], pair[1])) & rest | ((_coconut_op_U3c_U3f)(pair[0], pair[1])),  #59 (line in Coconut source)
        (reversed)((list)(zip(xs, ys))),  #60 (line in Coconut source)
        true if len(xs) < len(ys) or orEqual and len(xs) == len(ys) else false)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lexicographic)  #56 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def isLess(x: T.Any, y: T.Any) -> Bit:  #65 (line in Coconut source)
    """
    (<?) :: Orderable t => t -> t -> Bit
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(_compared)(False, x, y)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isLess)  #65 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def isAtMost(x: T.Any, y: T.Any) -> Bit:  #72 (line in Coconut source)
    """
    (<=?) :: Orderable t => t -> t -> Bit
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(_compared)(True, x, y)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAtMost)  #72 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def isAtLeast(x: T.Any, y: T.Any) -> Bit:  #79 (line in Coconut source)
    """
    (>=?) :: Orderable t => t -> t -> Bit
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of((isAtMost))(y, x)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAtLeast)  #79 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def isGreater(x: T.Any, y: T.Any) -> Bit:  #86 (line in Coconut source)
    """
    (>?) :: Orderable t => t -> t -> Bit
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of((isLess))(y, x)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isGreater)  #86 (line in Coconut source)


_coconut_op_U3c_U3f = isLess  #93 (line in Coconut source)
_coconut_op_U3c_U3d_U3f = isAtMost  #94 (line in Coconut source)
_coconut_op_U3e_U3d_U3f = isAtLeast  #95 (line in Coconut source)
_coconut_op_U3e_U3f = isGreater  #96 (line in Coconut source)


__all__ = ["_coconut_op_U3c_U3f", "_coconut_op_U3c_U3d_U3f", "_coconut_op_U3e_U3d_U3f", "_coconut_op_U3e_U3f",  #99 (line in Coconut source)
    "isLess",  #104 (line in Coconut source)
    "isAtMost",  #105 (line in Coconut source)
    "isAtLeast",  #106 (line in Coconut source)
    "isGreater"]  #107 (line in Coconut source)

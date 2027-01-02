#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x968ae6c5

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Generics/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
What Data.Generics.Product and Data.Generics.Sum (the generic-lens package)
find out about types from their annotations.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import dataclasses as _dataclasses  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.deriving import constructors_of  #9 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #10 (line in Coconut source)
from prelude.util import field_names  #11 (line in Coconut source)
from prelude.util import _union_of  #11 (line in Coconut source)
from prelude.util import field_types  #11 (line in Coconut source)
from prelude.util import type_parts  #11 (line in Coconut source)
from prelude.util import unalias  #11 (line in Coconut source)


def same_types(x: T.Any, y: T.Any) -> bool:  #14 (line in Coconut source)
    """Whether two types are the same, however they're written."""  #15 (line in Coconut source)
    x_parts, y_parts = (_parts(x), _parts(y))  #16 (line in Coconut source)
    return x_parts[0] == y_parts[0] and len(x_parts[1]) == len(y_parts[1]) and all(  #17 (line in Coconut source)
        map(same_types, x_parts[1], y_parts[1]))  #18 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(same_types)  #14 (line in Coconut source)


if TYPE_CHECKING:  #22 (line in Coconut source)
    @_coconut_tco  #22 (line in Coconut source)
    def _parts(tp: T.Any) -> (_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[T.Any]]):  #22 (line in Coconut source)

        _coconut_case_item_0 = tp  #25 (line in Coconut source)
        if _coconut.bool():  #25 (line in Coconut source)
            tps = _coconut_sentinel  #25 (line in Coconut source)
            return (list, tps)  #25 (line in Coconut source)
        _coconut_case_tp_0 = _coconut_sentinel  #26 (line in Coconut source)
        return type_parts(_coconut_case_tp_0)  #26 (line in Coconut source)


else:  #22 (line in Coconut source)
    @_coconut_tco  #22 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'T.Any', "return": '(_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[T.Any]])'})  #22 (line in Coconut source)
    def _parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #22 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #22 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #22 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #22 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #22 (line in Coconut source)
        # (such as the arguments of a function, which are in a list)
        if not _coconut_match_check_0:  #25 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #25 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tps" in _coconut_match_kwargs)):  #25 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tps")  #25 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, (list, tuple)):  #25 (line in Coconut source)
                    _coconut_match_set_name_tps = _coconut_match_temp_0  #25 (line in Coconut source)
                    if not _coconut_match_kwargs:  #25 (line in Coconut source)
                        _coconut_match_check_0 = True  #25 (line in Coconut source)
            if _coconut_match_check_0:  #25 (line in Coconut source)
                tps = _coconut_match_set_name_tps  #25 (line in Coconut source)

                return (list, tps)  #25 (line in Coconut source)

        if not _coconut_match_check_0:  #26 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #26 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #26 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #26 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_1  #26 (line in Coconut source)
                if not _coconut_match_kwargs:  #26 (line in Coconut source)
                    _coconut_match_check_0 = True  #26 (line in Coconut source)
            if _coconut_match_check_0:  #26 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #26 (line in Coconut source)

                return _coconut_tail_call_of(type_parts)(tp)  #26 (line in Coconut source)



        if _coconut_match_check_0 is False:  #22 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parts', _coconut_match_args, _coconut_match_kwargs)  #22 (line in Coconut source)




@_coconut_tco  #29 (line in Coconut source)
def is_record(cls: T.Any) -> bool:  #29 (line in Coconut source)
    if TYPE_CHECKING:  #29 (line in Coconut source)
        return (hasattr)(cls, "_fields") or _dataclasses.is_dataclass(  #29 (line in Coconut source)
            cls)  #30 (line in Coconut source)
    else:  #29 (line in Coconut source)
        _coconut_tail_operand_0 = (hasattr)(cls, "_fields")  #29 (line in Coconut source)
        if _coconut_tail_operand_0:  #29 (line in Coconut source)
            return _coconut_tail_operand_0  #29 (line in Coconut source)
        return _coconut_tail_call_of(_dataclasses.is_dataclass)(cls)  #29 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_record)  #29 (line in Coconut source)


@_coconut_tco  #34 (line in Coconut source)
def record_types(cls: T.Any) -> T.Mapping[str, T.Any]:  #34 (line in Coconut source)
    """The type of each field of a record."""  #35 (line in Coconut source)
    if (hasattr)(cls, "_fields"):  #36 (line in Coconut source)
        return _coconut_tail_call_of(field_types)(cls)  #37 (line in Coconut source)
    hints = T.get_type_hints(cls)  #38 (line in Coconut source)
    return {name: unalias(hints[name]) for name in field_names(cls)}  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(record_types)  #34 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #42 (line in Coconut source)

def only(found: _coconut.typing.Sequence[_coconut_typevar_A_0], problem: str) -> _coconut_typevar_A_0:  #42 (line in Coconut source)
    """The only thing that was found, without which it's as if something doesn't type check."""  #43 (line in Coconut source)
    if len(found) != 1:  #44 (line in Coconut source)
        raise TypeError(f"{'no' if not found else len(found)} {problem}")  #45 (line in Coconut source)
    return found[0]  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(only)  #42 (line in Coconut source)


if TYPE_CHECKING:  #49 (line in Coconut source)
    def name_at(i: int, x: T.Any) -> _coconut.typing.Union[str, int]:  #49 (line in Coconut source)
        """The name of a record's field at a position, or an index into a tuple."""  #49 (line in Coconut source)

        _coconut_case_x_0 = x  #52 (line in Coconut source)
        if _is_plain_tuple(_coconut_case_x_0):  #52 (line in Coconut source)
            return i - 1  #52 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #53 (line in Coconut source)
        return field_names(type(_coconut_case_x_1))[i - 1]  #53 (line in Coconut source)


else:  #49 (line in Coconut source)
    @_coconut_match_params('0 i, x', {"i": 'int', "x": 'T.Any', "return": '_coconut.typing.Union[str, int]'})  #49 (line in Coconut source)
    def name_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)
        """The name of a record's field at a position, or an index into a tuple."""  #49 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #49 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #49 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #49 (line in Coconut source)
        if not _coconut_match_check_1:  #52 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #52 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("i" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("i")  #52 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #52 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_2  #52 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #52 (line in Coconut source)
                if not _coconut_match_kwargs:  #52 (line in Coconut source)
                    _coconut_match_check_1 = True  #52 (line in Coconut source)
            if _coconut_match_check_1:  #52 (line in Coconut source)
                i = _coconut_match_set_name_i  #52 (line in Coconut source)
                x = _coconut_match_set_name_x  #52 (line in Coconut source)
                if _is_plain_tuple(x):  #52 (line in Coconut source)

                    return i - 1  #52 (line in Coconut source)
                else:  #52 (line in Coconut source)
                    _coconut_match_check_1 = False  #52 (line in Coconut source)

        if not _coconut_match_check_1:  #53 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #53 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("i" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("i")  #53 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #53 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_4  #53 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #53 (line in Coconut source)
                if not _coconut_match_kwargs:  #53 (line in Coconut source)
                    _coconut_match_check_1 = True  #53 (line in Coconut source)
            if _coconut_match_check_1:  #53 (line in Coconut source)
                i = _coconut_match_set_name_i  #53 (line in Coconut source)
                x = _coconut_match_set_name_x  #53 (line in Coconut source)

                return field_names(type(x))[i - 1]  #53 (line in Coconut source)



        if _coconut_match_check_1 is False:  #49 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def name_at', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)




@_coconut_tco  #56 (line in Coconut source)
def name_of_type(tp: T.Any, cls: T.Any) -> str:  #56 (line in Coconut source)
    """The name of the only field that has a type."""  #57 (line in Coconut source)
    return _coconut_tail_call_of(only)(  #58 (line in Coconut source)
        [name for name, each in record_types(cls).items() if same_types(each, tp)],  #59 (line in Coconut source)
        f"fields of {cls.__name__} have the type {tp}")  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(name_of_type)  #56 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def constructor_named(name: str, tp: T.Any) -> T.Any:  #64 (line in Coconut source)
    """The constructor of a union, or of a data type, with this name."""  #65 (line in Coconut source)
    return _coconut_tail_call_of(only)(  #66 (line in Coconut source)
        [con for con in constructors_of(type_parts(tp)[0]) if con.__name__ == name],  #67 (line in Coconut source)
        f"constructors of {tp} are called {name}")  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constructor_named)  #64 (line in Coconut source)


def contents_types(con: T.Any, tp: T.Any) -> _coconut.typing.Sequence[T.Any]:  #72 (line in Coconut source)
    """The types of a constructor's fields, for a type that could have arguments."""  #73 (line in Coconut source)
    origin, args = type_parts(tp)  #74 (line in Coconut source)
    return [*field_types(con, args, (origin if (__coconut_none_coalesce_0__ := _union_of(con)) is None else __coconut_none_coalesce_0__)).values(),]  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contents_types)  #72 (line in Coconut source)


def constructors_with(contents: _coconut.typing.Sequence[T.Any], tp: T.Any) -> _coconut.typing.Sequence[T.Any]:  #78 (line in Coconut source)
    return [con  #79 (line in Coconut source)
        for con in constructors_of(type_parts(tp)[0])  #80 (line in Coconut source)
        if same_types(contents_types(con, tp), contents)]  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constructors_with)  #78 (line in Coconut source)


__all__ = [  #85 (line in Coconut source)
    "same_types",  #86 (line in Coconut source)
    "is_record",  #87 (line in Coconut source)
    "record_types",  #88 (line in Coconut source)
    "only",  #89 (line in Coconut source)
    "name_at",  #90 (line in Coconut source)
    "name_of_type",  #91 (line in Coconut source)
    "constructor_named",  #92 (line in Coconut source)
    "contents_types",  #93 (line in Coconut source)
    "constructors_with"]  #94 (line in Coconut source)

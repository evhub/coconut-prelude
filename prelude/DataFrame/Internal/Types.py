#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x12b375a0

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/DataFrame/Internal/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
DataFrame.Internal.Types: the types of columns' elements, which are values here.

They're Python's types, such as int, str, and Maybe[float]; typeName gives the
names that Haskell has for them. An element of a Maybe's column is a Just or
nothing, and a missing one may also be written None.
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


import builtins as _builtins  #8 (line in Coconut source)
if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #10 (line in Coconut source)
from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.util import _union_of  #12 (line in Coconut source)
from prelude.util import type_parts  #12 (line in Coconut source)
from prelude.util import unalias  #12 (line in Coconut source)

if TYPE_CHECKING:  #14 (line in Coconut source)
    Type = _coconut.TypeAliasType("Type", 'T.Any')  # type: _coconut.typing.TypeAlias  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    Type = _coconut_type_alias('Type', 'T.Any', _coconut.globals())  #14 (line in Coconut source)


_NAMES: T.Mapping[T.Any, str] = _coconut_frozendict({int: "Int",  #16 (line in Coconut source)
    float: "Double",  #18 (line in Coconut source)
    str: "Text",  #19 (line in Coconut source)
    bool: "Bool",  #20 (line in Coconut source)
    bytes: "ByteString",  #21 (line in Coconut source)
    type(None): "()",  #22 (line in Coconut source)
    T.Any: "Any"})  #23 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #16 (line in Coconut source)


def isNullable(tp: Type) -> bool:  #27 (line in Coconut source)
    return type_parts(tp)[0] is Maybe  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNullable)  #27 (line in Coconut source)


def baseType(tp: Type) -> Type:  #30 (line in Coconut source)
    """
    type family BaseType a
    -- int for both int and Maybe[int]
    """  #34 (line in Coconut source)
    return type_parts(tp)[1][0] if isNullable(tp) and type_parts(tp)[1] else (  #35 (line in Coconut source)
        T.Any if isNullable(tp) else tp)  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(baseType)  #30 (line in Coconut source)


def nullable(tp: Type) -> Type:  #40 (line in Coconut source)
    """The type with missing values: Maybe[int] for both int and Maybe[int]."""  #41 (line in Coconut source)
    return tp if isNullable(tp) else T.cast(T.Any, Maybe)[tp]  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullable)  #40 (line in Coconut source)


def listOf(tp: Type) -> Type:  #45 (line in Coconut source)
    return T.cast(T.Any, _builtins.list)[tp]  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listOf)  #45 (line in Coconut source)


def elementType(tp: Type) -> Type:  #48 (line in Coconut source)
    """What a list's type has lists of."""  #49 (line in Coconut source)
    return type_parts(tp)[1][0] if type_parts(tp)[1] else T.Any  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elementType)  #48 (line in Coconut source)


def isListType(tp: Type) -> bool:  #53 (line in Coconut source)
    return type_parts(tp)[0] is _builtins.list  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isListType)  #53 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def typeName(tp: Type) -> str:  #57 (line in Coconut source)
    """
    columnTypeString :: Column -> String
    -- what Haskell calls a type: typeName(Maybe[int]) is "Maybe Int"
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(_type_name)(type_parts(tp)[0], type_parts(tp)[1], unalias(tp))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeName)  #57 (line in Coconut source)


if TYPE_CHECKING:  #65 (line in Coconut source)
    def _type_name(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> str:  #65 (line in Coconut source)

        _coconut_case_origin_0 = origin  #67 (line in Coconut source)
        if _coconut_case_origin_0 in _NAMES:  #67 (line in Coconut source)
            return _NAMES[_coconut_case_origin_0]  #67 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #68 (line in Coconut source)
        _coconut_case_item_0 = args  #68 (line in Coconut source)
        if _coconut.bool():  #68 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #68 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 1  #68 (line in Coconut source)
            _coconut_case_origin_1 = origin  #68 (line in Coconut source)
            elem = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #68 (line in Coconut source)
            if _coconut_case_origin_1 is _builtins.list:  #68 (line in Coconut source)
                return f"[{typeName(elem)}]"  #68 (line in Coconut source)
        _coconut_case_args_0 = _coconut_sentinel  #69 (line in Coconut source)
        _coconut_case_origin_2 = origin  #69 (line in Coconut source)
        if _coconut_case_origin_2 is tuple and _coconut_case_args_0:  #69 (line in Coconut source)
            return "(" + ",".join(map(typeName, _coconut_case_args_0)) + ")"  #70 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #71 (line in Coconut source)
        _coconut_case_item_1 = args  #71 (line in Coconut source)
        if _coconut.bool():  #75 (line in Coconut source)
            key = value = _coconut_sentinel  #71 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #75 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #75 (line in Coconut source)
            _coconut_case_origin_3 = origin  #75 (line in Coconut source)
            if (_coconut.isinstance)(_coconut_case_origin_3, type) and (issubclass)(_coconut_case_origin_3, _Mapping):  #75 (line in Coconut source)
                return f"Map {_argument(key)} {_argument(value)}"  #76 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_case_args_1 = _coconut_sentinel  #77 (line in Coconut source)
        return " ".join(  #77 (line in Coconut source)
            (getattr((tp if _coconut_case_origin_4 is None else _coconut_case_origin_4), "__name__", str(tp)).rstrip("_"),)  #78 (line in Coconut source)
            + tuple(map(_argument, _coconut_case_args_1)))  #79 (line in Coconut source)


else:  #65 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'str'})  #65 (line in Coconut source)
    def _type_name(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #65 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #65 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #65 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #65 (line in Coconut source)
        if not _coconut_match_check_0:  #67 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #67 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #67 (line in Coconut source)
                if not _coconut_match_kwargs:  #67 (line in Coconut source)
                    _coconut_match_check_0 = True  #67 (line in Coconut source)
            if _coconut_match_check_0:  #67 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #67 (line in Coconut source)
                if origin in _NAMES:  #67 (line in Coconut source)

                    return _NAMES[origin]  #67 (line in Coconut source)
                else:  #67 (line in Coconut source)
                    _coconut_match_check_0 = False  #67 (line in Coconut source)

        if not _coconut_match_check_0:  #68 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #68 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #68 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #68 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 1):  #68 (line in Coconut source)
                    _coconut_match_set_name_elem = _coconut_match_temp_0[0]  #68 (line in Coconut source)
                    if not _coconut_match_kwargs:  #68 (line in Coconut source)
                        _coconut_match_check_0 = True  #68 (line in Coconut source)
            if _coconut_match_check_0:  #68 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #68 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #68 (line in Coconut source)
                if origin is _builtins.list:  #68 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #68 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(origin, (elem,), _ if origin is _builtins.list)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #68 (line in Coconut source)

                    return f"[{typeName(elem)}]"  #68 (line in Coconut source)
                else:  #68 (line in Coconut source)
                    _coconut_match_check_0 = False  #68 (line in Coconut source)

        if not _coconut_match_check_0:  #69 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #69 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #69 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #69 (line in Coconut source)
                if not _coconut_match_kwargs:  #69 (line in Coconut source)
                    _coconut_match_check_0 = True  #69 (line in Coconut source)
            if _coconut_match_check_0:  #69 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #69 (line in Coconut source)
                args = _coconut_match_set_name_args  #69 (line in Coconut source)
                if origin is tuple and args:  #69 (line in Coconut source)

                    return "(" + ",".join(map(typeName, args)) + ")"  #70 (line in Coconut source)
                else:  #69 (line in Coconut source)
                    _coconut_match_check_0 = False  #69 (line in Coconut source)

        if not _coconut_match_check_0:  #71 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #71 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #71 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #71 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #71 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_1[0]  #71 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_1[1]  #71 (line in Coconut source)
                    if not _coconut_match_kwargs:  #71 (line in Coconut source)
                        _coconut_match_check_0 = True  #71 (line in Coconut source)
            if _coconut_match_check_0:  #71 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #71 (line in Coconut source)
                key = _coconut_match_set_name_key  #71 (line in Coconut source)
                value = _coconut_match_set_name_value  #71 (line in Coconut source)
                if (_coconut.isinstance)(origin, type) and (issubclass)(origin, _Mapping):  #75 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #71 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(origin, (key, value), _, if origin `isinstance` type and origin `issubclass` _Mapping)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #71 (line in Coconut source)

                    return f"Map {_argument(key)} {_argument(value)}"  #76 (line in Coconut source)
                else:  #75 (line in Coconut source)
                    _coconut_match_check_0 = False  #71 (line in Coconut source)

        if not _coconut_match_check_0:  #77 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #77 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #77 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #77 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_2  #77 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_3  #77 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_4  #77 (line in Coconut source)
                if not _coconut_match_kwargs:  #77 (line in Coconut source)
                    _coconut_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #77 (line in Coconut source)
                args = _coconut_match_set_name_args  #77 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #77 (line in Coconut source)

                return " ".join(  #77 (line in Coconut source)
                    (getattr((tp if origin is None else origin), "__name__", str(tp)).rstrip("_"),)  #78 (line in Coconut source)
                    + tuple(map(_argument, args)))  #79 (line in Coconut source)



        if _coconut_match_check_0 is False:  #65 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _type_name', _coconut_match_args, _coconut_match_kwargs)  #65 (line in Coconut source)




def _argument(tp: Type) -> str:  #83 (line in Coconut source)
    """A type as an argument of another one."""  #84 (line in Coconut source)
    name = typeName(tp)  #85 (line in Coconut source)
    return f"({name})" if " " in name and name[0] not in "[(" else name  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_argument)  #83 (line in Coconut source)


if TYPE_CHECKING:  #89 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    def typeOfValue(x: T.Any) -> Type:  #89 (line in Coconut source)
        """The type that an element has on its own."""  #89 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #93 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #95 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #96 (line in Coconut source)
        if x is None:  #92 (line in Coconut source)
            return T.cast(T.Any, Maybe)[T.Any]  #92 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #93 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #93 (line in Coconut source)
            return nullable(typeOfValue(_coconut_case_x_0))  #93 (line in Coconut source)
        _coconut_case_item_2 = x  #94 (line in Coconut source)
        if _coconut.bool():  #94 (line in Coconut source)
            return T.cast(T.Any, Maybe)[T.Any]  #94 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #95 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(x))[0]  #95 (line in Coconut source)
            return T.cast(T.Any, Either)[typeOfValue(_coconut_case_x_1), T.Any]  #95 (line in Coconut source)
        if _coconut.isinstance(x, Right):  #96 (line in Coconut source)
            _coconut_case_x_2 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(x))[0]  #96 (line in Coconut source)
            return T.cast(T.Any, Either)[T.Any, typeOfValue(_coconut_case_x_2)]  #96 (line in Coconut source)
        if _coconut.isinstance(x, list):  #97 (line in Coconut source)
            _coconut_case_x_3 = x  #97 (line in Coconut source)
            return listOf(commonType(_coconut_case_x_3))  #97 (line in Coconut source)
        _coconut_case_x_4 = x  #98 (line in Coconut source)
        if type(_coconut_case_x_4) is tuple:  #98 (line in Coconut source)
            return T.cast(T.Any, tuple)[tuple(map(typeOfValue, _coconut_case_x_4))]  #98 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #99 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #99 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #99 (line in Coconut source)
            return T.cast(T.Any, _Mapping)[commonType(_coconut_case_x_5.keys()), commonType(_coconut_case_x_5.values())]  #100 (line in Coconut source)
        _coconut_case_x_6 = _coconut_sentinel  #101 (line in Coconut source)
        return (type(_coconut_case_x_6) if (__coconut_none_coalesce_0__ := _union_of(type(_coconut_case_x_6))) is None else __coconut_none_coalesce_0__)  #101 (line in Coconut source)


else:  #89 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Type'})  #89 (line in Coconut source)
    def typeOfValue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #89 (line in Coconut source)
        """The type that an element has on its own."""  #89 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #89 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #89 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #89 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #89 (line in Coconut source)
        if not _coconut_match_check_1:  #92 (line in Coconut source)
            if _coconut_match_args_len == 1:  #92 (line in Coconut source)
                if _coconut_match_args[0] is None:  #92 (line in Coconut source)
                    if not _coconut_match_kwargs:  #92 (line in Coconut source)
                        _coconut_match_check_1 = True  #92 (line in Coconut source)
            if _coconut_match_check_1:  #92 (line in Coconut source)

                return T.cast(T.Any, Maybe)[T.Any]  #92 (line in Coconut source)

        if not _coconut_match_check_1:  #93 (line in Coconut source)
            if _coconut_match_args_len == 1:  #93 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #93 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #93 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #93 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #93 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6[0]  #93 (line in Coconut source)
                        if not _coconut_match_kwargs:  #93 (line in Coconut source)
                            _coconut_match_check_1 = True  #93 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #93 (line in Coconut source)
                        _coconut_match_check_1 = None  #93 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, Just, 'Just', 1, ())  #93 (line in Coconut source)
            if _coconut_match_check_1:  #93 (line in Coconut source)
                x = _coconut_match_set_name_x  #93 (line in Coconut source)

                return _coconut_tail_call_of(nullable)(typeOfValue(x))  #93 (line in Coconut source)

        if not _coconut_match_check_1:  #94 (line in Coconut source)
            if _coconut_match_args_len == 1:  #94 (line in Coconut source)
                if _coconut_match_args[0] == nothing:  #94 (line in Coconut source)
                    if not _coconut_match_kwargs:  #94 (line in Coconut source)
                        _coconut_match_check_1 = True  #94 (line in Coconut source)
            if _coconut_match_check_1:  #94 (line in Coconut source)

                return T.cast(T.Any, Maybe)[T.Any]  #94 (line in Coconut source)

        if not _coconut_match_check_1:  #95 (line in Coconut source)
            if _coconut_match_args_len == 1:  #95 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #95 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #95 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Left, 'Left', 1)  # type: _coconut_matched_fields  #95 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #95 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8[0]  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_1 = True  #95 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #95 (line in Coconut source)
                        _coconut_match_check_1 = None  #95 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_7, Left, 'Left', 1, ())  #95 (line in Coconut source)
            if _coconut_match_check_1:  #95 (line in Coconut source)
                x = _coconut_match_set_name_x  #95 (line in Coconut source)

                return T.cast(T.Any, Either)[typeOfValue(x), T.Any]  #95 (line in Coconut source)

        if not _coconut_match_check_1:  #96 (line in Coconut source)
            if _coconut_match_args_len == 1:  #96 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #96 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #96 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Right, 'Right', 1)  # type: _coconut_matched_fields  #96 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #96 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10[0]  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_1 = True  #96 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #96 (line in Coconut source)
                        _coconut_match_check_1 = None  #96 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, Right, 'Right', 1, ())  #96 (line in Coconut source)
            if _coconut_match_check_1:  #96 (line in Coconut source)
                x = _coconut_match_set_name_x  #96 (line in Coconut source)

                return T.cast(T.Any, Either)[T.Any, typeOfValue(x)]  #96 (line in Coconut source)

        if not _coconut_match_check_1:  #97 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #97 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #97 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_11, list):  #97 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #97 (line in Coconut source)
                    if not _coconut_match_kwargs:  #97 (line in Coconut source)
                        _coconut_match_check_1 = True  #97 (line in Coconut source)
            if _coconut_match_check_1:  #97 (line in Coconut source)
                x = _coconut_match_set_name_x  #97 (line in Coconut source)

                return _coconut_tail_call_of(listOf)(commonType(x))  #97 (line in Coconut source)

        if not _coconut_match_check_1:  #98 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #98 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #98 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12  #98 (line in Coconut source)
                if not _coconut_match_kwargs:  #98 (line in Coconut source)
                    _coconut_match_check_1 = True  #98 (line in Coconut source)
            if _coconut_match_check_1:  #98 (line in Coconut source)
                x = _coconut_match_set_name_x  #98 (line in Coconut source)
                if type(x) is tuple:  #98 (line in Coconut source)

                    return T.cast(T.Any, tuple)[tuple(map(typeOfValue, x))]  #98 (line in Coconut source)
                else:  #98 (line in Coconut source)
                    _coconut_match_check_1 = False  #98 (line in Coconut source)

        if not _coconut_match_check_1:  #99 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #99 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #99 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_13, _Mapping):  #99 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_13  #99 (line in Coconut source)
                    if not _coconut_match_kwargs:  #99 (line in Coconut source)
                        _coconut_match_check_1 = True  #99 (line in Coconut source)
            if _coconut_match_check_1:  #99 (line in Coconut source)
                x = _coconut_match_set_name_x  #99 (line in Coconut source)

                return T.cast(T.Any, _Mapping)[commonType(x.keys()), commonType(x.values())]  #100 (line in Coconut source)

        if not _coconut_match_check_1:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #101 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #101 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_14  #101 (line in Coconut source)
                if not _coconut_match_kwargs:  #101 (line in Coconut source)
                    _coconut_match_check_1 = True  #101 (line in Coconut source)
            if _coconut_match_check_1:  #101 (line in Coconut source)
                x = _coconut_match_set_name_x  #101 (line in Coconut source)

                return (type(x) if (__coconut_none_coalesce_0__ := _union_of(type(x))) is None else __coconut_none_coalesce_0__)  #101 (line in Coconut source)



        if not _coconut_match_check_1:  #89 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def typeOfValue', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #89 (line in Coconut source)




def commonType(xs: _coconut.typing.Iterable[T.Any]) -> Type:  #104 (line in Coconut source)
    """
    The type of a list of elements: float for ints and floats together, a Maybe
    if any of them is missing, and Any if they have nothing in common.
    """  #108 (line in Coconut source)
    types = list(dict.fromkeys(map(typeOfValue, xs)))  #109 (line in Coconut source)
    return reduce(_join, types) if types else T.Any  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commonType)  #104 (line in Coconut source)


if TYPE_CHECKING:  #113 (line in Coconut source)
    @_coconut_tco  #113 (line in Coconut source)
    def _join(a: Type, b: Type) -> Type:  #113 (line in Coconut source)

        if a == b:  #115 (line in Coconut source)
            return a  #115 (line in Coconut source)
        if isNullable(a) or isNullable(b):  #116 (line in Coconut source)
            return nullable(_join_base(baseType(a), baseType(b), isNullable(a), isNullable(b)))  #117 (line in Coconut source)
        _coconut_case_a_0 = _coconut_case_b_0 = _coconut_sentinel  #118 (line in Coconut source)
        if {_coconut_case_a_0, _coconut_case_b_0} == {int, float}:  #118 (line in Coconut source)
            return float  #118 (line in Coconut source)
        _coconut_case_a_1 = _coconut_case_b_1 = _coconut_sentinel  #119 (line in Coconut source)
        if isListType(_coconut_case_a_1) and isListType(_coconut_case_b_1):  #119 (line in Coconut source)
            return listOf(_join_any(elementType(_coconut_case_a_1), elementType(_coconut_case_b_1)))  #120 (line in Coconut source)
        _coconut_case_a_2 = _coconut_case_b_2 = _coconut_sentinel  #121 (line in Coconut source)
        if type_parts(_coconut_case_a_2)[0] is type_parts(_coconut_case_b_2)[0] is Either:  #121 (line in Coconut source)
            return T.cast(T.Any, Either)[tuple(  #122 (line in Coconut source)
                (_join_any(x, y) for x, y in zip(type_parts(_coconut_case_a_2)[1], type_parts(_coconut_case_b_2)[1])))]  #123 (line in Coconut source)
        return T.Any  #125 (line in Coconut source)


else:  #113 (line in Coconut source)
    @_coconut_tco  #113 (line in Coconut source)
    @_coconut_match_params('0 a, b', {"a": 'Type', "b": 'Type', "return": 'Type'})  #113 (line in Coconut source)
    def _join(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #113 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #113 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #113 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #113 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #113 (line in Coconut source)
        if not _coconut_match_check_2:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #115 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #115 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #115 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_15  #115 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_16  #115 (line in Coconut source)
                if not _coconut_match_kwargs:  #115 (line in Coconut source)
                    _coconut_match_check_2 = True  #115 (line in Coconut source)
            if _coconut_match_check_2:  #115 (line in Coconut source)
                a = _coconut_match_set_name_a  #115 (line in Coconut source)
                b = _coconut_match_set_name_b  #115 (line in Coconut source)
                if a == b:  #115 (line in Coconut source)

                    return a  #115 (line in Coconut source)
                else:  #115 (line in Coconut source)
                    _coconut_match_check_2 = False  #115 (line in Coconut source)

        if not _coconut_match_check_2:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #116 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #116 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #116 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_17  #116 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_18  #116 (line in Coconut source)
                if not _coconut_match_kwargs:  #116 (line in Coconut source)
                    _coconut_match_check_2 = True  #116 (line in Coconut source)
            if _coconut_match_check_2:  #116 (line in Coconut source)
                a = _coconut_match_set_name_a  #116 (line in Coconut source)
                b = _coconut_match_set_name_b  #116 (line in Coconut source)
                if isNullable(a) or isNullable(b):  #116 (line in Coconut source)

                    return _coconut_tail_call_of(nullable)(_join_base(baseType(a), baseType(b), isNullable(a), isNullable(b)))  #117 (line in Coconut source)
                else:  #116 (line in Coconut source)
                    _coconut_match_check_2 = False  #116 (line in Coconut source)

        if not _coconut_match_check_2:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #118 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #118 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #118 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_19  #118 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_20  #118 (line in Coconut source)
                if not _coconut_match_kwargs:  #118 (line in Coconut source)
                    _coconut_match_check_2 = True  #118 (line in Coconut source)
            if _coconut_match_check_2:  #118 (line in Coconut source)
                a = _coconut_match_set_name_a  #118 (line in Coconut source)
                b = _coconut_match_set_name_b  #118 (line in Coconut source)
                if {a, b} == {int, float}:  #118 (line in Coconut source)

                    return float  #118 (line in Coconut source)
                else:  #118 (line in Coconut source)
                    _coconut_match_check_2 = False  #118 (line in Coconut source)

        if not _coconut_match_check_2:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #119 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #119 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #119 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_21  #119 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_22  #119 (line in Coconut source)
                if not _coconut_match_kwargs:  #119 (line in Coconut source)
                    _coconut_match_check_2 = True  #119 (line in Coconut source)
            if _coconut_match_check_2:  #119 (line in Coconut source)
                a = _coconut_match_set_name_a  #119 (line in Coconut source)
                b = _coconut_match_set_name_b  #119 (line in Coconut source)
                if isListType(a) and isListType(b):  #119 (line in Coconut source)

                    return _coconut_tail_call_of(listOf)(_join_any(elementType(a), elementType(b)))  #120 (line in Coconut source)
                else:  #119 (line in Coconut source)
                    _coconut_match_check_2 = False  #119 (line in Coconut source)

        if not _coconut_match_check_2:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #121 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #121 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #121 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_23  #121 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_24  #121 (line in Coconut source)
                if not _coconut_match_kwargs:  #121 (line in Coconut source)
                    _coconut_match_check_2 = True  #121 (line in Coconut source)
            if _coconut_match_check_2:  #121 (line in Coconut source)
                a = _coconut_match_set_name_a  #121 (line in Coconut source)
                b = _coconut_match_set_name_b  #121 (line in Coconut source)
                if type_parts(a)[0] is type_parts(b)[0] is Either:  #121 (line in Coconut source)

                    return T.cast(T.Any, Either)[tuple(  #122 (line in Coconut source)
                        (_join_any(x, y) for x, y in zip(type_parts(a)[1], type_parts(b)[1])))]  #123 (line in Coconut source)
                else:  #121 (line in Coconut source)
                    _coconut_match_check_2 = False  #121 (line in Coconut source)

        if not _coconut_match_check_2:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #125 (line in Coconut source)
            if _coconut_match_args_len == 2:  #125 (line in Coconut source)
                if not _coconut_match_kwargs:  #125 (line in Coconut source)
                    _coconut_match_check_2 = True  #125 (line in Coconut source)
            if _coconut_match_check_2:  #125 (line in Coconut source)

                return T.Any  #125 (line in Coconut source)



        if _coconut_match_check_2 is False:  #113 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _join', _coconut_match_args, _coconut_match_kwargs)  #113 (line in Coconut source)




@_coconut_tco  #128 (line in Coconut source)
def _join_base(a: Type, b: Type, missing_a: bool, missing_b: bool) -> Type:  #128 (line in Coconut source)
    """The type in a Maybe, where nothing on its own has an unknown one."""  #129 (line in Coconut source)
    if a is T.Any and missing_a:  #130 (line in Coconut source)
        return b  #130 (line in Coconut source)
    if b is T.Any and missing_b:  #130 (line in Coconut source)
        return a  #130 (line in Coconut source)
    return _coconut_tail_call_of(_join)(a, b)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_join_base)  #128 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def _join_any(a: Type, b: Type) -> Type:  #133 (line in Coconut source)
    """The same, where Any stands for a type that isn't known yet."""  #134 (line in Coconut source)
    if a is T.Any:  #135 (line in Coconut source)
        return b  #135 (line in Coconut source)
    if b is T.Any:  #135 (line in Coconut source)
        return a  #135 (line in Coconut source)
    return _coconut_tail_call_of(_join)(a, b)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_join_any)  #133 (line in Coconut source)


if TYPE_CHECKING:  #138 (line in Coconut source)
    @_coconut_tco  #138 (line in Coconut source)
    def conform(tp: Type, x: T.Any) -> T.Any:  #138 (line in Coconut source)
        """An element as the type that its column has."""  #138 (line in Coconut source)

        _coconut_case_x_7 = x  #141 (line in Coconut source)
        if isNullable(tp):  #141 (line in Coconut source)
            return _conform_maybe(baseType(tp), _coconut_case_x_7)  #141 (line in Coconut source)
        _coconut_case_item_3 = x  #142 (line in Coconut source)
        if _coconut.bool():  #142 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, int)  #142 (line in Coconut source)
            _coconut_case_x_8 = _coconut_case_item_3  #142 (line in Coconut source)
            if not (_coconut.isinstance)(_coconut_case_x_8, bool):  #142 (line in Coconut source)
                return float(_coconut_case_x_8)  #142 (line in Coconut source)
        return x  #143 (line in Coconut source)


else:  #138 (line in Coconut source)
    @_coconut_tco  #138 (line in Coconut source)
    @_coconut_match_params('0 tp, x', {"tp": 'Type', "x": 'T.Any', "return": 'T.Any'})  #138 (line in Coconut source)
    def conform(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #138 (line in Coconut source)
        """An element as the type that its column has."""  #138 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #138 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #138 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #138 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #138 (line in Coconut source)
        if not _coconut_match_check_3:  #141 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #141 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #141 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #141 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #141 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_25  #141 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_26  #141 (line in Coconut source)
                if not _coconut_match_kwargs:  #141 (line in Coconut source)
                    _coconut_match_check_3 = True  #141 (line in Coconut source)
            if _coconut_match_check_3:  #141 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #141 (line in Coconut source)
                x = _coconut_match_set_name_x  #141 (line in Coconut source)
                if isNullable(tp):  #141 (line in Coconut source)

                    return _coconut_tail_call_of(_conform_maybe)(baseType(tp), x)  #141 (line in Coconut source)
                else:  #141 (line in Coconut source)
                    _coconut_match_check_3 = False  #141 (line in Coconut source)

        if not _coconut_match_check_3:  #142 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #142 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                if _coconut_match_args[0] == float:  #142 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #142 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_27, int):  #142 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_27  #142 (line in Coconut source)
                        if not _coconut_match_kwargs:  #142 (line in Coconut source)
                            _coconut_match_check_3 = True  #142 (line in Coconut source)
            if _coconut_match_check_3:  #142 (line in Coconut source)
                x = _coconut_match_set_name_x  #142 (line in Coconut source)
                if not (_coconut.isinstance)(x, bool):  #142 (line in Coconut source)

                    return float(x)  #142 (line in Coconut source)
                else:  #142 (line in Coconut source)
                    _coconut_match_check_3 = False  #142 (line in Coconut source)

        if not _coconut_match_check_3:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #143 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #143 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_28  #143 (line in Coconut source)
                if not _coconut_match_kwargs:  #143 (line in Coconut source)
                    _coconut_match_check_3 = True  #143 (line in Coconut source)
            if _coconut_match_check_3:  #143 (line in Coconut source)
                x = _coconut_match_set_name_x  #143 (line in Coconut source)

                return x  #143 (line in Coconut source)



        if _coconut_match_check_3 is False:  #138 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def conform', _coconut_match_args, _coconut_match_kwargs)  #138 (line in Coconut source)




if TYPE_CHECKING:  #146 (line in Coconut source)
    @_coconut_tco  #146 (line in Coconut source)
    def _conform_maybe(tp: Type, x: T.Any) -> Maybe[T.Any]:  #146 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #150 (line in Coconut source)
        if x is None:  #148 (line in Coconut source)
            return nothing  #148 (line in Coconut source)
        _coconut_case_item_4 = x  #149 (line in Coconut source)
        if _coconut.bool():  #149 (line in Coconut source)
            return nothing  #149 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #150 (line in Coconut source)
            _coconut_case_x_9 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #150 (line in Coconut source)
            return Just(conform(tp, _coconut_case_x_9))  #150 (line in Coconut source)
        return Just(conform(tp, x))  #151 (line in Coconut source)


else:  #146 (line in Coconut source)
    @_coconut_tco  #146 (line in Coconut source)
    @_coconut_match_params('0 tp, x', {"tp": 'Type', "x": 'T.Any', "return": 'Maybe[T.Any]'})  #146 (line in Coconut source)
    def _conform_maybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #146 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #146 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #146 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #146 (line in Coconut source)
        if not _coconut_match_check_4:  #148 (line in Coconut source)
            if _coconut_match_args_len == 2:  #148 (line in Coconut source)
                if _coconut_match_args[1] is None:  #148 (line in Coconut source)
                    if not _coconut_match_kwargs:  #148 (line in Coconut source)
                        _coconut_match_check_4 = True  #148 (line in Coconut source)
            if _coconut_match_check_4:  #148 (line in Coconut source)

                return nothing  #148 (line in Coconut source)

        if not _coconut_match_check_4:  #149 (line in Coconut source)
            if _coconut_match_args_len == 2:  #149 (line in Coconut source)
                if _coconut_match_args[1] == nothing:  #149 (line in Coconut source)
                    if not _coconut_match_kwargs:  #149 (line in Coconut source)
                        _coconut_match_check_4 = True  #149 (line in Coconut source)
            if _coconut_match_check_4:  #149 (line in Coconut source)

                return nothing  #149 (line in Coconut source)

        if not _coconut_match_check_4:  #150 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #150 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #150 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1]  #150 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #150 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, Just, 'Just', 1)  # type: _coconut_matched_fields  #150 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #150 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_30[0]  #150 (line in Coconut source)
                        if not _coconut_match_kwargs:  #150 (line in Coconut source)
                            _coconut_match_check_4 = True  #150 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #150 (line in Coconut source)
                        _coconut_match_check_4 = None  #150 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_29, Just, 'Just', 1, ())  #150 (line in Coconut source)
            if _coconut_match_check_4:  #150 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #150 (line in Coconut source)
                x = _coconut_match_set_name_x  #150 (line in Coconut source)

                return _coconut_tail_call_of(Just)(conform(tp, x))  #150 (line in Coconut source)

        if not _coconut_match_check_4:  #151 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #151 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #151 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_31  #151 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_32  #151 (line in Coconut source)
                if not _coconut_match_kwargs:  #151 (line in Coconut source)
                    _coconut_match_check_4 = True  #151 (line in Coconut source)
            if _coconut_match_check_4:  #151 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #151 (line in Coconut source)
                x = _coconut_match_set_name_x  #151 (line in Coconut source)

                return _coconut_tail_call_of(Just)(conform(tp, x))  #151 (line in Coconut source)



        if not _coconut_match_check_4:  #146 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _conform_maybe', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_1)  #146 (line in Coconut source)




def sameType(a: Type, b: Type) -> bool:  #154 (line in Coconut source)
    """Whether a column of the one type can be used as the other, where Any is unknown."""  #155 (line in Coconut source)
    return a == b or a is T.Any or b is T.Any or (  #156 (line in Coconut source)
        type_parts(a)[0] == type_parts(b)[0]  #157 (line in Coconut source)
        and len(type_parts(a)[1]) == len(type_parts(b)[1]) > 0  #158 (line in Coconut source)
        and all(  #159 (line in Coconut source)
            (sameType(x, y) for x, y in zip(type_parts(a)[1], type_parts(b)[1]))))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sameType)  #154 (line in Coconut source)


__all__ = [  #165 (line in Coconut source)
    "baseType",  #166 (line in Coconut source)
    "commonType",  #167 (line in Coconut source)
    "conform",  #168 (line in Coconut source)
    "elementType",  #169 (line in Coconut source)
    "isListType",  #170 (line in Coconut source)
    "isNullable",  #171 (line in Coconut source)
    "listOf",  #172 (line in Coconut source)
    "nullable",  #173 (line in Coconut source)
    "sameType",  #174 (line in Coconut source)
    "Type",  #175 (line in Coconut source)
    "typeName",  #176 (line in Coconut source)
    "typeOfValue"]  #177 (line in Coconut source)

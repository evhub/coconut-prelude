#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf1934daa

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Aeson/Diff.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Aeson.Diff: the difference between two JSON values, as a patch, and applying one (the
aeson-diff package).

    old = {"name": "Al", "tags": ["a", "b"]}
    new = {"name": "Al", "tags": ["b"]}
    encode(diff(old, new)) == b'[{"op":"remove","path":"/tags/0"}]'
    patch(diff(old, new), old) == Success(toJSON(new))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.show import show  #13 (line in Coconut source)
from prelude.Control.Monad import foldM  #14 (line in Coconut source)
from prelude.Data.Aeson import Array  #15 (line in Coconut source)
from prelude.Data.Aeson import Error  #15 (line in Coconut source)
from prelude.Data.Aeson import Null  #15 (line in Coconut source)
from prelude.Data.Aeson import Object  #15 (line in Coconut source)
from prelude.Data.Aeson import Result  #15 (line in Coconut source)
from prelude.Data.Aeson import Success  #15 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #15 (line in Coconut source)
from prelude.Data.Aeson import Value  #15 (line in Coconut source)
from prelude.Data.Aeson.Patch import Add  #18 (line in Coconut source)
from prelude.Data.Aeson.Patch import Cpy  #18 (line in Coconut source)
from prelude.Data.Aeson.Patch import modifyPointer  #18 (line in Coconut source)
from prelude.Data.Aeson.Patch import Mov  #18 (line in Coconut source)
from prelude.Data.Aeson.Patch import Operation  #18 (line in Coconut source)
from prelude.Data.Aeson.Patch import Patch  #18 (line in Coconut source)
from prelude.Data.Aeson.Patch import Rem  #18 (line in Coconut source)
from prelude.Data.Aeson.Patch import Rep  #18 (line in Coconut source)
from prelude.Data.Aeson.Patch import Tst  #18 (line in Coconut source)
from prelude.Data.Aeson.Pointer import AKey  #21 (line in Coconut source)
from prelude.Data.Aeson.Pointer import formatPointer  #21 (line in Coconut source)
from prelude.Data.Aeson.Pointer import get  #21 (line in Coconut source)
from prelude.Data.Aeson.Pointer import Key  #21 (line in Coconut source)
from prelude.Data.Aeson.Pointer import OKey  #21 (line in Coconut source)
from prelude.Data.Aeson.Pointer import Pointer  #21 (line in Coconut source)
from prelude.Data.Aeson.Pointer import pointerFailure  #21 (line in Coconut source)
from prelude.Data.Aeson.Pointer import toAesonKey  #21 (line in Coconut source)
from prelude.Data.Monoid import Sum  #24 (line in Coconut source)
from prelude.Data.Vector.Distance import leastChanges  #25 (line in Coconut source)
from prelude.Data.Vector.Distance import Params  #25 (line in Coconut source)


class Config(_coconut.NamedTuple("Config", [("configTstBeforeRem", 'bool')])):  #28 (line in Coconut source)
    """
    newtype Config = Config {configTstBeforeRem :: Bool}
    -- whether to test for each value that's removed first
    """  #32 (line in Coconut source)


    # Making patches:


    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('configTstBeforeRem',)  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        configTstBeforeRem: bool  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (configTstBeforeRem,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('configTstBeforeRem',))  #28 (line in Coconut source)

if TYPE_CHECKING:  #38 (line in Coconut source)
    def _size(value: Value) -> int:  #38 (line in Coconut source)
        """How many leaves a value has."""  #38 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #41 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #42 (line in Coconut source)
        if _coconut.isinstance(value, Object):  #41 (line in Coconut source)
            items = _coconut.data_fields_tuple(_coconut.fields_of(Object)(value))[0]  #41 (line in Coconut source)
            return sum(map(_size, items.values()))  #41 (line in Coconut source)
        if _coconut.isinstance(value, Array):  #42 (line in Coconut source)
            elems = _coconut.data_fields_tuple(_coconut.fields_of(Array)(value))[0]  #42 (line in Coconut source)
            return sum(map(_size, elems))  #42 (line in Coconut source)
        return 1  #43 (line in Coconut source)


else:  #38 (line in Coconut source)
    @_coconut_match_params('1 value', {"value": 'Value', "return": 'int'})  #38 (line in Coconut source)
    def _size(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #38 (line in Coconut source)
        """How many leaves a value has."""  #38 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #38 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #38 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #38 (line in Coconut source)
        if not _coconut_match_check_0:  #41 (line in Coconut source)
            if _coconut_match_args_len == 1:  #41 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #41 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object)):  #41 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Object, 'Object', 1)  # type: _coconut_matched_fields  #41 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #41 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_1[0]  #41 (line in Coconut source)
                        if not _coconut_match_kwargs:  #41 (line in Coconut source)
                            _coconut_match_check_0 = True  #41 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #41 (line in Coconut source)
                        _coconut_match_check_0 = None  #41 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Object, 'Object', 1, ())  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                items = _coconut_match_set_name_items  #41 (line in Coconut source)

                return sum(map(_size, items.values()))  #41 (line in Coconut source)

        if not _coconut_match_check_0:  #42 (line in Coconut source)
            if _coconut_match_args_len == 1:  #42 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #42 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array)):  #42 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Array, 'Array', 1)  # type: _coconut_matched_fields  #42 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #42 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_3[0]  #42 (line in Coconut source)
                        if not _coconut_match_kwargs:  #42 (line in Coconut source)
                            _coconut_match_check_0 = True  #42 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #42 (line in Coconut source)
                        _coconut_match_check_0 = None  #42 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Array, 'Array', 1, ())  #42 (line in Coconut source)
            if _coconut_match_check_0:  #42 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #42 (line in Coconut source)

                return sum(map(_size, elems))  #42 (line in Coconut source)

        if not _coconut_match_check_0:  #43 (line in Coconut source)
            if _coconut_match_args_len == 1:  #43 (line in Coconut source)
                if not _coconut_match_kwargs:  #43 (line in Coconut source)
                    _coconut_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)

                return 1  #43 (line in Coconut source)



        if not _coconut_match_check_0:  #38 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _size', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #38 (line in Coconut source)




@_coconut_tco  #46 (line in Coconut source)
def _cost(ops: T.List[Operation]) -> Sum[int]:  #46 (line in Coconut source)
    return _coconut_tail_call_of(Sum)(  #47 (line in Coconut source)
        sum(  #48 (line in Coconut source)
            (_size(op.changeValue) if (isinstance)(op, (Add, Rep, Tst)) else 1 for op in ops)))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cost)  #46 (line in Coconut source)


def _removal(conf: Config, key: Key, value: Value) -> T.List[Operation]:  #54 (line in Coconut source)
    _coconut_where_at_0 = Pointer([key,])  #56 (line in Coconut source)


    return [*([Tst(_coconut_where_at_0, value),] if conf.configTstBeforeRem else []), Rem(_coconut_where_at_0)]  #55 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_removal)  #54 (line in Coconut source)


def _within(key: Key, ops: T.List[Operation]) -> T.List[Operation]:  #59 (line in Coconut source)
    return [modifyPointer(Pointer([key,]).__mappend__, op) for op in ops]  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #59 (line in Coconut source)


def _offset(ops: T.List[Operation]) -> int:  #63 (line in Coconut source)
    """How far a change of one element moves the ones after it: not at all, if it's removed."""  #64 (line in Coconut source)
    return 0 if any(  #65 (line in Coconut source)
        ((isinstance)(op, Rem) and len(op.changePointer.pointerPath) == 1 for op in ops)  #66 (line in Coconut source)
        ) else 1  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_offset)  #63 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def _array_params(conf: Config) -> Params[Value, T.List[Operation], Sum[int]]:  #70 (line in Coconut source)
    return _coconut_tail_call_of(Params)(  #71 (line in Coconut source)
        equivalent=(_coconut.operator.eq),  #72 (line in Coconut source)
        delete=lambda i, x: _removal(conf, AKey(i), x),  #73 (line in Coconut source)
        insert=lambda i, x: [Add(Pointer([AKey(i),]), x),],  #74 (line in Coconut source)
        substitute=lambda i, x, y: _within(AKey(i), _changes(conf, x, y)),  #75 (line in Coconut source)
        cost=_cost,  #76 (line in Coconut source)
        positionOffset=_offset)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_array_params)  #70 (line in Coconut source)


if TYPE_CHECKING:  #81 (line in Coconut source)
    def _changes(conf: Config, old: Value, new: Value) -> T.List[Operation]:  #81 (line in Coconut source)
        """The operations that turn one value into another."""  #81 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
        if old == new:  #84 (line in Coconut source)
            return []  #84 (line in Coconut source)
        if _coconut.isinstance(old, Array) and _coconut.isinstance(new, Array):  #85 (line in Coconut source)
            _coconut_case_old_0 = _coconut.data_fields_tuple(_coconut.fields_of(Array)(old))[0]  #85 (line in Coconut source)
            _coconut_case_new_0 = _coconut.data_fields_tuple(_coconut.fields_of(Array)(new))[0]  #85 (line in Coconut source)
            return [op for ops in leastChanges(_array_params(conf), _coconut_case_old_0, _coconut_case_new_0)[1] for op in ops]  #86 (line in Coconut source)
        if _coconut.isinstance(old, Object) and _coconut.isinstance(new, Object):  #87 (line in Coconut source)
            _coconut_case_old_1 = _coconut.data_fields_tuple(_coconut.fields_of(Object)(old))[0]  #87 (line in Coconut source)
            _coconut_case_new_1 = _coconut.data_fields_tuple(_coconut.fields_of(Object)(new))[0]  #87 (line in Coconut source)
            return [*(  #88 (line in Coconut source)
                    op  #90 (line in Coconut source)
                    for k, x in _coconut_case_old_1.items()  #91 (line in Coconut source)
                    if k not in  #92 (line in Coconut source)
                    _coconut_case_new_1 for op in _removal(conf, OKey(k), x)),  #93 (line in Coconut source)
                *(Add(Pointer([OKey(k),]), x) for k, x in _coconut_case_new_1.items() if k not in _coconut_case_old_1), *(  #95 (line in Coconut source)
                    op  #97 (line in Coconut source)
                    for k, x in _coconut_case_old_1.items() if k in  #98 (line in Coconut source)
                    _coconut_case_new_1 for op in _within(OKey(k), _changes(conf, x, _coconut_case_new_1[k])))]  #99 (line in Coconut source)
        _coconut_case_new_2 = _coconut_sentinel  #102 (line in Coconut source)
        return [Rep(Pointer([]), _coconut_case_new_2),]  #102 (line in Coconut source)


else:  #81 (line in Coconut source)
    @_coconut_match_params('0 conf, old, new', {"conf": 'Config', "old": 'Value', "new": 'Value', "return": 'T.List[Operation]'})  #81 (line in Coconut source)
    def _changes(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #81 (line in Coconut source)
        """The operations that turn one value into another."""  #81 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #81 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #81 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #81 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #81 (line in Coconut source)
        if not _coconut_match_check_1:  #84 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #84 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("old" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("new" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("old")  #84 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("new")  #84 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_temp_4  #84 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_match_temp_5  #84 (line in Coconut source)
                if not _coconut_match_kwargs:  #84 (line in Coconut source)
                    _coconut_match_check_1 = True  #84 (line in Coconut source)
            if _coconut_match_check_1:  #84 (line in Coconut source)
                old = _coconut_match_set_name_old  #84 (line in Coconut source)
                new = _coconut_match_set_name_new  #84 (line in Coconut source)
                if old == new:  #84 (line in Coconut source)

                    return []  #84 (line in Coconut source)
                else:  #84 (line in Coconut source)
                    _coconut_match_check_1 = False  #84 (line in Coconut source)

        if not _coconut_match_check_1:  #85 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #85 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("conf" not in _coconut_match_kwargs):  #85 (line in Coconut source)
                _coconut_match_set_name_conf = _coconut_match_args[0]  #85 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #85 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2]  #85 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_6, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array))) and (_coconut.isinstance(_coconut_match_temp_7, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array))):  #85 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, Array, 'Array', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, Array, 'Array', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
                    if (_coconut_match_temp_8 is not None) and (_coconut_match_temp_9 is not None):  #85 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_8[0]  #85 (line in Coconut source)
                        _coconut_match_set_name_new = _coconut_match_temp_9[0]  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_1 = True  #85 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #85 (line in Coconut source)
                        _coconut_match_check_1 = None  #85 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, Array, 'Array', 1, ())  #85 (line in Coconut source)
            if _coconut_match_check_1:  #85 (line in Coconut source)
                conf = _coconut_match_set_name_conf  #85 (line in Coconut source)
                old = _coconut_match_set_name_old  #85 (line in Coconut source)
                new = _coconut_match_set_name_new  #85 (line in Coconut source)

                return [op for ops in leastChanges(_array_params(conf), old, new)[1] for op in ops]  #86 (line in Coconut source)

        if not _coconut_match_check_1:  #87 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #87 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("conf" not in _coconut_match_kwargs):  #87 (line in Coconut source)
                _coconut_match_set_name_conf = _coconut_match_args[0]  #87 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #87 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2]  #87 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_10, Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object))) and (_coconut.isinstance(_coconut_match_temp_11, Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object))):  #87 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_10, Object, 'Object', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_11, Object, 'Object', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                    if (_coconut_match_temp_12 is not None) and (_coconut_match_temp_13 is not None):  #87 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_12[0]  #87 (line in Coconut source)
                        _coconut_match_set_name_new = _coconut_match_temp_13[0]  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_1 = True  #87 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #87 (line in Coconut source)
                        _coconut_match_check_1 = None  #87 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_10, Object, 'Object', 1, ())  #87 (line in Coconut source)
            if _coconut_match_check_1:  #87 (line in Coconut source)
                conf = _coconut_match_set_name_conf  #87 (line in Coconut source)
                old = _coconut_match_set_name_old  #87 (line in Coconut source)
                new = _coconut_match_set_name_new  #87 (line in Coconut source)

                return [*(op  #90 (line in Coconut source)
                        for k, x in old.items()  #91 (line in Coconut source)
                        if k not in new  #92 (line in Coconut source)
                        for op in _removal(conf, OKey(k), x)),  #93 (line in Coconut source)
                    *(Add(Pointer([OKey(k),]), x) for k, x in new.items() if k not in old), *(  #95 (line in Coconut source)
                        op  #97 (line in Coconut source)
                        for k, x in old.items() if k in new  #98 (line in Coconut source)
                        for op in _within(OKey(k), _changes(conf, x, new[k])))]  #99 (line in Coconut source)

        if not _coconut_match_check_1:  #102 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #102 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("new" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("new")  #102 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_match_temp_14  #102 (line in Coconut source)
                if not _coconut_match_kwargs:  #102 (line in Coconut source)
                    _coconut_match_check_1 = True  #102 (line in Coconut source)
            if _coconut_match_check_1:  #102 (line in Coconut source)
                new = _coconut_match_set_name_new  #102 (line in Coconut source)

                return [Rep(Pointer([]), new),]  #102 (line in Coconut source)



        if not _coconut_match_check_1:  #81 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _changes', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #81 (line in Coconut source)




@_coconut_tco  #105 (line in Coconut source)
def diff_(conf: Config, old: T.Any, new: T.Any) -> Patch:  #105 (line in Coconut source)
    """
    diff' :: Config -> Value -> Value -> Patch
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(Patch)(_changes(conf, toJSON(old), toJSON(new)))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diff_)  #105 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def diff(old: T.Any, new: T.Any) -> Patch:  #112 (line in Coconut source)
    """
    diff :: Value -> Value -> Patch
    -- (of two Values, or of anything that toJSON makes into one)
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(diff_)(Config(configTstBeforeRem=False), old, new)  #117 (line in Coconut source)


# Applying them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diff)  #112 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def patch(changes: Patch, value: T.Any) -> Result[Value]:  #123 (line in Coconut source)
    """
    patch :: Patch -> Value -> Result Value
    """  #126 (line in Coconut source)
    if changes.patchOperations:  #129 (line in Coconut source)
        return _coconut_tail_call_of(foldM)(flip(applyOperation), toJSON(value), changes.patchOperations)  #128 (line in Coconut source)
    return _coconut_tail_call_of(Success)(toJSON(value))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(patch)  #123 (line in Coconut source)


if TYPE_CHECKING:  #134 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    def applyOperation(op: Operation, value: Value) -> Result[Value]:  #134 (line in Coconut source)
        """
    applyOperation :: Operation -> Value -> Result Value
    """  #134 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #134 (line in Coconut source)
            if _coconut.isinstance(op, _coconut.unhandled_data_type(Add, 2)[0] or Add) or _coconut.isinstance(op, _coconut.unhandled_data_type(Rem, 1)[0] or Rem) or _coconut.isinstance(op, _coconut.unhandled_data_type(Rep, 2)[0] or Rep) or _coconut.isinstance(op, _coconut.unhandled_data_type(Cpy, 2)[0] or Cpy) or _coconut.isinstance(op, _coconut.unhandled_data_type(Mov, 2)[0] or Mov) or _coconut.isinstance(op, _coconut.unhandled_data_type(Tst, 2)[0] or Tst):  #134 (line in Coconut source)
                pass  #134 (line in Coconut source)
            else:  #134 (line in Coconut source)
                _coconut.match_must_be_total(op)  #134 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Add, 'Add', 2)  # type: _coconut_matched_fields  #139 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Rem, 'Rem', 1)  # type: _coconut_matched_fields  #140 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Rep, 'Rep', 2)  # type: _coconut_matched_fields  #141 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Cpy, 'Cpy', 2)  # type: _coconut_matched_fields  #142 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Mov, 'Mov', 2)  # type: _coconut_matched_fields  #143 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Tst, 'Tst', 2)  # type: _coconut_matched_fields  #145 (line in Coconut source)
        if _coconut.isinstance(op, Add):  #139 (line in Coconut source)
            _coconut_case_at_0 = _coconut.data_fields_tuple(_coconut.fields_of(Add)(op))[0]  #139 (line in Coconut source)
            _coconut_case_new_3 = _coconut.data_fields_tuple(_coconut.fields_of(Add)(op))[1]  #139 (line in Coconut source)
            return _add(_coconut_case_at_0, _coconut_case_new_3, value)  #139 (line in Coconut source)
        if _coconut.isinstance(op, Rem):  #140 (line in Coconut source)
            _coconut_case_at_1 = _coconut.data_fields_tuple(_coconut.fields_of(Rem)(op))[0]  #140 (line in Coconut source)
            return _remove(_coconut_case_at_1, value)  #140 (line in Coconut source)
        if _coconut.isinstance(op, Rep):  #141 (line in Coconut source)
            _coconut_case_at_2 = _coconut.data_fields_tuple(_coconut.fields_of(Rep)(op))[0]  #141 (line in Coconut source)
            _coconut_case_new_4 = _coconut.data_fields_tuple(_coconut.fields_of(Rep)(op))[1]  #141 (line in Coconut source)
            return _remove(_coconut_case_at_2, value).__bind__(_coconut_partial(_add, _coconut_case_at_2, _coconut_case_new_4))  #141 (line in Coconut source)
        if _coconut.isinstance(op, Cpy):  #142 (line in Coconut source)
            _coconut_case_at_3 = _coconut.data_fields_tuple(_coconut.fields_of(Cpy)(op))[0]  #142 (line in Coconut source)
            _coconut_case_start_0 = _coconut.data_fields_tuple(_coconut.fields_of(Cpy)(op))[1]  #142 (line in Coconut source)
            return get(_coconut_case_start_0, value).__bind__(_coconut_complex_partial(_add, {0: _coconut_case_at_3, 2: value}, 3, ()))  #142 (line in Coconut source)
        if _coconut.isinstance(op, Mov):  #143 (line in Coconut source)
            _coconut_case_at_4 = _coconut.data_fields_tuple(_coconut.fields_of(Mov)(op))[0]  #143 (line in Coconut source)
            _coconut_case_start_1 = _coconut.data_fields_tuple(_coconut.fields_of(Mov)(op))[1]  #143 (line in Coconut source)
            return get(_coconut_case_start_1, value).__bind__(lambda x: _remove(_coconut_case_start_1, value).__bind__(_coconut_partial(_add, _coconut_case_at_4, x)))  #144 (line in Coconut source)
        if _coconut.isinstance(op, Tst):  #145 (line in Coconut source)
            _coconut_case_at_5 = _coconut.data_fields_tuple(_coconut.fields_of(Tst)(op))[0]  #145 (line in Coconut source)
            expected = _coconut.data_fields_tuple(_coconut.fields_of(Tst)(op))[1]  #145 (line in Coconut source)
            return get(_coconut_case_at_5, value).__bind__(  #146 (line in Coconut source)
                lambda found: Success(value) if found == expected else (  #147 (line in Coconut source)
                    Error(f'Element at "{formatPointer(_coconut_case_at_5)}" fails test.')))  #148 (line in Coconut source)


        raise _coconut.NotImplementedError  #134 (line in Coconut source)
else:  #134 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    @_coconut_match_params('1 op, value', {"op": 'Operation', "value": 'Value', "return": 'Result[Value]'})  #134 (line in Coconut source)
    def applyOperation(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #134 (line in Coconut source)
        """
    applyOperation :: Operation -> Value -> Result Value
    """  #134 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #134 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #134 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #134 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #134 (line in Coconut source)
        if not _coconut_match_check_2:  #139 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #139 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #139 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #139 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #139 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Add if TYPE_CHECKING or _coconut_type(Add) is _coconut_type else _coconut_checkable(Add)):  #139 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_15, Add, 'Add', 2)  # type: _coconut_matched_fields  #139 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_16  #139 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #139 (line in Coconut source)
                        _coconut_match_set_name_at = _coconut_match_temp_17[0]  #139 (line in Coconut source)
                        _coconut_match_set_name_new = _coconut_match_temp_17[1]  #139 (line in Coconut source)
                        if not _coconut_match_kwargs:  #139 (line in Coconut source)
                            _coconut_match_check_2 = True  #139 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #139 (line in Coconut source)
                        _coconut_match_check_2 = None  #139 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_15, Add, 'Add', 2, ())  #139 (line in Coconut source)
            if _coconut_match_check_2:  #139 (line in Coconut source)
                at = _coconut_match_set_name_at  #139 (line in Coconut source)
                new = _coconut_match_set_name_new  #139 (line in Coconut source)
                value = _coconut_match_set_name_value  #139 (line in Coconut source)

                return _coconut_tail_call_of(_add)(at, new, value)  #139 (line in Coconut source)

        if not _coconut_match_check_2:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #140 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #140 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #140 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Rem if TYPE_CHECKING or _coconut_type(Rem) is _coconut_type else _coconut_checkable(Rem)):  #140 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, Rem, 'Rem', 1)  # type: _coconut_matched_fields  #140 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_19  #140 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #140 (line in Coconut source)
                        _coconut_match_set_name_at = _coconut_match_temp_20[0]  #140 (line in Coconut source)
                        if not _coconut_match_kwargs:  #140 (line in Coconut source)
                            _coconut_match_check_2 = True  #140 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #140 (line in Coconut source)
                        _coconut_match_check_2 = None  #140 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_18, Rem, 'Rem', 1, ())  #140 (line in Coconut source)
            if _coconut_match_check_2:  #140 (line in Coconut source)
                at = _coconut_match_set_name_at  #140 (line in Coconut source)
                value = _coconut_match_set_name_value  #140 (line in Coconut source)

                return _coconut_tail_call_of(_remove)(at, value)  #140 (line in Coconut source)

        if not _coconut_match_check_2:  #141 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #141 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #141 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #141 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #141 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Rep if TYPE_CHECKING or _coconut_type(Rep) is _coconut_type else _coconut_checkable(Rep)):  #141 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, Rep, 'Rep', 2)  # type: _coconut_matched_fields  #141 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_22  #141 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #141 (line in Coconut source)
                        _coconut_match_set_name_at = _coconut_match_temp_23[0]  #141 (line in Coconut source)
                        _coconut_match_set_name_new = _coconut_match_temp_23[1]  #141 (line in Coconut source)
                        if not _coconut_match_kwargs:  #141 (line in Coconut source)
                            _coconut_match_check_2 = True  #141 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #141 (line in Coconut source)
                        _coconut_match_check_2 = None  #141 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_21, Rep, 'Rep', 2, ())  #141 (line in Coconut source)
            if _coconut_match_check_2:  #141 (line in Coconut source)
                at = _coconut_match_set_name_at  #141 (line in Coconut source)
                new = _coconut_match_set_name_new  #141 (line in Coconut source)
                value = _coconut_match_set_name_value  #141 (line in Coconut source)

                return _coconut_tail_call_of(_remove(at, value).__bind__)(_coconut_partial(_add, at, new))  #141 (line in Coconut source)

        if not _coconut_match_check_2:  #142 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #142 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #142 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #142 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Cpy if TYPE_CHECKING or _coconut_type(Cpy) is _coconut_type else _coconut_checkable(Cpy)):  #142 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_24, Cpy, 'Cpy', 2)  # type: _coconut_matched_fields  #142 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_25  #142 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #142 (line in Coconut source)
                        _coconut_match_set_name_at = _coconut_match_temp_26[0]  #142 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_26[1]  #142 (line in Coconut source)
                        if not _coconut_match_kwargs:  #142 (line in Coconut source)
                            _coconut_match_check_2 = True  #142 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #142 (line in Coconut source)
                        _coconut_match_check_2 = None  #142 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_24, Cpy, 'Cpy', 2, ())  #142 (line in Coconut source)
            if _coconut_match_check_2:  #142 (line in Coconut source)
                at = _coconut_match_set_name_at  #142 (line in Coconut source)
                start = _coconut_match_set_name_start  #142 (line in Coconut source)
                value = _coconut_match_set_name_value  #142 (line in Coconut source)

                return _coconut_tail_call_of(get(start, value).__bind__)(_coconut_complex_partial(_add, {0: at, 2: value}, 3, ()))  #142 (line in Coconut source)

        if not _coconut_match_check_2:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #143 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #143 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #143 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Mov if TYPE_CHECKING or _coconut_type(Mov) is _coconut_type else _coconut_checkable(Mov)):  #143 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_27, Mov, 'Mov', 2)  # type: _coconut_matched_fields  #143 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_28  #143 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #143 (line in Coconut source)
                        _coconut_match_set_name_at = _coconut_match_temp_29[0]  #143 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_29[1]  #143 (line in Coconut source)
                        if not _coconut_match_kwargs:  #143 (line in Coconut source)
                            _coconut_match_check_2 = True  #143 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #143 (line in Coconut source)
                        _coconut_match_check_2 = None  #143 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_27, Mov, 'Mov', 2, ())  #143 (line in Coconut source)
            if _coconut_match_check_2:  #143 (line in Coconut source)
                at = _coconut_match_set_name_at  #143 (line in Coconut source)
                start = _coconut_match_set_name_start  #143 (line in Coconut source)
                value = _coconut_match_set_name_value  #143 (line in Coconut source)

                return _coconut_tail_call_of(get(start, value).__bind__)(lambda x: _remove(start, value).__bind__(_coconut_partial(_add, at, x)))  #144 (line in Coconut source)

        if not _coconut_match_check_2:  #145 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #145 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #145 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #145 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #145 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Tst if TYPE_CHECKING or _coconut_type(Tst) is _coconut_type else _coconut_checkable(Tst)):  #145 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_30, Tst, 'Tst', 2)  # type: _coconut_matched_fields  #145 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_31  #145 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #145 (line in Coconut source)
                        _coconut_match_set_name_at = _coconut_match_temp_32[0]  #145 (line in Coconut source)
                        _coconut_match_set_name_expected = _coconut_match_temp_32[1]  #145 (line in Coconut source)
                        if not _coconut_match_kwargs:  #145 (line in Coconut source)
                            _coconut_match_check_2 = True  #145 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #145 (line in Coconut source)
                        _coconut_match_check_2 = None  #145 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_30, Tst, 'Tst', 2, ())  #145 (line in Coconut source)
            if _coconut_match_check_2:  #145 (line in Coconut source)
                at = _coconut_match_set_name_at  #145 (line in Coconut source)
                expected = _coconut_match_set_name_expected  #145 (line in Coconut source)
                value = _coconut_match_set_name_value  #145 (line in Coconut source)

                return _coconut_tail_call_of(get(at, value).__bind__)(  #146 (line in Coconut source)
                    lambda found: Success(value) if found == expected else (  #147 (line in Coconut source)
                        Error(f'Element at "{formatPointer(at)}" fails test.')))  #148 (line in Coconut source)



        if not _coconut_match_check_2:  #134 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def applyOperation', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #134 (line in Coconut source)




@_coconut_tco  #153 (line in Coconut source)
def _add(at: Pointer, new: Value, value: Value) -> Result[Value]:  #153 (line in Coconut source)
    if at.pointerPath:  #154 (line in Coconut source)
        return _coconut_tail_call_of(_edit)(at, ("insert", "insert"), _coconut_partial(_inserted, new), at.pointerPath, value)  #154 (line in Coconut source)
    return _coconut_tail_call_of(Success)(new)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add)  #153 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def _remove(at: Pointer, value: Value) -> Result[Value]:  #159 (line in Coconut source)
    if at.pointerPath:  #160 (line in Coconut source)
        return _coconut_tail_call_of(_edit)(at, ("traverse", "delete"), _coconut_partial(_removed, at), at.pointerPath, value)  #160 (line in Coconut source)
    return _coconut_tail_call_of(Success)(Null())  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_remove)  #159 (line in Coconut source)


if TYPE_CHECKING:  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    def _place(key: Key, value: Value) -> _coconut.typing.Optional[(_coconut.typing.Union[int, str])]:  #165 (line in Coconut source)
        """Where a key is in an array or an object, or None if it's for the other of them."""  #165 (line in Coconut source)

        _coconut_case_fields_10 = _coconut_match_fields(None, AKey, 'AKey', 1)  # type: _coconut_matched_fields  #168 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #168 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, OKey, 'OKey', 1)  # type: _coconut_matched_fields  #169 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #169 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #170 (line in Coconut source)
        if _coconut.isinstance(key, AKey) and _coconut.isinstance(value, Array):  #168 (line in Coconut source)
            i = _coconut.data_fields_tuple(_coconut.fields_of(AKey)(key))[0]  #168 (line in Coconut source)
            return i  #168 (line in Coconut source)
        if _coconut.isinstance(key, OKey) and _coconut.isinstance(value, Array) and _coconut.bool():  #169 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(OKey)(key))[0]  #169 (line in Coconut source)
            assert _coconut_case_item_0 == "-"  #169 (line in Coconut source)
            elems = _coconut.data_fields_tuple(_coconut.fields_of(Array)(value))[0]  #169 (line in Coconut source)
            return len(elems)  #169 (line in Coconut source)
        if _coconut.isinstance(value, Object):  #170 (line in Coconut source)
            _coconut_case_key_0 = _coconut_sentinel  #170 (line in Coconut source)
            return toAesonKey(_coconut_case_key_0)  #170 (line in Coconut source)
        return None  #171 (line in Coconut source)


else:  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    @_coconut_match_params('2 key, value', {"key": 'Key', "value": 'Value', "return": '_coconut.typing.Optional[(_coconut.typing.Union[int, str])]'})  #165 (line in Coconut source)
    def _place(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #165 (line in Coconut source)
        """Where a key is in an array or an object, or None if it's for the other of them."""  #165 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #165 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #165 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #165 (line in Coconut source)
        if not TYPE_CHECKING:  #165 (line in Coconut source)
            _coconut_match_temp_33 = _coconut_sentinel  #165 (line in Coconut source)
        if not _coconut_match_check_3:  #168 (line in Coconut source)
            if _coconut_match_args_len == 2:  #168 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #168 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1]  #168 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_34, AKey if TYPE_CHECKING or _coconut_type(AKey) is _coconut_type else _coconut_checkable(AKey))) and (_coconut.isinstance(_coconut_match_temp_35, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array))):  #168 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_34, AKey, 'AKey', 1)  # type: _coconut_matched_fields  #168 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_35, Array, 'Array', 1)  # type: _coconut_matched_fields  #168 (line in Coconut source)
                    if (_coconut_match_temp_36 is not None) and (_coconut_match_temp_33 is not None):  #168 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_36[0]  #168 (line in Coconut source)
                        if not _coconut_match_kwargs:  #168 (line in Coconut source)
                            _coconut_match_check_3 = True  #168 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #168 (line in Coconut source)
                        _coconut_match_check_3 = None  #168 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_34, AKey, 'AKey', 1, ())  #168 (line in Coconut source)
            if _coconut_match_check_3:  #168 (line in Coconut source)
                i = _coconut_match_set_name_i  #168 (line in Coconut source)

                return i  #168 (line in Coconut source)

        if not _coconut_match_check_3:  #169 (line in Coconut source)
            if _coconut_match_args_len == 2:  #169 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #169 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1]  #169 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_37, OKey if TYPE_CHECKING or _coconut_type(OKey) is _coconut_type else _coconut_checkable(OKey))) and ((not TYPE_CHECKING and _coconut_match_temp_33 is _coconut_match_temp_38 or _coconut.isinstance(_coconut_match_temp_38, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array)))):  #169 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_37, OKey, 'OKey', 1)  # type: _coconut_matched_fields  #169 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_38, Array, 'Array', 1) if TYPE_CHECKING or _coconut_match_temp_33 is not _coconut_match_temp_38 else _coconut_match_temp_38  # type: _coconut_matched_fields  #169 (line in Coconut source)
                    if (_coconut_match_temp_39 is not None) and (_coconut_match_temp_39[0] == "-") and (_coconut_match_temp_40 is not None):  #169 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_40[0]  #169 (line in Coconut source)
                        if not _coconut_match_kwargs:  #169 (line in Coconut source)
                            _coconut_match_check_3 = True  #169 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_39 is None:  #169 (line in Coconut source)
                        _coconut_match_check_3 = None  #169 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_37, OKey, 'OKey', 1, ())  #169 (line in Coconut source)
            if _coconut_match_check_3:  #169 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #169 (line in Coconut source)

                return len(elems)  #169 (line in Coconut source)

        if not _coconut_match_check_3:  #170 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("key" not in _coconut_match_kwargs):  #170 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #170 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1]  #170 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object)):  #170 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, Object, 'Object', 1)  # type: _coconut_matched_fields  #170 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #170 (line in Coconut source)
                        if not _coconut_match_kwargs:  #170 (line in Coconut source)
                            _coconut_match_check_3 = True  #170 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_42 is None:  #170 (line in Coconut source)
                        _coconut_match_check_3 = None  #170 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_41, Object, 'Object', 1, ())  #170 (line in Coconut source)
            if _coconut_match_check_3:  #170 (line in Coconut source)
                key = _coconut_match_set_name_key  #170 (line in Coconut source)

                return _coconut_tail_call_of(toAesonKey)(key)  #170 (line in Coconut source)

        if not _coconut_match_check_3:  #171 (line in Coconut source)
            if _coconut_match_args_len == 2:  #171 (line in Coconut source)
                if not _coconut_match_kwargs:  #171 (line in Coconut source)
                    _coconut_match_check_3 = True  #171 (line in Coconut source)
            if _coconut_match_check_3:  #171 (line in Coconut source)

                return None  #171 (line in Coconut source)



        if not _coconut_match_check_3:  #165 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _place', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #165 (line in Coconut source)




@_coconut_tco  #174 (line in Coconut source)
def _edit(  #174 (line in Coconut source)
    whole: Pointer,  #175 (line in Coconut source)
    verbs: (_coconut.typing.Tuple[str, str]),  #176 (line in Coconut source)
    finish: _coconut.typing.Callable[[T.Any, Value], Result[Value]],  #177 (line in Coconut source)
    path: T.List[Key],  #178 (line in Coconut source)
    value: Value  #179 (line in Coconut source)
    ) -> Result[Value]:  #180 (line in Coconut source)
    """
    A value whose part at a path was changed by finish, which gets the last key's place and
    the value that it's a place in.
    """  #184 (line in Coconut source)
    place: T.Any = _place(path[0], value)  #185 (line in Coconut source)
    if place is None:  #186 (line in Coconut source)
        return _coconut_tail_call_of(pointerFailure)(Pointer(path), value)  #187 (line in Coconut source)
    if len(path) == 1:  #188 (line in Coconut source)
        return _coconut_tail_call_of(finish)(place, value)  #189 (line in Coconut source)
    child = _child(place, value)  #190 (line in Coconut source)
    if child is None:  #191 (line in Coconut source)
        return _coconut_tail_call_of(_cannot)(verbs[0], value, place, whole)  #192 (line in Coconut source)
    return _coconut_tail_call_of(_edit(whole, verbs, finish, path[1:], child).__fmap__)(_coconut_complex_partial(  #193 (line in Coconut source)
        _replaced, {0: place, 2: value}, 3, ()))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_edit)  #174 (line in Coconut source)


if TYPE_CHECKING:  #198 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    def _child(place: T.Any, value: Value) -> _coconut.typing.Optional[Value]:  #198 (line in Coconut source)

        _coconut_case_fields_15 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #200 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #201 (line in Coconut source)
        if _coconut.isinstance(value, Array):  #200 (line in Coconut source)
            elems = _coconut.data_fields_tuple(_coconut.fields_of(Array)(value))[0]  #200 (line in Coconut source)
            i = place  #200 (line in Coconut source)
            return elems[i] if i < len(elems) else None  #200 (line in Coconut source)
        if _coconut.isinstance(value, Object):  #201 (line in Coconut source)
            items = _coconut.data_fields_tuple(_coconut.fields_of(Object)(value))[0]  #201 (line in Coconut source)
            k = place  #201 (line in Coconut source)
            return items.get(k)  #201 (line in Coconut source)
        return None  #202 (line in Coconut source)


else:  #198 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    @_coconut_match_params('2 place, value', {"place": 'T.Any', "value": 'Value', "return": '_coconut.typing.Optional[Value]'})  #198 (line in Coconut source)
    def _child(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #198 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #198 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #198 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #198 (line in Coconut source)
        if not _coconut_match_check_4:  #200 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("i" not in _coconut_match_kwargs):  #200 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_args[0]  #200 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1]  #200 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array)):  #200 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, Array, 'Array', 1)  # type: _coconut_matched_fields  #200 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #200 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_44[0]  #200 (line in Coconut source)
                        if not _coconut_match_kwargs:  #200 (line in Coconut source)
                            _coconut_match_check_4 = True  #200 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_44 is None:  #200 (line in Coconut source)
                        _coconut_match_check_4 = None  #200 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_43, Array, 'Array', 1, ())  #200 (line in Coconut source)
            if _coconut_match_check_4:  #200 (line in Coconut source)
                i = _coconut_match_set_name_i  #200 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #200 (line in Coconut source)

                return elems[i] if i < len(elems) else None  #200 (line in Coconut source)

        if not _coconut_match_check_4:  #201 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("k" not in _coconut_match_kwargs):  #201 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[0]  #201 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1]  #201 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object)):  #201 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, Object, 'Object', 1)  # type: _coconut_matched_fields  #201 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #201 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_46[0]  #201 (line in Coconut source)
                        if not _coconut_match_kwargs:  #201 (line in Coconut source)
                            _coconut_match_check_4 = True  #201 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_46 is None:  #201 (line in Coconut source)
                        _coconut_match_check_4 = None  #201 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_45, Object, 'Object', 1, ())  #201 (line in Coconut source)
            if _coconut_match_check_4:  #201 (line in Coconut source)
                k = _coconut_match_set_name_k  #201 (line in Coconut source)
                items = _coconut_match_set_name_items  #201 (line in Coconut source)

                return _coconut_tail_call_of(items.get)(k)  #201 (line in Coconut source)

        if not _coconut_match_check_4:  #202 (line in Coconut source)
            if _coconut_match_args_len == 2:  #202 (line in Coconut source)
                if not _coconut_match_kwargs:  #202 (line in Coconut source)
                    _coconut_match_check_4 = True  #202 (line in Coconut source)
            if _coconut_match_check_4:  #202 (line in Coconut source)

                return None  #202 (line in Coconut source)



        if not _coconut_match_check_4:  #198 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _child', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #198 (line in Coconut source)




if TYPE_CHECKING:  #205 (line in Coconut source)
    @_coconut_tco  #205 (line in Coconut source)
    def _replaced(place: T.Any, new: Value, value: Value) -> Value:  #205 (line in Coconut source)

        _coconut_case_fields_17 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #207 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #208 (line in Coconut source)
        if _coconut.isinstance(value, Array):  #207 (line in Coconut source)
            elems = _coconut.data_fields_tuple(_coconut.fields_of(Array)(value))[0]  #207 (line in Coconut source)
            i = place  #207 (line in Coconut source)
            return Array((*elems[:i], new, *elems[i + 1:]))  #207 (line in Coconut source)
        if _coconut.isinstance(value, Object):  #208 (line in Coconut source)
            items = _coconut.data_fields_tuple(_coconut.fields_of(Object)(value))[0]  #208 (line in Coconut source)
            k = place  #208 (line in Coconut source)
            return Object(frozendict({**items, k: new}))  #208 (line in Coconut source)
        return value  #209 (line in Coconut source)


else:  #205 (line in Coconut source)
    @_coconut_tco  #205 (line in Coconut source)
    @_coconut_match_params('1 place, new, value', {"place": 'T.Any', "new": 'Value', "value": 'Value', "return": 'Value'})  #205 (line in Coconut source)
    def _replaced(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #205 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #205 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #205 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #205 (line in Coconut source)
        if not _coconut_match_check_5:  #207 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("i" not in _coconut_match_kwargs) and ("new" not in _coconut_match_kwargs):  #207 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_args[0]  #207 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_match_args[1]  #207 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2]  #207 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array)):  #207 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_47, Array, 'Array', 1)  # type: _coconut_matched_fields  #207 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #207 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_48[0]  #207 (line in Coconut source)
                        if not _coconut_match_kwargs:  #207 (line in Coconut source)
                            _coconut_match_check_5 = True  #207 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_48 is None:  #207 (line in Coconut source)
                        _coconut_match_check_5 = None  #207 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_47, Array, 'Array', 1, ())  #207 (line in Coconut source)
            if _coconut_match_check_5:  #207 (line in Coconut source)
                i = _coconut_match_set_name_i  #207 (line in Coconut source)
                new = _coconut_match_set_name_new  #207 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #207 (line in Coconut source)

                return _coconut_tail_call_of(Array)((*elems[:i], new, *elems[i + 1:]))  #207 (line in Coconut source)

        if not _coconut_match_check_5:  #208 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("k" not in _coconut_match_kwargs) and ("new" not in _coconut_match_kwargs):  #208 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[0]  #208 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_match_args[1]  #208 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2]  #208 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object)):  #208 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_49, Object, 'Object', 1)  # type: _coconut_matched_fields  #208 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #208 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_50[0]  #208 (line in Coconut source)
                        if not _coconut_match_kwargs:  #208 (line in Coconut source)
                            _coconut_match_check_5 = True  #208 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_50 is None:  #208 (line in Coconut source)
                        _coconut_match_check_5 = None  #208 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_49, Object, 'Object', 1, ())  #208 (line in Coconut source)
            if _coconut_match_check_5:  #208 (line in Coconut source)
                k = _coconut_match_set_name_k  #208 (line in Coconut source)
                new = _coconut_match_set_name_new  #208 (line in Coconut source)
                items = _coconut_match_set_name_items  #208 (line in Coconut source)

                return _coconut_tail_call_of(Object)(frozendict({**items, k: new}))  #208 (line in Coconut source)

        if not _coconut_match_check_5:  #209 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("value" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("value")  #209 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_51  #209 (line in Coconut source)
                if not _coconut_match_kwargs:  #209 (line in Coconut source)
                    _coconut_match_check_5 = True  #209 (line in Coconut source)
            if _coconut_match_check_5:  #209 (line in Coconut source)
                value = _coconut_match_set_name_value  #209 (line in Coconut source)

                return value  #209 (line in Coconut source)



        if not _coconut_match_check_5:  #205 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _replaced', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_5)  #205 (line in Coconut source)




if TYPE_CHECKING:  #212 (line in Coconut source)
    @_coconut_tco  #212 (line in Coconut source)
    def _inserted(new: Value, place: T.Any, value: Value) -> Result[Value]:  #212 (line in Coconut source)

        _coconut_case_fields_19 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #214 (line in Coconut source)
        if _coconut.isinstance(value, Array):  #214 (line in Coconut source)
            elems = _coconut.data_fields_tuple(_coconut.fields_of(Array)(value))[0]  #214 (line in Coconut source)
            i = place  #214 (line in Coconut source)
            return Success(Array((*elems[:i], new, *elems[i:])))  #214 (line in Coconut source)
        k = place  #215 (line in Coconut source)
        return Success(_replaced(k, new, value))  #215 (line in Coconut source)


else:  #212 (line in Coconut source)
    @_coconut_tco  #212 (line in Coconut source)
    @_coconut_match_params('2 new, place, value', {"new": 'Value', "place": 'T.Any', "value": 'Value', "return": 'Result[Value]'})  #212 (line in Coconut source)
    def _inserted(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #212 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #212 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #212 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #212 (line in Coconut source)
        if not _coconut_match_check_6:  #214 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("new" not in _coconut_match_kwargs) and ("i" not in _coconut_match_kwargs):  #214 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_match_args[0]  #214 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_args[1]  #214 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2]  #214 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array)):  #214 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_52, Array, 'Array', 1)  # type: _coconut_matched_fields  #214 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #214 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_53[0]  #214 (line in Coconut source)
                        if not _coconut_match_kwargs:  #214 (line in Coconut source)
                            _coconut_match_check_6 = True  #214 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_53 is None:  #214 (line in Coconut source)
                        _coconut_match_check_6 = None  #214 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_52, Array, 'Array', 1, ())  #214 (line in Coconut source)
            if _coconut_match_check_6:  #214 (line in Coconut source)
                new = _coconut_match_set_name_new  #214 (line in Coconut source)
                i = _coconut_match_set_name_i  #214 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #214 (line in Coconut source)

                return _coconut_tail_call_of(Success)(Array((*elems[:i], new, *elems[i:])))  #214 (line in Coconut source)

        if not _coconut_match_check_6:  #215 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("new" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("value" in _coconut_match_kwargs)):  #215 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("new")  #215 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #215 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("value")  #215 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_match_temp_54  #215 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_55  #215 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_56  #215 (line in Coconut source)
                if not _coconut_match_kwargs:  #215 (line in Coconut source)
                    _coconut_match_check_6 = True  #215 (line in Coconut source)
            if _coconut_match_check_6:  #215 (line in Coconut source)
                new = _coconut_match_set_name_new  #215 (line in Coconut source)
                k = _coconut_match_set_name_k  #215 (line in Coconut source)
                value = _coconut_match_set_name_value  #215 (line in Coconut source)

                return _coconut_tail_call_of(Success)(_replaced(k, new, value))  #215 (line in Coconut source)



        if not _coconut_match_check_6:  #212 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _inserted', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_6)  #212 (line in Coconut source)




if TYPE_CHECKING:  #218 (line in Coconut source)
    @_coconut_tco  #218 (line in Coconut source)
    def _removed(at: Pointer, place: T.Any, value: Value) -> Result[Value]:  #218 (line in Coconut source)

        _coconut_case_fields_20 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #223 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
        _coconut_case_place_0 = place  #220 (line in Coconut source)
        if _child(_coconut_case_place_0, value) is None:  #220 (line in Coconut source)
            return _cannot(  #220 (line in Coconut source)
                "delete", value, _coconut_case_place_0, at)  #221 (line in Coconut source)
        if _coconut.isinstance(value, Array):  #223 (line in Coconut source)
            elems = _coconut.data_fields_tuple(_coconut.fields_of(Array)(value))[0]  #223 (line in Coconut source)
            i = place  #223 (line in Coconut source)
            return Success(Array((*elems[:i], *elems[i + 1:])))  #223 (line in Coconut source)
        if _coconut.isinstance(value, Object):  #224 (line in Coconut source)
            k = items = _coconut_sentinel  #224 (line in Coconut source)
            return Success(Object(_coconut_frozendict({name: x for name, x in items.items() if name != k})))  #225 (line in Coconut source)
        _coconut_case_value_0 = _coconut_sentinel  #226 (line in Coconut source)
        return pointerFailure(at, _coconut_case_value_0)  #226 (line in Coconut source)


else:  #218 (line in Coconut source)
    @_coconut_tco  #218 (line in Coconut source)
    @_coconut_match_params('0 at, place, value', {"at": 'Pointer', "place": 'T.Any', "value": 'Value', "return": 'Result[Value]'})  #218 (line in Coconut source)
    def _removed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #218 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #218 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #218 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #218 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #218 (line in Coconut source)
        if not _coconut_match_check_7:  #220 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #220 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("at" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("place" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("value" in _coconut_match_kwargs)):  #220 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("at")  #220 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("place")  #220 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("value")  #220 (line in Coconut source)
                _coconut_match_set_name_at = _coconut_match_temp_57  #220 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_match_temp_58  #220 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_59  #220 (line in Coconut source)
                if not _coconut_match_kwargs:  #220 (line in Coconut source)
                    _coconut_match_check_7 = True  #220 (line in Coconut source)
            if _coconut_match_check_7:  #220 (line in Coconut source)
                at = _coconut_match_set_name_at  #220 (line in Coconut source)
                place = _coconut_match_set_name_place  #220 (line in Coconut source)
                value = _coconut_match_set_name_value  #220 (line in Coconut source)
                if _child(place, value) is None:  #220 (line in Coconut source)

                    return _coconut_tail_call_of(_cannot)(  #220 (line in Coconut source)
                        "delete", value, place, at)  #221 (line in Coconut source)
                else:  #220 (line in Coconut source)
                    _coconut_match_check_7 = False  #220 (line in Coconut source)

        if not _coconut_match_check_7:  #223 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #223 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("i" not in _coconut_match_kwargs):  #223 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_args[1]  #223 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[2]  #223 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array)):  #223 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_fields(_coconut_match_temp_60, Array, 'Array', 1)  # type: _coconut_matched_fields  #223 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #223 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_61[0]  #223 (line in Coconut source)
                        if not _coconut_match_kwargs:  #223 (line in Coconut source)
                            _coconut_match_check_7 = True  #223 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_61 is None:  #223 (line in Coconut source)
                        _coconut_match_check_7 = None  #223 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_60, Array, 'Array', 1, ())  #223 (line in Coconut source)
            if _coconut_match_check_7:  #223 (line in Coconut source)
                i = _coconut_match_set_name_i  #223 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #223 (line in Coconut source)

                return _coconut_tail_call_of(Success)(Array((*elems[:i], *elems[i + 1:])))  #223 (line in Coconut source)

        if not _coconut_match_check_7:  #224 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #224 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("k" not in _coconut_match_kwargs):  #224 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[1]  #224 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[2]  #224 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object)):  #224 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_fields(_coconut_match_temp_62, Object, 'Object', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
                    if _coconut_match_temp_63 is not None:  #224 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_63[0]  #224 (line in Coconut source)
                        if not _coconut_match_kwargs:  #224 (line in Coconut source)
                            _coconut_match_check_7 = True  #224 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_63 is None:  #224 (line in Coconut source)
                        _coconut_match_check_7 = None  #224 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_62, Object, 'Object', 1, ())  #224 (line in Coconut source)
            if _coconut_match_check_7:  #224 (line in Coconut source)
                k = _coconut_match_set_name_k  #224 (line in Coconut source)
                items = _coconut_match_set_name_items  #224 (line in Coconut source)

                return _coconut_tail_call_of(Success)(Object(_coconut_frozendict({name: x for name, x in items.items() if name != k})))  #225 (line in Coconut source)

        if not _coconut_match_check_7:  #226 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #226 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("at" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("value" in _coconut_match_kwargs)):  #226 (line in Coconut source)
                _coconut_match_set_name_at = _coconut_match_args[0]  #226 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("value")  #226 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_64  #226 (line in Coconut source)
                if not _coconut_match_kwargs:  #226 (line in Coconut source)
                    _coconut_match_check_7 = True  #226 (line in Coconut source)
            if _coconut_match_check_7:  #226 (line in Coconut source)
                at = _coconut_match_set_name_at  #226 (line in Coconut source)
                value = _coconut_match_set_name_value  #226 (line in Coconut source)

                return _coconut_tail_call_of(pointerFailure)(at, value)  #226 (line in Coconut source)



        if not _coconut_match_check_7:  #218 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _removed', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_7 is None and _coconut_match_left_out_7)  #218 (line in Coconut source)




@_coconut_tco  #229 (line in Coconut source)
def _cannot(verb: str, value: Value, place: T.Any, at: Pointer) -> Result[T.Any]:  #229 (line in Coconut source)
    kind = "array" if (isinstance)(value, Array) else "object"  #230 (line in Coconut source)
    return _coconut_tail_call_of(Error)(  #231 (line in Coconut source)
        f"Cannot {verb} missing {kind} member at index {show(place)} "  #232 (line in Coconut source)
        + f'in pointer "{formatPointer(at)}".')  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cannot)  #229 (line in Coconut source)


__all__ = [  #237 (line in Coconut source)
    "Patch",  #238 (line in Coconut source)
    "Pointer",  #239 (line in Coconut source)
    "Key",  #240 (line in Coconut source)
    "OKey",  #241 (line in Coconut source)
    "AKey",  #242 (line in Coconut source)
    "Operation",  #243 (line in Coconut source)
    "Add",  #244 (line in Coconut source)
    "Cpy",  #245 (line in Coconut source)
    "Mov",  #246 (line in Coconut source)
    "Rem",  #247 (line in Coconut source)
    "Rep",  #248 (line in Coconut source)
    "Tst", "Config", "diff", "diff_", "patch", "applyOperation"]  #249 (line in Coconut source)

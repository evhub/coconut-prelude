#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb85a4d23

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Graphics/Vega/VegaLite/Specification.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Vega.VegaLite.Specification: what every part of a visualization is made
with. Each option is a variant of a union, whose JSON follows from its name:
MStrokeWidth(2) is "strokeWidth": 2. A table for each union has the exceptions.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Data.Aeson import Value  #10 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #10 (line in Coconut source)
import re as _re  #11 (line in Coconut source)


__all__ = []  #14 (line in Coconut source)

if TYPE_CHECKING:  #16 (line in Coconut source)
    Pair = _coconut.TypeAliasType("Pair", '(_coconut.typing.Tuple[str, T.Any])')  # type: _coconut.typing.TypeAlias  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    Pair = _coconut_type_alias('Pair', '(_coconut.typing.Tuple[str, T.Any])', _coconut.globals())  #16 (line in Coconut source)


if TYPE_CHECKING:  #18 (line in Coconut source)
    PropertySpec = _coconut.TypeAliasType("PropertySpec", '(_coconut.typing.Tuple[VLProperty, Value])')  # type: _coconut.typing.TypeAlias  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    PropertySpec = _coconut_type_alias('PropertySpec', '(_coconut.typing.Tuple[VLProperty, Value])', _coconut.globals())  #18 (line in Coconut source)


if TYPE_CHECKING:  #20 (line in Coconut source)
    SelectionLabel = _coconut.TypeAliasType("SelectionLabel", 'str')  # type: _coconut.typing.TypeAlias  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    SelectionLabel = _coconut_type_alias('SelectionLabel', 'str', _coconut.globals())  #20 (line in Coconut source)



class Label():  #23 (line in Coconut source)
    """Options that are only names."""  #24 (line in Coconut source)

    def __toJSON__(self) -> Value:  #26 (line in Coconut source)
        raise NotImplementedError(type(self).__name__)  #27 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #27 (line in Coconut source)

class Property():  #30 (line in Coconut source)
    """Options with names and values."""  #31 (line in Coconut source)

    def __pairs__(self) -> _coconut.typing.Sequence[Pair]:  #33 (line in Coconut source)
        raise NotImplementedError(type(self).__name__)  #34 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #34 (line in Coconut source)

class Whole(_coconut.NamedTuple("Whole", [("func", '_coconut.typing.Callable[..., _coconut.typing.Sequence[Pair]]')])):  #37 (line in Coconut source)
    """An entry of a table for an option that isn't one name and one value."""  #38 (line in Coconut source)


    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('func',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        func: _coconut.typing.Callable[..., _coconut.typing.Sequence[Pair]]  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #37 (line in Coconut source)

@_coconut_tco  #41 (line in Coconut source)
def _kebab(name: str, sep: str) -> str:  #41 (line in Coconut source)
    return _coconut_tail_call_of(_re.sub(r"(?<!^)(?=[A-Z])", sep, name).lower)()  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kebab)  #41 (line in Coconut source)


def camel(name: str) -> str:  #44 (line in Coconut source)
    """A name with a small letter first."""  #45 (line in Coconut source)
    return name[:1].lower() + name[1:]  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(camel)  #44 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def labelled(  #49 (line in Coconut source)
    option: T.Any,  #50 (line in Coconut source)
    prefix: str,  #51 (line in Coconut source)
    sep: _coconut.typing.Optional[str]="",  #52 (line in Coconut source)
    others: T.Mapping[str, T.Any]=_coconut_frozendict()  #53 (line in Coconut source)
    ) -> Value:  #54 (line in Coconut source)
    """
    The JSON of an option that's only a name: the words of its constructor's name
    without the prefix, joined by sep (None joins them like thisOne). The others
    have what's different: a value, or a function of the constructor's fields.
    """  #59 (line in Coconut source)
    name = type(option).__name__  #60 (line in Coconut source)
    if name in others:  #61 (line in Coconut source)
        other = others[name]  #62 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(other(*option) if callable(other) else other)  #63 (line in Coconut source)
    words = _without(prefix, name)  #64 (line in Coconut source)
    return _coconut_tail_call_of(toJSON)(camel(words) if sep is None else _kebab(words, sep))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labelled)  #49 (line in Coconut source)


def _without(prefix: str, name: str) -> str:  #68 (line in Coconut source)
    return name[len(prefix):] if name.startswith(prefix) else name  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without)  #68 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def named(  #72 (line in Coconut source)
    option: T.Any,  #73 (line in Coconut source)
    prefix: str,  #74 (line in Coconut source)
    others: T.Mapping[str, T.Any]=_coconut_frozendict()) -> _coconut.typing.Sequence[Pair]:  #75 (line in Coconut source)
    """
    The JSON of an option with a value: its constructor's name without the prefix,
    and its field. An entry of the others is another name, a function that makes
    the value from the fields, a pair of a name and a value or function, or a Whole.
    """  #81 (line in Coconut source)
    words = _without(prefix, type(option).__name__)  #82 (line in Coconut source)
    default = (fromColor if words.endswith("Color") else ident)  #83 (line in Coconut source)
    return _coconut_tail_call_of(_pairs_by)(others.get(words, default), camel(words), default, tuple(option))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(named)  #72 (line in Coconut source)


if TYPE_CHECKING:  #87 (line in Coconut source)
    @_coconut_tco  #87 (line in Coconut source)
    def _pairs_by(entry: T.Any, name: str, default: T.Any, fields: _coconut.typing.Sequence[T.Any]) -> _coconut.typing.Sequence[Pair]:  #87 (line in Coconut source)

        if _coconut.isinstance(entry, Whole):  #89 (line in Coconut source)
            _coconut_case_func_0 = entry.func  #89 (line in Coconut source)
            return _coconut_case_func_0(*fields)  #89 (line in Coconut source)
        if _coconut.isinstance(entry, str):  #90 (line in Coconut source)
            _coconut_case_entry_0 = entry  #90 (line in Coconut source)
            return [(_coconut_case_entry_0, default(*fields)),]  #90 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((entry,)))  #91 (line in Coconut source)
        _coconut_case_item_0 = entry  #91 (line in Coconut source)
        if _coconut.bool():  #91 (line in Coconut source)
            _coconut_case_func_1 = _coconut_sentinel  #91 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #91 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #91 (line in Coconut source)
            _coconut_case_item_1 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #91 (line in Coconut source)
            _coconut_case_name_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #91 (line in Coconut source)
            return [(_coconut_case_name_0, _coconut_case_func_1(*fields)),]  #91 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((entry,)))  #92 (line in Coconut source)
        if _coconut.isinstance(entry, _coconut.abc.Sequence) and not _coconut.isinstance(entry, (_coconut.str, _coconut.bytes)) and _coconut.len(entry) == 2:  #92 (line in Coconut source)
            value = _coconut_sentinel  #92 (line in Coconut source)
            _coconut_case_name_1 = entry[0]  # pyright: ignore[reportGeneralTypeIssues]  #92 (line in Coconut source)
            return [(_coconut_case_name_1, value),]  #92 (line in Coconut source)
        _coconut_case_func_2 = _coconut_sentinel  #93 (line in Coconut source)
        return [(name, _coconut_case_func_2(*fields)),]  #93 (line in Coconut source)


else:  #87 (line in Coconut source)
    @_coconut_tco  #87 (line in Coconut source)
    @_coconut_match_params('0 entry, name, default, fields', {"entry": 'T.Any', "name": 'str', "default": 'T.Any', "fields": '_coconut.typing.Sequence[T.Any]', "return": '_coconut.typing.Sequence[Pair]'})  #87 (line in Coconut source)
    def _pairs_by(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #87 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #87 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #87 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #87 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #87 (line in Coconut source)
        if not _coconut_match_check_0:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #89 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("fields" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #89 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("fields")  #89 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Whole):  #89 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Whole and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Whole, 'Whole', 1)  #89 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_1  #89 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #89 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_2[0]  #89 (line in Coconut source)
                        if not _coconut_match_kwargs:  #89 (line in Coconut source)
                            _coconut_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)
                func = _coconut_match_set_name_func  #89 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #89 (line in Coconut source)

                return _coconut_tail_call_of(func)(*fields)  #89 (line in Coconut source)

        if not _coconut_match_check_0:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #90 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("entry" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("default" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("fields" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], str):  #90 (line in Coconut source)
                    _coconut_match_set_name_entry = _coconut_match_args[0]  #90 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("default")  #90 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("fields")  #90 (line in Coconut source)
                    _coconut_match_set_name_default = _coconut_match_temp_3  #90 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_4  #90 (line in Coconut source)
                    if not _coconut_match_kwargs:  #90 (line in Coconut source)
                        _coconut_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #90 (line in Coconut source)
                default = _coconut_match_set_name_default  #90 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #90 (line in Coconut source)

                return [(entry, default(*fields)),]  #90 (line in Coconut source)

        if not _coconut_match_check_0:  #91 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #91 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("fields" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #91 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("fields")  #91 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2):  #91 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_5[0]  #91 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_6  #91 (line in Coconut source)
                    if (callable)(_coconut_match_temp_5[1]):  #91 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_5[1]  #91 (line in Coconut source)
                        if not _coconut_match_kwargs:  #91 (line in Coconut source)
                            _coconut_match_check_0 = True  #91 (line in Coconut source)
            if _coconut_match_check_0:  #91 (line in Coconut source)
                name = _coconut_match_set_name_name  #91 (line in Coconut source)
                func = _coconut_match_set_name_func  #91 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #91 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #91 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((name, func `callable`), _, _, fields)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #91 (line in Coconut source)

                return [(name, func(*fields)),]  #91 (line in Coconut source)

        if not _coconut_match_check_0:  #92 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #92 (line in Coconut source)
            if _coconut_match_args_len == 4:  #92 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #92 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2):  #92 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_7[0]  #92 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_7[1]  #92 (line in Coconut source)
                    if not _coconut_match_kwargs:  #92 (line in Coconut source)
                        _coconut_match_check_0 = True  #92 (line in Coconut source)
            if _coconut_match_check_0:  #92 (line in Coconut source)
                name = _coconut_match_set_name_name  #92 (line in Coconut source)
                value = _coconut_match_set_name_value  #92 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #92 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((name, value), _, _, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #92 (line in Coconut source)

                return [(name, value),]  #92 (line in Coconut source)

        if not _coconut_match_check_0:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #93 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("func" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("fields" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #93 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[1]  #93 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("fields")  #93 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_8  #93 (line in Coconut source)
                if not _coconut_match_kwargs:  #93 (line in Coconut source)
                    _coconut_match_check_0 = True  #93 (line in Coconut source)
            if _coconut_match_check_0:  #93 (line in Coconut source)
                func = _coconut_match_set_name_func  #93 (line in Coconut source)
                name = _coconut_match_set_name_name  #93 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #93 (line in Coconut source)

                return [(name, func(*fields)),]  #93 (line in Coconut source)



        if _coconut_match_check_0 is False:  #87 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pairs_by', _coconut_match_args, _coconut_match_kwargs)  #87 (line in Coconut source)




def pairs(options: _coconut.typing.Iterable[Property]) -> _coconut.typing.Sequence[Pair]:  #96 (line in Coconut source)
    """All of the names and values of some options."""  #97 (line in Coconut source)
    return [pair for option in options for pair in option.__pairs__()]  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairs)  #96 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def properties(options: _coconut.typing.Iterable[T.Any]) -> T.Any:  #101 (line in Coconut source)
    """An object with some options."""  #102 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)(pairs(options))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(properties)  #101 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def inline(option: Property) -> _coconut.typing.Sequence[Pair]:  #106 (line in Coconut source)
    """The names and values of an option that's inside another."""  #107 (line in Coconut source)
    return _coconut_tail_call_of(option.__pairs__)()  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inline)  #106 (line in Coconut source)


def eachProperties(lists: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Sequence[T.Any]:  #111 (line in Coconut source)
    """An object for each list of options."""  #112 (line in Coconut source)
    return [*map(properties, lists),]  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eachProperties)  #111 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def orNull(options: _coconut.typing.Sequence[T.Any]) -> T.Any:  #116 (line in Coconut source)
    """An object, or null without any options."""  #117 (line in Coconut source)
    if options:  #118 (line in Coconut source)
        return _coconut_tail_call_of(properties)(options)  #118 (line in Coconut source)
    return None  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orNull)  #116 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def orTrue(options: _coconut.typing.Sequence[T.Any]) -> T.Any:  #121 (line in Coconut source)
    """An object, or true without any options."""  #122 (line in Coconut source)
    if options:  #123 (line in Coconut source)
        return _coconut_tail_call_of(properties)(options)  #123 (line in Coconut source)
    return True  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orTrue)  #121 (line in Coconut source)


def several(*xs: T.Any) -> _coconut.typing.Sequence[T.Any]:  #126 (line in Coconut source)
    """An option with several fields, as a list."""  #127 (line in Coconut source)
    return list(xs)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(several)  #126 (line in Coconut source)


def oneOrMore(xs: _coconut.typing.Sequence[T.Any]) -> T.Any:  #131 (line in Coconut source)
    """A list, or what's in it if there's only one thing."""  #132 (line in Coconut source)
    return xs[0] if len(xs) == 1 else xs  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneOrMore)  #131 (line in Coconut source)


def fromColor(color: str) -> T.Any:  #136 (line in Coconut source)
    """A color, where an empty one is null."""  #137 (line in Coconut source)
    return color.strip() or None  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromColor)  #136 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def splitOnNewline(text: str) -> T.Any:  #141 (line in Coconut source)
    """Text, or a list of its lines if it has several."""  #142 (line in Coconut source)
    return _coconut_tail_call_of(oneOrMore)(text.split("\n"))  #143 (line in Coconut source)


# names that mean the same in every union
if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitOnNewline)  #141 (line in Coconut source)


COMMON: T.Mapping[str, T.Any] = _coconut_frozendict({"AriaDescription": "description",  #147 (line in Coconut source)
    "As": several,  #149 (line in Coconut source)
    "Extent": several,  #150 (line in Coconut source)
    "Fill": fromColor,  #151 (line in Coconut source)
    "FormatAsNum": ("formatType", "number"),  #152 (line in Coconut source)
    "FormatAsTemporal": ("formatType", "time"),  #153 (line in Coconut source)
    "FormatAsCustom": "formatType",  #154 (line in Coconut source)
    "GroupBy": "groupby",  #155 (line in Coconut source)
    "NoTitle": ("title", None),  #156 (line in Coconut source)
    "Stroke": fromColor,  #157 (line in Coconut source)
    "Style": oneOrMore,  #158 (line in Coconut source)
    "Subtitle": splitOnNewline,  #159 (line in Coconut source)
    "TickCountTime": "tickCount",  #160 (line in Coconut source)
    "Title": splitOnNewline,  #161 (line in Coconut source)
    "ZIndex": "zindex",  #162 (line in Coconut source)
    "dX": "dx",  #163 (line in Coconut source)
    "dY": "dy"})  #164 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #147 (line in Coconut source)


_V_L_PROPERTY = _coconut_frozendict({"VLSpecification": "spec",  #168 (line in Coconut source)
    "VLUserMetadata": "usermeta",  #170 (line in Coconut source)
    "VLViewBackground": "view"})  #171 (line in Coconut source)


class _coconut_union_VLProperty(_coconut.union_base, Label):  #175 (line in Coconut source)
    """
    The parts of a visualization, for those that the functions don't have:
    toVegaLite([(VLWidth(), toJSON("container")), …]).
    """  #179 (line in Coconut source)
    __slots__ = ()  #175 (line in Coconut source)
    if TYPE_CHECKING:  #175 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[VLAlign], _coconut.typing.Type[VLAutosize], _coconut.typing.Type[VLBackground], _coconut.typing.Type[VLBounds], _coconut.typing.Type[VLCenter], _coconut.typing.Type[VLColumns], _coconut.typing.Type[VLConcat], _coconut.typing.Type[VLConfig], _coconut.typing.Type[VLData], _coconut.typing.Type[VLDatasets], _coconut.typing.Type[VLDescription], _coconut.typing.Type[VLEncoding], _coconut.typing.Type[VLFacet], _coconut.typing.Type[VLHConcat], _coconut.typing.Type[VLHeight], _coconut.typing.Type[VLLayer], _coconut.typing.Type[VLMark], _coconut.typing.Type[VLName], _coconut.typing.Type[VLPadding], _coconut.typing.Type[VLProjection], _coconut.typing.Type[VLRepeat], _coconut.typing.Type[VLResolve], _coconut.typing.Type[VLSelection], _coconut.typing.Type[VLSpacing], _coconut.typing.Type[VLSpecification], _coconut.typing.Type[VLTitle], _coconut.typing.Type[VLTransform], _coconut.typing.Type[VLUserMetadata], _coconut.typing.Type[VLVConcat], _coconut.typing.Type[VLViewBackground], _coconut.typing.Type[VLWidth]], ...]]'  #175 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_VLProperty]]'  #175 (line in Coconut source)
    else:  #175 (line in Coconut source)
        _coconut_union_variants = ('VLAlign', 'VLAutosize', 'VLBackground', 'VLBounds', 'VLCenter', 'VLColumns', 'VLConcat', 'VLConfig', 'VLData', 'VLDatasets', 'VLDescription', 'VLEncoding', 'VLFacet', 'VLHConcat', 'VLHeight', 'VLLayer', 'VLMark', 'VLName', 'VLPadding', 'VLProjection', 'VLRepeat', 'VLResolve', 'VLSelection', 'VLSpacing', 'VLSpecification', 'VLTitle', 'VLTransform', 'VLUserMetadata', 'VLVConcat', 'VLViewBackground', 'VLWidth')  #175 (line in Coconut source)

    @_coconut_tco  #212 (line in Coconut source)
    def __toJSON__(self: VLProperty) -> Value:  # pyright: ignore[reportGeneralTypeIssues]  #212 (line in Coconut source)
        return _coconut_tail_call_of(labelled)(self, "VL", "", _V_L_PROPERTY)  #212 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #175 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_VLProperty = _coconut.class_named(_coconut_py_str('VLProperty'))(_coconut_union_VLProperty)  #175 (line in Coconut source)
class VLAlign(_coconut_union_VLProperty, _coconut.collections.namedtuple("VLAlign", ()), _coconut.union_variant, Label):  #180 (line in Coconut source)
    __slots__ = ()  #180 (line in Coconut source)
    _coconut_is_data = True  #180 (line in Coconut source)
    __match_args__ = ()  #180 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #180 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #180 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #180 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #180 (line in Coconut source)
    def __eq__(self, other):  #180 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #180 (line in Coconut source)
    def __hash__(self):  #180 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #180 (line in Coconut source)
    if not TYPE_CHECKING:  #180 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #180 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #180 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #180 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #180 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #180 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #180 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #180 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #180 (line in Coconut source)
        __iter_getitem__ = None  #180 (line in Coconut source)

class VLAutosize(_coconut_union_VLProperty, _coconut.collections.namedtuple("VLAutosize", ()), _coconut.union_variant, Label):  #181 (line in Coconut source)
    __slots__ = ()  #181 (line in Coconut source)
    _coconut_is_data = True  #181 (line in Coconut source)
    __match_args__ = ()  #181 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #181 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #181 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #181 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #181 (line in Coconut source)
    def __eq__(self, other):  #181 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #181 (line in Coconut source)
    def __hash__(self):  #181 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #181 (line in Coconut source)
    if not TYPE_CHECKING:  #181 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #181 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #181 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #181 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #181 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #181 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #181 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #181 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #181 (line in Coconut source)
        __iter_getitem__ = None  #181 (line in Coconut source)

class VLBackground(_coconut_union_VLProperty, _coconut.collections.namedtuple("VLBackground", ()), _coconut.union_variant, Label):  #182 (line in Coconut source)
    __slots__ = ()  #182 (line in Coconut source)
    _coconut_is_data = True  #182 (line in Coconut source)
    __match_args__ = ()  #182 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #182 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #182 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #182 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #182 (line in Coconut source)
    def __eq__(self, other):  #182 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #182 (line in Coconut source)
    def __hash__(self):  #182 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #182 (line in Coconut source)
    if not TYPE_CHECKING:  #182 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #182 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #182 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #182 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #182 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #182 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #182 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #182 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #182 (line in Coconut source)
        __iter_getitem__ = None  #182 (line in Coconut source)

class VLBounds(_coconut_union_VLProperty, _coconut.collections.namedtuple("VLBounds", ()), _coconut.union_variant, Label):  #183 (line in Coconut source)
    __slots__ = ()  #183 (line in Coconut source)
    _coconut_is_data = True  #183 (line in Coconut source)
    __match_args__ = ()  #183 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #183 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #183 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #183 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #183 (line in Coconut source)
    def __eq__(self, other):  #183 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #183 (line in Coconut source)
    def __hash__(self):  #183 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #183 (line in Coconut source)
    if not TYPE_CHECKING:  #183 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #183 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #183 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #183 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #183 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #183 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #183 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #183 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #183 (line in Coconut source)
        __iter_getitem__ = None  #183 (line in Coconut source)

class VLCenter(_coconut_union_VLProperty, _coconut.collections.namedtuple("VLCenter", ()), _coconut.union_variant, Label):  #184 (line in Coconut source)
    __slots__ = ()  #184 (line in Coconut source)
    _coconut_is_data = True  #184 (line in Coconut source)
    __match_args__ = ()  #184 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #184 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #184 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #184 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #184 (line in Coconut source)
    def __eq__(self, other):  #184 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #184 (line in Coconut source)
    def __hash__(self):  #184 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #184 (line in Coconut source)
    if not TYPE_CHECKING:  #184 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #184 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #184 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #184 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #184 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #184 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #184 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #184 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #184 (line in Coconut source)
        __iter_getitem__ = None  #184 (line in Coconut source)

class VLColumns(_coconut_union_VLProperty, _coconut.collections.namedtuple("VLColumns", ()), _coconut.union_variant, Label):  #185 (line in Coconut source)
    __slots__ = ()  #185 (line in Coconut source)
    _coconut_is_data = True  #185 (line in Coconut source)
    __match_args__ = ()  #185 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #185 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #185 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #185 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #185 (line in Coconut source)
    def __eq__(self, other):  #185 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #185 (line in Coconut source)
    def __hash__(self):  #185 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #185 (line in Coconut source)
    if not TYPE_CHECKING:  #185 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #185 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #185 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #185 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #185 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #185 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #185 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #185 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #185 (line in Coconut source)
        __iter_getitem__ = None  #185 (line in Coconut source)

class VLConcat(_coconut_union_VLProperty, _coconut.collections.namedtuple("VLConcat", ()), _coconut.union_variant, Label):  #186 (line in Coconut source)
    __slots__ = ()  #186 (line in Coconut source)
    _coconut_is_data = True  #186 (line in Coconut source)
    __match_args__ = ()  #186 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #186 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #186 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #186 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #186 (line in Coconut source)
    def __eq__(self, other):  #186 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #186 (line in Coconut source)
    def __hash__(self):  #186 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #186 (line in Coconut source)
    if not TYPE_CHECKING:  #186 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #186 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #186 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #186 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #186 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #186 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #186 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #186 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #186 (line in Coconut source)
        __iter_getitem__ = None  #186 (line in Coconut source)

class VLConfig(_coconut_union_VLProperty, _coconut.collections.namedtuple("VLConfig", ()), _coconut.union_variant, Label):  #187 (line in Coconut source)
    __slots__ = ()  #187 (line in Coconut source)
    _coconut_is_data = True  #187 (line in Coconut source)
    __match_args__ = ()  #187 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #187 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #187 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #187 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #187 (line in Coconut source)
    def __eq__(self, other):  #187 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #187 (line in Coconut source)
    def __hash__(self):  #187 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #187 (line in Coconut source)
    if not TYPE_CHECKING:  #187 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #187 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #187 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #187 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #187 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #187 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #187 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #187 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #187 (line in Coconut source)
        __iter_getitem__ = None  #187 (line in Coconut source)

class VLData(_coconut_union_VLProperty, _coconut.collections.namedtuple("VLData", ()), _coconut.union_variant, Label):  #188 (line in Coconut source)
    __slots__ = ()  #188 (line in Coconut source)
    _coconut_is_data = True  #188 (line in Coconut source)
    __match_args__ = ()  #188 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #188 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #188 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #188 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #188 (line in Coconut source)
    def __eq__(self, other):  #188 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #188 (line in Coconut source)
    def __hash__(self):  #188 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #188 (line in Coconut source)
    if not TYPE_CHECKING:  #188 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #188 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #188 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #188 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #188 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #188 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #188 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #188 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #188 (line in Coconut source)
        __iter_getitem__ = None  #188 (line in Coconut source)

class VLDatasets(_coconut_union_VLProperty, _coconut.collections.namedtuple("VLDatasets", ()), _coconut.union_variant, Label):  #189 (line in Coconut source)
    __slots__ = ()  #189 (line in Coconut source)
    _coconut_is_data = True  #189 (line in Coconut source)
    __match_args__ = ()  #189 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #189 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #189 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #189 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #189 (line in Coconut source)
    def __eq__(self, other):  #189 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #189 (line in Coconut source)
    def __hash__(self):  #189 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #189 (line in Coconut source)
    if not TYPE_CHECKING:  #189 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #189 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #189 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #189 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #189 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #189 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #189 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #189 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #189 (line in Coconut source)
        __iter_getitem__ = None  #189 (line in Coconut source)

class VLDescription(_coconut_union_VLProperty, _coconut.collections.namedtuple("VLDescription", ()), _coconut.union_variant, Label):  #190 (line in Coconut source)
    __slots__ = ()  #190 (line in Coconut source)
    _coconut_is_data = True  #190 (line in Coconut source)
    __match_args__ = ()  #190 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #190 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #190 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #190 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #190 (line in Coconut source)
    def __eq__(self, other):  #190 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #190 (line in Coconut source)
    def __hash__(self):  #190 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #190 (line in Coconut source)
    if not TYPE_CHECKING:  #190 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #190 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #190 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #190 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #190 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #190 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #190 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #190 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #190 (line in Coconut source)
        __iter_getitem__ = None  #190 (line in Coconut source)

class VLEncoding(_coconut_union_VLProperty, _coconut.collections.namedtuple("VLEncoding", ()), _coconut.union_variant, Label):  #191 (line in Coconut source)
    __slots__ = ()  #191 (line in Coconut source)
    _coconut_is_data = True  #191 (line in Coconut source)
    __match_args__ = ()  #191 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #191 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #191 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #191 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #191 (line in Coconut source)
    def __eq__(self, other):  #191 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #191 (line in Coconut source)
    def __hash__(self):  #191 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #191 (line in Coconut source)
    if not TYPE_CHECKING:  #191 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #191 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #191 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #191 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #191 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #191 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #191 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #191 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #191 (line in Coconut source)
        __iter_getitem__ = None  #191 (line in Coconut source)

class VLFacet(_coconut_union_VLProperty, _coconut.collections.namedtuple("VLFacet", ()), _coconut.union_variant, Label):  #192 (line in Coconut source)
    __slots__ = ()  #192 (line in Coconut source)
    _coconut_is_data = True  #192 (line in Coconut source)
    __match_args__ = ()  #192 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #192 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #192 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #192 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #192 (line in Coconut source)
    def __eq__(self, other):  #192 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #192 (line in Coconut source)
    def __hash__(self):  #192 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #192 (line in Coconut source)
    if not TYPE_CHECKING:  #192 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #192 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #192 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #192 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #192 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #192 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #192 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #192 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #192 (line in Coconut source)
        __iter_getitem__ = None  #192 (line in Coconut source)

class VLHConcat(_coconut_union_VLProperty, _coconut.collections.namedtuple("VLHConcat", ()), _coconut.union_variant, Label):  #193 (line in Coconut source)
    __slots__ = ()  #193 (line in Coconut source)
    _coconut_is_data = True  #193 (line in Coconut source)
    __match_args__ = ()  #193 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #193 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #193 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #193 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #193 (line in Coconut source)
    def __eq__(self, other):  #193 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #193 (line in Coconut source)
    def __hash__(self):  #193 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #193 (line in Coconut source)
    if not TYPE_CHECKING:  #193 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #193 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #193 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #193 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #193 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #193 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #193 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #193 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #193 (line in Coconut source)
        __iter_getitem__ = None  #193 (line in Coconut source)

class VLHeight(_coconut_union_VLProperty, _coconut.collections.namedtuple("VLHeight", ()), _coconut.union_variant, Label):  #194 (line in Coconut source)
    __slots__ = ()  #194 (line in Coconut source)
    _coconut_is_data = True  #194 (line in Coconut source)
    __match_args__ = ()  #194 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #194 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #194 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #194 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #194 (line in Coconut source)
    def __eq__(self, other):  #194 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #194 (line in Coconut source)
    def __hash__(self):  #194 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #194 (line in Coconut source)
    if not TYPE_CHECKING:  #194 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #194 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #194 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #194 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #194 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #194 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #194 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #194 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #194 (line in Coconut source)
        __iter_getitem__ = None  #194 (line in Coconut source)

class VLLayer(_coconut_union_VLProperty, _coconut.collections.namedtuple("VLLayer", ()), _coconut.union_variant, Label):  #195 (line in Coconut source)
    __slots__ = ()  #195 (line in Coconut source)
    _coconut_is_data = True  #195 (line in Coconut source)
    __match_args__ = ()  #195 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #195 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #195 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #195 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #195 (line in Coconut source)
    def __eq__(self, other):  #195 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #195 (line in Coconut source)
    def __hash__(self):  #195 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #195 (line in Coconut source)
    if not TYPE_CHECKING:  #195 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #195 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #195 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #195 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #195 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #195 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #195 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #195 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #195 (line in Coconut source)
        __iter_getitem__ = None  #195 (line in Coconut source)

class VLMark(_coconut_union_VLProperty, _coconut.collections.namedtuple("VLMark", ()), _coconut.union_variant, Label):  #196 (line in Coconut source)
    __slots__ = ()  #196 (line in Coconut source)
    _coconut_is_data = True  #196 (line in Coconut source)
    __match_args__ = ()  #196 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #196 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #196 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #196 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #196 (line in Coconut source)
    def __eq__(self, other):  #196 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #196 (line in Coconut source)
    def __hash__(self):  #196 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #196 (line in Coconut source)
    if not TYPE_CHECKING:  #196 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #196 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #196 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #196 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #196 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #196 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #196 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #196 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #196 (line in Coconut source)
        __iter_getitem__ = None  #196 (line in Coconut source)

class VLName(_coconut_union_VLProperty, _coconut.collections.namedtuple("VLName", ()), _coconut.union_variant, Label):  #197 (line in Coconut source)
    __slots__ = ()  #197 (line in Coconut source)
    _coconut_is_data = True  #197 (line in Coconut source)
    __match_args__ = ()  #197 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #197 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #197 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #197 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #197 (line in Coconut source)
    def __eq__(self, other):  #197 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #197 (line in Coconut source)
    def __hash__(self):  #197 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #197 (line in Coconut source)
    if not TYPE_CHECKING:  #197 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #197 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #197 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #197 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #197 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #197 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #197 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #197 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #197 (line in Coconut source)
        __iter_getitem__ = None  #197 (line in Coconut source)

class VLPadding(_coconut_union_VLProperty, _coconut.collections.namedtuple("VLPadding", ()), _coconut.union_variant, Label):  #198 (line in Coconut source)
    __slots__ = ()  #198 (line in Coconut source)
    _coconut_is_data = True  #198 (line in Coconut source)
    __match_args__ = ()  #198 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #198 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #198 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #198 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #198 (line in Coconut source)
    def __eq__(self, other):  #198 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #198 (line in Coconut source)
    def __hash__(self):  #198 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #198 (line in Coconut source)
    if not TYPE_CHECKING:  #198 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #198 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #198 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #198 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #198 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #198 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #198 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #198 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #198 (line in Coconut source)
        __iter_getitem__ = None  #198 (line in Coconut source)

class VLProjection(_coconut_union_VLProperty, _coconut.collections.namedtuple("VLProjection", ()), _coconut.union_variant, Label):  #199 (line in Coconut source)
    __slots__ = ()  #199 (line in Coconut source)
    _coconut_is_data = True  #199 (line in Coconut source)
    __match_args__ = ()  #199 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #199 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #199 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #199 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #199 (line in Coconut source)
    def __eq__(self, other):  #199 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #199 (line in Coconut source)
    def __hash__(self):  #199 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #199 (line in Coconut source)
    if not TYPE_CHECKING:  #199 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #199 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #199 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #199 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #199 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #199 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #199 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #199 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #199 (line in Coconut source)
        __iter_getitem__ = None  #199 (line in Coconut source)

class VLRepeat(_coconut_union_VLProperty, _coconut.collections.namedtuple("VLRepeat", ()), _coconut.union_variant, Label):  #200 (line in Coconut source)
    __slots__ = ()  #200 (line in Coconut source)
    _coconut_is_data = True  #200 (line in Coconut source)
    __match_args__ = ()  #200 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #200 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #200 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #200 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #200 (line in Coconut source)
    def __eq__(self, other):  #200 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #200 (line in Coconut source)
    def __hash__(self):  #200 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #200 (line in Coconut source)
    if not TYPE_CHECKING:  #200 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #200 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #200 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #200 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #200 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #200 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #200 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #200 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #200 (line in Coconut source)
        __iter_getitem__ = None  #200 (line in Coconut source)

class VLResolve(_coconut_union_VLProperty, _coconut.collections.namedtuple("VLResolve", ()), _coconut.union_variant, Label):  #201 (line in Coconut source)
    __slots__ = ()  #201 (line in Coconut source)
    _coconut_is_data = True  #201 (line in Coconut source)
    __match_args__ = ()  #201 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #201 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #201 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #201 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #201 (line in Coconut source)
    def __eq__(self, other):  #201 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #201 (line in Coconut source)
    def __hash__(self):  #201 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #201 (line in Coconut source)
    if not TYPE_CHECKING:  #201 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #201 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #201 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #201 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #201 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #201 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #201 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #201 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #201 (line in Coconut source)
        __iter_getitem__ = None  #201 (line in Coconut source)

class VLSelection(_coconut_union_VLProperty, _coconut.collections.namedtuple("VLSelection", ()), _coconut.union_variant, Label):  #202 (line in Coconut source)
    __slots__ = ()  #202 (line in Coconut source)
    _coconut_is_data = True  #202 (line in Coconut source)
    __match_args__ = ()  #202 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #202 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #202 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #202 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #202 (line in Coconut source)
    def __eq__(self, other):  #202 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #202 (line in Coconut source)
    def __hash__(self):  #202 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #202 (line in Coconut source)
    if not TYPE_CHECKING:  #202 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #202 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #202 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #202 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #202 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #202 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #202 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #202 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #202 (line in Coconut source)
        __iter_getitem__ = None  #202 (line in Coconut source)

class VLSpacing(_coconut_union_VLProperty, _coconut.collections.namedtuple("VLSpacing", ()), _coconut.union_variant, Label):  #203 (line in Coconut source)
    __slots__ = ()  #203 (line in Coconut source)
    _coconut_is_data = True  #203 (line in Coconut source)
    __match_args__ = ()  #203 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #203 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #203 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #203 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #203 (line in Coconut source)
    def __eq__(self, other):  #203 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #203 (line in Coconut source)
    def __hash__(self):  #203 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #203 (line in Coconut source)
    if not TYPE_CHECKING:  #203 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #203 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #203 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #203 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #203 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #203 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #203 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #203 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #203 (line in Coconut source)
        __iter_getitem__ = None  #203 (line in Coconut source)

class VLSpecification(_coconut_union_VLProperty, _coconut.collections.namedtuple("VLSpecification", ()), _coconut.union_variant, Label):  #204 (line in Coconut source)
    __slots__ = ()  #204 (line in Coconut source)
    _coconut_is_data = True  #204 (line in Coconut source)
    __match_args__ = ()  #204 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #204 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #204 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #204 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #204 (line in Coconut source)
    def __eq__(self, other):  #204 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #204 (line in Coconut source)
    def __hash__(self):  #204 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #204 (line in Coconut source)
    if not TYPE_CHECKING:  #204 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #204 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #204 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #204 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #204 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #204 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #204 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #204 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #204 (line in Coconut source)
        __iter_getitem__ = None  #204 (line in Coconut source)

class VLTitle(_coconut_union_VLProperty, _coconut.collections.namedtuple("VLTitle", ()), _coconut.union_variant, Label):  #205 (line in Coconut source)
    __slots__ = ()  #205 (line in Coconut source)
    _coconut_is_data = True  #205 (line in Coconut source)
    __match_args__ = ()  #205 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #205 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #205 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #205 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #205 (line in Coconut source)
    def __eq__(self, other):  #205 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #205 (line in Coconut source)
    def __hash__(self):  #205 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #205 (line in Coconut source)
    if not TYPE_CHECKING:  #205 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #205 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #205 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #205 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #205 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #205 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #205 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #205 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #205 (line in Coconut source)
        __iter_getitem__ = None  #205 (line in Coconut source)

class VLTransform(_coconut_union_VLProperty, _coconut.collections.namedtuple("VLTransform", ()), _coconut.union_variant, Label):  #206 (line in Coconut source)
    __slots__ = ()  #206 (line in Coconut source)
    _coconut_is_data = True  #206 (line in Coconut source)
    __match_args__ = ()  #206 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #206 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #206 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #206 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #206 (line in Coconut source)
    def __eq__(self, other):  #206 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #206 (line in Coconut source)
    def __hash__(self):  #206 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #206 (line in Coconut source)
    if not TYPE_CHECKING:  #206 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #206 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #206 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #206 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #206 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #206 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #206 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #206 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #206 (line in Coconut source)
        __iter_getitem__ = None  #206 (line in Coconut source)

class VLUserMetadata(_coconut_union_VLProperty, _coconut.collections.namedtuple("VLUserMetadata", ()), _coconut.union_variant, Label):  #207 (line in Coconut source)
    __slots__ = ()  #207 (line in Coconut source)
    _coconut_is_data = True  #207 (line in Coconut source)
    __match_args__ = ()  #207 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #207 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #207 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #207 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #207 (line in Coconut source)
    def __eq__(self, other):  #207 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #207 (line in Coconut source)
    def __hash__(self):  #207 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #207 (line in Coconut source)
    if not TYPE_CHECKING:  #207 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #207 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #207 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #207 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #207 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #207 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #207 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #207 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #207 (line in Coconut source)
        __iter_getitem__ = None  #207 (line in Coconut source)

class VLVConcat(_coconut_union_VLProperty, _coconut.collections.namedtuple("VLVConcat", ()), _coconut.union_variant, Label):  #208 (line in Coconut source)
    __slots__ = ()  #208 (line in Coconut source)
    _coconut_is_data = True  #208 (line in Coconut source)
    __match_args__ = ()  #208 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #208 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #208 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #208 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #208 (line in Coconut source)
    def __eq__(self, other):  #208 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #208 (line in Coconut source)
    def __hash__(self):  #208 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #208 (line in Coconut source)
    if not TYPE_CHECKING:  #208 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #208 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #208 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #208 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #208 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #208 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #208 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #208 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #208 (line in Coconut source)
        __iter_getitem__ = None  #208 (line in Coconut source)

class VLViewBackground(_coconut_union_VLProperty, _coconut.collections.namedtuple("VLViewBackground", ()), _coconut.union_variant, Label):  #209 (line in Coconut source)
    __slots__ = ()  #209 (line in Coconut source)
    _coconut_is_data = True  #209 (line in Coconut source)
    __match_args__ = ()  #209 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #209 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #209 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #209 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #209 (line in Coconut source)
    def __eq__(self, other):  #209 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #209 (line in Coconut source)
    def __hash__(self):  #209 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #209 (line in Coconut source)
    if not TYPE_CHECKING:  #209 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #209 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #209 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #209 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #209 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #209 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #209 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #209 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #209 (line in Coconut source)
        __iter_getitem__ = None  #209 (line in Coconut source)

class VLWidth(_coconut_union_VLProperty, _coconut.collections.namedtuple("VLWidth", ()), _coconut.union_variant, Label):  #210 (line in Coconut source)
    __slots__ = ()  #210 (line in Coconut source)
    _coconut_is_data = True  #210 (line in Coconut source)
    __match_args__ = ()  #210 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #210 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #210 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #210 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #210 (line in Coconut source)
    def __eq__(self, other):  #210 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #210 (line in Coconut source)
    def __hash__(self):  #210 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #210 (line in Coconut source)
    if not TYPE_CHECKING:  #210 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #210 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #210 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #210 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #210 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #210 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #210 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #210 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #210 (line in Coconut source)
        __iter_getitem__ = None  #210 (line in Coconut source)

if TYPE_CHECKING:  #175 (line in Coconut source)
    VLProperty: _coconut.typing.TypeAlias = VLAlign | VLAutosize | VLBackground | VLBounds | VLCenter | VLColumns | VLConcat | VLConfig | VLData | VLDatasets | VLDescription | VLEncoding | VLFacet | VLHConcat | VLHeight | VLLayer | VLMark | VLName | VLPadding | VLProjection | VLRepeat | VLResolve | VLSelection | VLSpacing | VLSpecification | VLTitle | VLTransform | VLUserMetadata | VLVConcat | VLViewBackground | VLWidth  #175 (line in Coconut source)
else:  #175 (line in Coconut source)
    _coconut_union_VLProperty.__union_variants__ = (VLAlign, VLAutosize, VLBackground, VLBounds, VLCenter, VLColumns, VLConcat, VLConfig, VLData, VLDatasets, VLDescription, VLEncoding, VLFacet, VLHConcat, VLHeight, VLLayer, VLMark, VLName, VLPadding, VLProjection, VLRepeat, VLResolve, VLSelection, VLSpacing, VLSpecification, VLTitle, VLTransform, VLUserMetadata, VLVConcat, VLViewBackground, VLWidth)  #175 (line in Coconut source)
    _coconut_union_VLProperty.__union__ = _coconut_union_VLProperty  #175 (line in Coconut source)
    VLProperty = _coconut_union_VLProperty  #175 (line in Coconut source)

class VegaLite(_coconut.NamedTuple("VegaLite", [("schema", 'str'), ("parts", '_coconut.typing.Sequence[PropertySpec]')])):  #215 (line in Coconut source)
    """A visualization."""  #216 (line in Coconut source)

    __slots__ = ()  #215 (line in Coconut source)
    _coconut_is_data = True  #215 (line in Coconut source)
    __match_args__ = ('schema', 'parts')  #215 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #215 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #215 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #215 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #215 (line in Coconut source)
    def __eq__(self, other):  #215 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #215 (line in Coconut source)
    def __hash__(self):  #215 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #215 (line in Coconut source)
    if not TYPE_CHECKING:  #215 (line in Coconut source)
        schema: str  #215 (line in Coconut source)
        parts: _coconut.typing.Sequence[PropertySpec]  #215 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #215 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #215 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #215 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #215 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #215 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (schema, parts,) = _coconut.data_field_getters(2)  #215 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #215 (line in Coconut source)

    @_coconut_tco  #218 (line in Coconut source)
    def __toJSON__(self) -> Value:  #218 (line in Coconut source)
        return _coconut_tail_call_of(fromVL)(self)  #218 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('schema', 'parts'))  #218 (line in Coconut source)

class EncodingSpec(_coconut.NamedTuple("EncodingSpec", [("name", 'str'), ("spec", 'T.Any')])):  #221 (line in Coconut source)
    """What one channel of the marks (their position, color, …) shows."""  #222 (line in Coconut source)


    __slots__ = ()  #221 (line in Coconut source)
    _coconut_is_data = True  #221 (line in Coconut source)
    __match_args__ = ('name', 'spec')  #221 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #221 (line in Coconut source)
    def __eq__(self, other):  #221 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #221 (line in Coconut source)
    def __hash__(self):  #221 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #221 (line in Coconut source)
    if not TYPE_CHECKING:  #221 (line in Coconut source)
        name: str  #221 (line in Coconut source)
        spec: T.Any  #221 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #221 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #221 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #221 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #221 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #221 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, spec,) = _coconut.data_field_getters(2)  #221 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #221 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'spec'))  #221 (line in Coconut source)

class TransformSpec(_coconut.NamedTuple("TransformSpec", [("spec", 'T.Any')])):  #225 (line in Coconut source)
    """Something that's done to the data before it's shown."""  #226 (line in Coconut source)


    __slots__ = ()  #225 (line in Coconut source)
    _coconut_is_data = True  #225 (line in Coconut source)
    __match_args__ = ('spec',)  #225 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #225 (line in Coconut source)
    def __eq__(self, other):  #225 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #225 (line in Coconut source)
    def __hash__(self):  #225 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #225 (line in Coconut source)
    if not TYPE_CHECKING:  #225 (line in Coconut source)
        spec: T.Any  #225 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #225 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #225 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #225 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #225 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #225 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (spec,) = _coconut.data_field_getters(1)  #225 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #225 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('spec',))  #225 (line in Coconut source)

class ResolveSpec(_coconut.NamedTuple("ResolveSpec", [("name", 'str'), ("spec", 'T.Any')])):  #229 (line in Coconut source)
    """Whether views that are put together share their scales, axes, or legends."""  #230 (line in Coconut source)


    __slots__ = ()  #229 (line in Coconut source)
    _coconut_is_data = True  #229 (line in Coconut source)
    __match_args__ = ('name', 'spec')  #229 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #229 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #229 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #229 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #229 (line in Coconut source)
    def __eq__(self, other):  #229 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #229 (line in Coconut source)
    def __hash__(self):  #229 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #229 (line in Coconut source)
    if not TYPE_CHECKING:  #229 (line in Coconut source)
        name: str  #229 (line in Coconut source)
        spec: T.Any  #229 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #229 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #229 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #229 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #229 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #229 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, spec,) = _coconut.data_field_getters(2)  #229 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #229 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'spec'))  #229 (line in Coconut source)

class SelectSpec(_coconut.NamedTuple("SelectSpec", [("name", 'str'), ("spec", 'T.Any')])):  #233 (line in Coconut source)
    """A selection, with its name."""  #234 (line in Coconut source)


    __slots__ = ()  #233 (line in Coconut source)
    _coconut_is_data = True  #233 (line in Coconut source)
    __match_args__ = ('name', 'spec')  #233 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #233 (line in Coconut source)
    def __eq__(self, other):  #233 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #233 (line in Coconut source)
    def __hash__(self):  #233 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #233 (line in Coconut source)
    if not TYPE_CHECKING:  #233 (line in Coconut source)
        name: str  #233 (line in Coconut source)
        spec: T.Any  #233 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #233 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #233 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #233 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #233 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #233 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, spec,) = _coconut.data_field_getters(2)  #233 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #233 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'spec'))  #233 (line in Coconut source)

class ConfigureSpec(_coconut.NamedTuple("ConfigureSpec", [("name", 'str'), ("spec", 'T.Any')])):  #237 (line in Coconut source)
    """A setting for the whole visualization."""  #238 (line in Coconut source)


    __slots__ = ()  #237 (line in Coconut source)
    _coconut_is_data = True  #237 (line in Coconut source)
    __match_args__ = ('name', 'spec')  #237 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #237 (line in Coconut source)
    def __eq__(self, other):  #237 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #237 (line in Coconut source)
    def __hash__(self):  #237 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #237 (line in Coconut source)
    if not TYPE_CHECKING:  #237 (line in Coconut source)
        name: str  #237 (line in Coconut source)
        spec: T.Any  #237 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #237 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #237 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #237 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #237 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #237 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, spec,) = _coconut.data_field_getters(2)  #237 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #237 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'spec'))  #237 (line in Coconut source)

def vlSchema(  #241 (line in Coconut source)
    major: int,  #242 (line in Coconut source)
    minor: Maybe[int]=nothing,  #243 (line in Coconut source)
    micro: Maybe[int]=nothing,  #244 (line in Coconut source)
    extra: Maybe[str]=nothing  #245 (line in Coconut source)
    ) -> str:  #246 (line in Coconut source)
    """
    vlSchema :: Natural -> Maybe Natural -> Maybe Natural -> Maybe Text -> Text
    -- the address of a version of Vega-Lite's schema

        vlSchema(4, Just(17))  # "https://vega.github.io/schema/vega-lite/v4.17.json"
    """  #252 (line in Coconut source)
    version = ".".join([str(n) for n in (major, *minor, *micro)])  #253 (line in Coconut source)
    return f"https://vega.github.io/schema/vega-lite/v{version}{''.join(extra)}.json"  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vlSchema)  #241 (line in Coconut source)


vlSchema2: str = vlSchema(2)  #257 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #257 (line in Coconut source)

vlSchema3: str = vlSchema(3)  #259 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #259 (line in Coconut source)

vlSchema4: str = vlSchema(4)  #261 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #261 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def toVegaLite(parts: _coconut.typing.Sequence[PropertySpec]) -> VegaLite:  #264 (line in Coconut source)
    """
    toVegaLite :: [PropertySpec] -> VegaLite
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of(toVegaLiteSchema)(vlSchema4, parts)  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toVegaLite)  #264 (line in Coconut source)


def toVegaLiteSchema(schema: str, parts: _coconut.typing.Sequence[PropertySpec]) -> VegaLite:  #271 (line in Coconut source)
    """
    toVegaLiteSchema :: Text -> [PropertySpec] -> VegaLite
    """  #274 (line in Coconut source)
    return VegaLite(schema, parts)  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toVegaLiteSchema)  #271 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def fromVL(visualization: VegaLite) -> Value:  #278 (line in Coconut source)
    """
    fromVL :: VegaLite -> VLSpec
    -- its JSON, which anything that shows Vega-Lite takes
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of(toJSON)(  #283 (line in Coconut source)
        frozendict([("$schema", visualization.schema), *_by_label(visualization.parts)]))  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromVL)  #278 (line in Coconut source)


def _by_label(parts: _coconut.typing.Sequence[PropertySpec]) -> _coconut.typing.Sequence[Pair]:  #288 (line in Coconut source)
    return [(T.cast(T.Any, toJSON(part)).text, spec) for part, spec in parts]  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_label)  #288 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def asSpec(parts: _coconut.typing.Sequence[PropertySpec]) -> Value:  #292 (line in Coconut source)
    """
    asSpec :: [PropertySpec] -> VLSpec
    -- one of several views, for layer, vConcat, and so on
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(toJSON)(frozendict(_by_label(parts)))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asSpec)  #292 (line in Coconut source)


def specification(spec: Value) -> PropertySpec:  #300 (line in Coconut source)
    """
    specification :: VLSpec -> PropertySpec
    -- the view that's repeated, by facet or repeat
    """  #304 (line in Coconut source)
    return (VLSpecification(), spec)  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(specification)  #300 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #308 (line in Coconut source)

def newer(x: _coconut_typevar_A_0, rest: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> T.List[_coconut_typevar_A_0]:  #308 (line in Coconut source)
    """
    Something before the rest of a list. Every function that makes a spec takes the
    rest last, as Haskell's do, or can be put into a list with others.
    """  #312 (line in Coconut source)
    return [x, *rest]  #313 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(newer)  #308 (line in Coconut source)

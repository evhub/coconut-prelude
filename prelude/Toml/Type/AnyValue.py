#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x905e41d

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Toml/Type/AnyValue.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Toml.Type.AnyValue (the tomland package): what's in a Value, if it has the
right type.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import asTypeOf  #8 (line in Coconut source)
from prelude.base.foldable import traverse  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
import prelude.Data.Time as Time  #11 (line in Coconut source)
from prelude.Toml.Type.Value import AnyValue  #12 (line in Coconut source)
from prelude.Toml.Type.Value import Array  #12 (line in Coconut source)
from prelude.Toml.Type.Value import Bool  #12 (line in Coconut source)
from prelude.Toml.Type.Value import Day  #12 (line in Coconut source)
from prelude.Toml.Type.Value import Double  #12 (line in Coconut source)
from prelude.Toml.Type.Value import Hours  #12 (line in Coconut source)
from prelude.Toml.Type.Value import Integer  #12 (line in Coconut source)
from prelude.Toml.Type.Value import Local  #12 (line in Coconut source)
from prelude.Toml.Type.Value import TArray  #12 (line in Coconut source)
from prelude.Toml.Type.Value import TBool  #12 (line in Coconut source)
from prelude.Toml.Type.Value import TDay  #12 (line in Coconut source)
from prelude.Toml.Type.Value import TDouble  #12 (line in Coconut source)
from prelude.Toml.Type.Value import THours  #12 (line in Coconut source)
from prelude.Toml.Type.Value import TInteger  #12 (line in Coconut source)
from prelude.Toml.Type.Value import TLocal  #12 (line in Coconut source)
from prelude.Toml.Type.Value import TText  #12 (line in Coconut source)
from prelude.Toml.Type.Value import TValue  #12 (line in Coconut source)
from prelude.Toml.Type.Value import TZoned  #12 (line in Coconut source)
from prelude.Toml.Type.Value import Text  #12 (line in Coconut source)
from prelude.Toml.Type.Value import Value  #12 (line in Coconut source)
from prelude.Toml.Type.Value import Zoned  #12 (line in Coconut source)
from prelude.Toml.Type.Value import valueType  #12 (line in Coconut source)


class TomlMatchError(_coconut.NamedTuple("TomlMatchError", [("valueExpected", 'TValue'), ("valueActual", 'AnyValue')])):  #38 (line in Coconut source)
    """
    data MatchError = MatchError {valueExpected :: TValue, valueActual :: AnyValue}
    """  #41 (line in Coconut source)


    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('valueExpected', 'valueActual')  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        valueExpected: TValue  #38 (line in Coconut source)
        valueActual: AnyValue  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (valueExpected, valueActual,) = _coconut.data_field_getters(2)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('valueExpected', 'valueActual'))  #38 (line in Coconut source)

@_coconut_tco  #44 (line in Coconut source)
def mkMatchError(expected: TValue, v: Value) -> Either[TomlMatchError, T.Any]:  #44 (line in Coconut source)
    """
    mkMatchError :: TValue -> Value t -> Either MatchError a
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of(Left)(TomlMatchError(expected, v))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkMatchError)  #44 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def matchBool(v: Value) -> Either[TomlMatchError, bool]:  #51 (line in Coconut source)
    """
    matchBool :: Value t -> Either MatchError Bool
    """  #54 (line in Coconut source)
    if (isinstance)(v, Bool):  #55 (line in Coconut source)
        return _coconut_tail_call_of(Right)(v.value)  #55 (line in Coconut source)
    return _coconut_tail_call_of(mkMatchError)(TBool(), v)  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchBool)  #51 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def matchInteger(v: Value) -> Either[TomlMatchError, int]:  #58 (line in Coconut source)
    """
    matchInteger :: Value t -> Either MatchError Integer
    """  #61 (line in Coconut source)
    if (isinstance)(v, Integer):  #62 (line in Coconut source)
        return _coconut_tail_call_of(Right)(v.value)  #62 (line in Coconut source)
    return _coconut_tail_call_of(mkMatchError)(TInteger(), v)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchInteger)  #58 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def matchDouble(v: Value) -> Either[TomlMatchError, float]:  #65 (line in Coconut source)
    """
    matchDouble :: Value t -> Either MatchError Double
    """  #68 (line in Coconut source)
    if (isinstance)(v, Double):  #69 (line in Coconut source)
        return _coconut_tail_call_of(Right)(v.value)  #69 (line in Coconut source)
    return _coconut_tail_call_of(mkMatchError)(TDouble(), v)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchDouble)  #65 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def matchText(v: Value) -> Either[TomlMatchError, str]:  #72 (line in Coconut source)
    """
    matchText :: Value t -> Either MatchError Text
    """  #75 (line in Coconut source)
    if (isinstance)(v, Text):  #76 (line in Coconut source)
        return _coconut_tail_call_of(Right)(v.value)  #76 (line in Coconut source)
    return _coconut_tail_call_of(mkMatchError)(TText(), v)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchText)  #72 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def matchZoned(v: Value) -> Either[TomlMatchError, Time.ZonedTime]:  #79 (line in Coconut source)
    """
    matchZoned :: Value t -> Either MatchError ZonedTime
    """  #82 (line in Coconut source)
    if (isinstance)(v, Zoned):  #83 (line in Coconut source)
        return _coconut_tail_call_of(Right)(v.value)  #83 (line in Coconut source)
    return _coconut_tail_call_of(mkMatchError)(TZoned(), v)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchZoned)  #79 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def matchLocal(v: Value) -> Either[TomlMatchError, Time.LocalTime]:  #86 (line in Coconut source)
    """
    matchLocal :: Value t -> Either MatchError LocalTime
    """  #89 (line in Coconut source)
    if (isinstance)(v, Local):  #90 (line in Coconut source)
        return _coconut_tail_call_of(Right)(v.value)  #90 (line in Coconut source)
    return _coconut_tail_call_of(mkMatchError)(TLocal(), v)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchLocal)  #86 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def matchDay(v: Value) -> Either[TomlMatchError, Time.Day]:  #93 (line in Coconut source)
    """
    matchDay :: Value t -> Either MatchError Day
    """  #96 (line in Coconut source)
    if (isinstance)(v, Day):  #97 (line in Coconut source)
        return _coconut_tail_call_of(Right)(v.value)  #97 (line in Coconut source)
    return _coconut_tail_call_of(mkMatchError)(TDay(), v)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchDay)  #93 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def matchHours(v: Value) -> Either[TomlMatchError, Time.TimeOfDay]:  #100 (line in Coconut source)
    """
    matchHours :: Value t -> Either MatchError TimeOfDay
    """  #103 (line in Coconut source)
    if (isinstance)(v, Hours):  #104 (line in Coconut source)
        return _coconut_tail_call_of(Right)(v.value)  #104 (line in Coconut source)
    return _coconut_tail_call_of(mkMatchError)(THours(), v)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchHours)  #100 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def matchArray(  #107 (line in Coconut source)
    func: _coconut.typing.Callable[[AnyValue], Either[TomlMatchError, T.Any]],  #108 (line in Coconut source)
    v: Value  #109 (line in Coconut source)
    ) -> Either[TomlMatchError, T.List[T.Any]]:  #110 (line in Coconut source)
    """
    matchArray :: (AnyValue -> Either MatchError a) -> Value t -> Either MatchError [a]
    """  #113 (line in Coconut source)
    if (isinstance)(v, Array):  #116 (line in Coconut source)
        return _coconut_tail_call_of((asTypeOf))(traverse(func, list(v.value)), Right([]))  #115 (line in Coconut source)
    return _coconut_tail_call_of(mkMatchError)(TArray(), v)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchArray)  #107 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def toMArray(values: _coconut.typing.Iterable[AnyValue]) -> Either[TomlMatchError, Value]:  #121 (line in Coconut source)
    """
    toMArray :: [AnyValue] -> Either MatchError (Value 'TArray)
    -- they have to have the same type
    """  #125 (line in Coconut source)
    items = tuple(values)  #126 (line in Coconut source)
    others = [v for v in items if type(v) is not type(items[0])]  #127 (line in Coconut source)
    if others:  #129 (line in Coconut source)
        return _coconut_tail_call_of(mkMatchError)(valueType(items[0]), others[0])  #129 (line in Coconut source)
    return _coconut_tail_call_of(Right)(Array(items))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toMArray)  #121 (line in Coconut source)


__all__ = [  #133 (line in Coconut source)
    "TomlMatchError",  #134 (line in Coconut source)
    "mkMatchError",  #135 (line in Coconut source)
    "matchBool",  #136 (line in Coconut source)
    "matchInteger",  #137 (line in Coconut source)
    "matchDouble",  #138 (line in Coconut source)
    "matchText",  #139 (line in Coconut source)
    "matchZoned",  #140 (line in Coconut source)
    "matchLocal",  #141 (line in Coconut source)
    "matchDay",  #142 (line in Coconut source)
    "matchHours",  #143 (line in Coconut source)
    "matchArray",  #144 (line in Coconut source)
    "toMArray"]  #145 (line in Coconut source)

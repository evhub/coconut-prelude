#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf2b9da67

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../prelude-source/Toml/Type/Printer.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Toml.Type.Printer (the tomland package): writing TOML.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



import json as _json  #5 (line in Coconut source)
import math as _math  #6 (line in Coconut source)
import re as _re  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #8 (line in Coconut source)

from prelude.base.show import show  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import Ordering  #11 (line in Coconut source)
from prelude.Data.List import sortBy  #12 (line in Coconut source)
from prelude.Data.Ord import compare  #13 (line in Coconut source)
from prelude.Data.Time import ZonedTime  #14 (line in Coconut source)
from prelude.Data.Time.Format import defaultTimeLocale  #15 (line in Coconut source)
from prelude.Data.Time.Format import formatTime  #15 (line in Coconut source)
from prelude.Toml.Type.Key import Key  #16 (line in Coconut source)
from prelude.Toml.Type.PrefixTree import Branch  #17 (line in Coconut source)
from prelude.Toml.Type.PrefixTree import Leaf  #17 (line in Coconut source)
from prelude.Toml.Type.PrefixTree import PrefixMap  #17 (line in Coconut source)
from prelude.Toml.Type.PrefixTree import PrefixTree  #17 (line in Coconut source)
from prelude.Toml.Type.TOML import TOML  #18 (line in Coconut source)
from prelude.Toml.Type.Value import AnyValue  #19 (line in Coconut source)
from prelude.Toml.Type.Value import Array  #19 (line in Coconut source)
from prelude.Toml.Type.Value import Bool  #19 (line in Coconut source)
from prelude.Toml.Type.Value import Double  #19 (line in Coconut source)
from prelude.Toml.Type.Value import Text  #19 (line in Coconut source)
from prelude.Toml.Type.Value import Zoned  #19 (line in Coconut source)


class _coconut_union_Lines(_coconut.union_base):  #22 (line in Coconut source)
    """
    data Lines = OneLine | MultiLine
    -- how to write an array
    """  #26 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    if TYPE_CHECKING:  #22 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[OneLine], _coconut.typing.Type[MultiLine]], ...]]'  #22 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Lines]]'  #22 (line in Coconut source)
    else:  #22 (line in Coconut source)
        _coconut_union_variants = ('OneLine', 'MultiLine')  #22 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Lines'))(_coconut_union_Lines)  #22 (line in Coconut source)
class OneLine(_coconut_union_Lines, _coconut.collections.namedtuple("OneLine", ()), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ()  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)

class MultiLine(_coconut_union_Lines, _coconut.collections.namedtuple("MultiLine", ()), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ()  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)



if TYPE_CHECKING:  #22 (line in Coconut source)
    Lines = OneLine | MultiLine  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    _coconut_union_Lines.__union_variants__ = (OneLine, MultiLine)  #22 (line in Coconut source)
    _coconut_union_Lines.__union__ = _coconut_union_Lines  #22 (line in Coconut source)
    Lines = _coconut_union_Lines  #22 (line in Coconut source)

class PrintOptions(_coconut.typing.NamedTuple("PrintOptions", [("printOptionsSorting", 'Maybe[_coconut.typing.Callable[[Key, Key], Ordering]]'), ("printOptionsIndent", 'int'), ("printOptionsLines", 'Lines')])):  #31 (line in Coconut source)
    """
    data PrintOptions = PrintOptions
        { printOptionsSorting :: Maybe (Key -> Key -> Ordering)
        , printOptionsIndent :: Int
        , printOptionsLines :: Lines
        }
    -- keys are in the order that they were added in if the sorting is Nothing
    """  #43 (line in Coconut source)


#: defaultOptions :: PrintOptions
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('printOptionsSorting', 'printOptionsIndent', 'printOptionsLines')  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        printOptionsSorting: Maybe[_coconut.typing.Callable[[Key, Key], Ordering]]  #31 (line in Coconut source)
        printOptionsIndent: int  #31 (line in Coconut source)
        printOptionsLines: Lines  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (printOptionsSorting, printOptionsIndent, printOptionsLines,) = _coconut.data_field_getters(3)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    def __new__(cls,  #31 (line in Coconut source)
        printOptionsSorting: Maybe[_coconut.typing.Callable[[Key, Key], Ordering]]=Just(compare),  #32 (line in Coconut source)
        printOptionsIndent: int=2,  #33 (line in Coconut source)
        printOptionsLines: Lines=OneLine()):  #34 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (printOptionsSorting, printOptionsIndent, printOptionsLines))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #31 (line in Coconut source)
        _field_defaults = {"printOptionsSorting": __new__.__defaults__[0], "printOptionsIndent": __new__.__defaults__[1], "printOptionsLines": __new__.__defaults__[2]}  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('printOptionsSorting', 'printOptionsIndent', 'printOptionsLines'))  #31 (line in Coconut source)

defaultOptions = PrintOptions()  #47 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def pretty(toml: TOML) -> str:  #50 (line in Coconut source)
    """
    pretty :: TOML -> Text
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(prettyOptions)(defaultOptions, toml)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pretty)  #50 (line in Coconut source)


def prettyOptions(options: PrintOptions, toml: TOML) -> str:  #57 (line in Coconut source)
    """
    prettyOptions :: PrintOptions -> TOML -> Text
    """  #60 (line in Coconut source)
    return "".join((line + "\n" for line in (dropwhile)((_coconut.operator.not_), _toml_lines(options, 0, (), toml))))  #61 (line in Coconut source)


#: A piece of a key that doesn't need quotes.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyOptions)  #57 (line in Coconut source)


_bare = _re.compile("[A-Za-z0-9_-]+")  #65 (line in Coconut source)


def prettyKey(key: Key) -> str:  #68 (line in Coconut source)
    """
    prettyKey :: Key -> Text
    -- with quotes around the pieces that need them
    """  #72 (line in Coconut source)
    return ".".join((piece if _bare.fullmatch(piece) else _quoted(piece) for piece in key.unKey))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyKey)  #68 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def _quoted(text: str) -> str:  #76 (line in Coconut source)
    """A basic string. TOML's escapes are JSON's, except that it doesn't allow a DEL."""  #77 (line in Coconut source)
    return _coconut_tail_call_of(_json.dumps(text, ensure_ascii=False).replace)("\x7f", "\\u007F")  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quoted)  #76 (line in Coconut source)


def _toml_lines(options: PrintOptions, depth: int, prefix: T.Tuple[str, ...], toml: TOML) -> T.List[str]:  #81 (line in Coconut source)
    return [*(  #82 (line in Coconut source)
            _indented(options, depth, f"{prettyKey(k)} = {_value(options, v)}")  #84 (line in Coconut source)
            for k, v in _ordered(options, toml.tomlPairs)),  #85 (line in Coconut source)
        *_tables(options, depth, prefix, toml.tomlTables), *(  #87 (line in Coconut source)
            line  #89 (line in Coconut source)
            for k, tables in _ordered(options, toml.tomlTableArrays)  #90 (line in Coconut source)
            for table in tables  #91 (line in Coconut source)
            for line in _section(options, depth, "[[{}]]", (*prefix, *k.unKey), table, frozendict()))]  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_toml_lines)  #81 (line in Coconut source)


def _tables(options: PrintOptions, depth: int, prefix: T.Tuple[str, ...], trees: PrefixMap[TOML]) -> T.List[str]:  #97 (line in Coconut source)
    return [  #98 (line in Coconut source)
        line  #99 (line in Coconut source)
        for _, tree in _ordered(options, {Key((p,)): t for p, t in trees.items()})  #100 (line in Coconut source)
        for line in _tree(options, depth, prefix, tree)]  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tables)  #97 (line in Coconut source)


if TYPE_CHECKING:  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    def _tree(options: PrintOptions, depth: int, prefix: T.Tuple[str, ...], tree: PrefixTree[TOML]) -> T.List[str]:  #105 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #105 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(options: PrintOptions, depth: int, prefix: T.Tuple[str, ...], tree: PrefixTree[TOML]) -> None:  #105 (line in Coconut source)
        if _coconut.isinstance(tree, _coconut.unhandled_data_type(Leaf, 2)[0] or Leaf) or _coconut.isinstance(tree, _coconut.unhandled_data_type(Branch, 3)[0] or Branch):  #105 (line in Coconut source)
            pass  #105 (line in Coconut source)
        else:  #105 (line in Coconut source)
            _coconut.match_must_be_total(tree)  #105 (line in Coconut source)

else:  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    @_coconut_match_params('4 options, depth, prefix, tree', {"options": 'PrintOptions', "depth": 'int', "prefix": 'T.Tuple[str, ...]', "tree": 'PrefixTree[TOML]', "return": 'T.List[str]'})  #106 (line in Coconut source)
    def _tree(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #105 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #105 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #105 (line in Coconut source)

        if TYPE_CHECKING:  #105 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #105 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #105 (line in Coconut source)
        if not _coconut_match_check_0:  #107 (line in Coconut source)
            if TYPE_CHECKING:  #107 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_sentinel  #107 (line in Coconut source)
                _coconut_match_set_name_depth = _coconut_sentinel  #107 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_sentinel  #107 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #107 (line in Coconut source)
                _coconut_match_set_name_toml = _coconut_sentinel  #107 (line in Coconut source)
                options = _coconut_sentinel  #107 (line in Coconut source)
                depth = _coconut_sentinel  #107 (line in Coconut source)
                prefix = _coconut_sentinel  #107 (line in Coconut source)
                k = _coconut_sentinel  #107 (line in Coconut source)
                toml = _coconut_sentinel  #107 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("options" not in _coconut_match_kwargs) and ("depth" not in _coconut_match_kwargs) and ("prefix" not in _coconut_match_kwargs):  #107 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_args[0]  #107 (line in Coconut source)
                _coconut_match_set_name_depth = _coconut_match_args[1]  #107 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_match_args[2]  #107 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[3]  #107 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Leaf):  #107 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Leaf, 'Leaf', 2)  # type: _coconut_matched_fields  #107 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #107 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_1[0]  #107 (line in Coconut source)
                        _coconut_match_set_name_toml = _coconut_match_temp_1[1]  #107 (line in Coconut source)
                        if not _coconut_match_kwargs:  #107 (line in Coconut source)
                            _coconut_match_check_0 = True  #107 (line in Coconut source)
            if _coconut_match_check_0:  #107 (line in Coconut source)
                options = _coconut_match_set_name_options  #107 (line in Coconut source)
                depth = _coconut_match_set_name_depth  #107 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #107 (line in Coconut source)
                k = _coconut_match_set_name_k  #107 (line in Coconut source)
                toml = _coconut_match_set_name_toml  #107 (line in Coconut source)

                return _coconut_tail_call_of(_section)(options, depth, "[{}]", (*prefix, *k.unKey), toml, frozendict())  #108 (line in Coconut source)

        if not _coconut_match_check_0:  #109 (line in Coconut source)
            if TYPE_CHECKING:  #109 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #109 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_sentinel  #109 (line in Coconut source)
                _coconut_match_set_name_depth = _coconut_sentinel  #109 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_sentinel  #109 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #109 (line in Coconut source)
                _coconut_match_set_name_toml = _coconut_sentinel  #109 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_sentinel  #109 (line in Coconut source)
                options = _coconut_sentinel  #109 (line in Coconut source)
                depth = _coconut_sentinel  #109 (line in Coconut source)
                prefix = _coconut_sentinel  #109 (line in Coconut source)
                k = _coconut_sentinel  #109 (line in Coconut source)
                toml = _coconut_sentinel  #109 (line in Coconut source)
                children = _coconut_sentinel  #109 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("options" not in _coconut_match_kwargs) and ("depth" not in _coconut_match_kwargs) and ("prefix" not in _coconut_match_kwargs):  #109 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_args[0]  #109 (line in Coconut source)
                _coconut_match_set_name_depth = _coconut_match_args[1]  #109 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_match_args[2]  #109 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[3]  #109 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Branch):  #109 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Branch, 'Branch', 3)  # type: _coconut_matched_fields  #109 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #109 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_3[0]  #109 (line in Coconut source)
                        _coconut_match_set_name_toml = _coconut_match_temp_3[1]  #109 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_3[2]  #109 (line in Coconut source)
                        if not _coconut_match_kwargs:  #109 (line in Coconut source)
                            _coconut_match_check_0 = True  #109 (line in Coconut source)
            if _coconut_match_check_0:  #109 (line in Coconut source)
                options = _coconut_match_set_name_options  #109 (line in Coconut source)
                depth = _coconut_match_set_name_depth  #109 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #109 (line in Coconut source)
                k = _coconut_match_set_name_k  #109 (line in Coconut source)
                toml = _coconut_match_set_name_toml  #109 (line in Coconut source)
                children = _coconut_match_set_name_children  #109 (line in Coconut source)

                return _coconut_tail_call_of(_section)(  #110 (line in Coconut source)
                    options, depth, "[{}]", (*prefix, *k.unKey), toml.x if (isinstance)(toml, Just) else TOML(), children)  #111 (line in Coconut source)



        if _coconut_match_check_0 is False:  #105 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tree:', _coconut_match_args, _coconut_match_kwargs)  #105 (line in Coconut source)




def _section(  #115 (line in Coconut source)
    options: PrintOptions, depth: int, heading: str, name: T.Tuple[str, ...], toml: TOML, children: PrefixMap[TOML]  #116 (line in Coconut source)
    ) -> T.List[str]:  #117 (line in Coconut source)
    """A table and the tables in it, after a blank line."""  #118 (line in Coconut source)
    return [  #119 (line in Coconut source)
        "",  #120 (line in Coconut source)
        _indented(options, depth, heading.format(prettyKey(Key(name)))), *(  #121 (line in Coconut source)
            (dropwhile)((_coconut.operator.not_),  #124 (line in Coconut source)
            _toml_lines(options, depth + 1, name, toml) + _tables(options, depth + 1, name, children)))]  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_section)  #115 (line in Coconut source)


def _indented(options: PrintOptions, depth: int, line: str) -> str:  #129 (line in Coconut source)
    return " " * (depth * options.printOptionsIndent) + line  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indented)  #129 (line in Coconut source)


if TYPE_CHECKING:  #132 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #132 (line in Coconut source)
    @_coconut_tco  #132 (line in Coconut source)
    def _ordered(options: PrintOptions, items: T.Mapping[Key, _coconut_typevar_A_0]) -> T.List[(_coconut.typing.Tuple[Key, _coconut_typevar_A_0])]:  #132 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #132 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(options: PrintOptions, items: T.Mapping[Key, _coconut_typevar_A_0]) -> None:  #132 (line in Coconut source)
        if _coconut.isinstance(options, PrintOptions):  #132 (line in Coconut source)
            _coconut_exhaustiveness_field_0 = options[0]  #132 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #132 (line in Coconut source)
                pass  #132 (line in Coconut source)
            else:  #132 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #132 (line in Coconut source)
        else:  #132 (line in Coconut source)
            _coconut.match_must_be_total(options)  #132 (line in Coconut source)

else:  #132 (line in Coconut source)
    @_coconut_tco  #132 (line in Coconut source)
    @_coconut_match_params('1 options, items', {"options": 'PrintOptions'})  #133 (line in Coconut source)
    def _ordered(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #132 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #132 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #132 (line in Coconut source)

        if TYPE_CHECKING:  #132 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #132 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #132 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #132 (line in Coconut source)
        if not _coconut_match_check_1:  #134 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #134 (line in Coconut source)
            if TYPE_CHECKING:  #134 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #134 (line in Coconut source)
                items = _coconut_sentinel  #134 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #134 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #134 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, PrintOptions):  #134 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is PrintOptions and _coconut.len(_coconut_match_temp_4) == 3 else _coconut_match_data_fields(_coconut_match_temp_4, PrintOptions, 'PrintOptions', 3)  #134 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_match_temp_5  #134 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #134 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6[0]  #134 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_7, Nothing):  #134 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #134 (line in Coconut source)
                            if _coconut_match_temp_8 is not None:  #134 (line in Coconut source)
                                if not _coconut_match_kwargs:  #134 (line in Coconut source)
                                    _coconut_match_check_1 = True  #134 (line in Coconut source)
            if _coconut_match_check_1:  #134 (line in Coconut source)
                items = _coconut_match_set_name_items  #134 (line in Coconut source)

                return list(items.items())  #134 (line in Coconut source)

        if not _coconut_match_check_1:  #135 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #135 (line in Coconut source)
            if TYPE_CHECKING:  #135 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #135 (line in Coconut source)
                _coconut_match_set_name_sorter = _coconut_sentinel  #135 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #135 (line in Coconut source)
                sorter = _coconut_sentinel  #135 (line in Coconut source)
                items = _coconut_sentinel  #135 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #135 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #135 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #135 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, PrintOptions):  #135 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is PrintOptions and _coconut.len(_coconut_match_temp_9) == 3 else _coconut_match_data_fields(_coconut_match_temp_9, PrintOptions, 'PrintOptions', 3)  #135 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_match_temp_10  #135 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #135 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_11[0]  #135 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_12, Just):  #135 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Just, 'Just', 1)  # type: _coconut_matched_fields  #135 (line in Coconut source)
                            if _coconut_match_temp_13 is not None:  #135 (line in Coconut source)
                                _coconut_match_set_name_sorter = _coconut_match_temp_13[0]  #135 (line in Coconut source)
                                if not _coconut_match_kwargs:  #135 (line in Coconut source)
                                    _coconut_match_check_1 = True  #135 (line in Coconut source)
            if _coconut_match_check_1:  #135 (line in Coconut source)
                sorter = _coconut_match_set_name_sorter  #135 (line in Coconut source)
                items = _coconut_match_set_name_items  #135 (line in Coconut source)

                return _coconut_tail_call_of(sortBy)(lambda x, y: sorter(x[0], y[0]), items.items())  #135 (line in Coconut source)



        if _coconut_match_check_1 is False:  #132 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _ordered[A]:', _coconut_match_args, _coconut_match_kwargs)  #132 (line in Coconut source)




if TYPE_CHECKING:  #138 (line in Coconut source)
    @_coconut_tco  #138 (line in Coconut source)
    def _value(options: PrintOptions, v: AnyValue) -> str:  #138 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #138 (line in Coconut source)
else:  #138 (line in Coconut source)
    @_coconut_tco  #138 (line in Coconut source)
    @_coconut_match_params('0 options, v', {"options": 'PrintOptions', "v": 'AnyValue', "return": 'str'})  #139 (line in Coconut source)
    def _value(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #138 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #138 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #138 (line in Coconut source)

        if TYPE_CHECKING:  #138 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #138 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #138 (line in Coconut source)
        if not _coconut_match_check_2:  #140 (line in Coconut source)
            if TYPE_CHECKING:  #140 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #140 (line in Coconut source)
                b = _coconut_sentinel  #140 (line in Coconut source)
            if _coconut_match_args_len == 2:  #140 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #140 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Bool):  #140 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Bool, 'Bool', 1)  # type: _coconut_matched_fields  #140 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #140 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_15[0]  #140 (line in Coconut source)
                        if not _coconut_match_kwargs:  #140 (line in Coconut source)
                            _coconut_match_check_2 = True  #140 (line in Coconut source)
            if _coconut_match_check_2:  #140 (line in Coconut source)
                b = _coconut_match_set_name_b  #140 (line in Coconut source)

                return "true" if b else "false"  #140 (line in Coconut source)

        if not _coconut_match_check_2:  #141 (line in Coconut source)
            if TYPE_CHECKING:  #141 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #141 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #141 (line in Coconut source)
                x = _coconut_sentinel  #141 (line in Coconut source)
            if _coconut_match_args_len == 2:  #141 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #141 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Double):  #141 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Double, 'Double', 1)  # type: _coconut_matched_fields  #141 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #141 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_17[0]  #141 (line in Coconut source)
                        if not _coconut_match_kwargs:  #141 (line in Coconut source)
                            _coconut_match_check_2 = True  #141 (line in Coconut source)
            if _coconut_match_check_2:  #141 (line in Coconut source)
                x = _coconut_match_set_name_x  #141 (line in Coconut source)

                if _math.isnan(x):  #141 (line in Coconut source)
                    return "nan"  #141 (line in Coconut source)
                if _math.isinf(x):  #141 (line in Coconut source)
                    return ("inf" if x > 0 else "-inf")  #141 (line in Coconut source)
                return _coconut_tail_call_of(show)(x)  #141 (line in Coconut source)

        if not _coconut_match_check_2:  #142 (line in Coconut source)
            if TYPE_CHECKING:  #142 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #142 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #142 (line in Coconut source)
                s = _coconut_sentinel  #142 (line in Coconut source)
            if _coconut_match_args_len == 2:  #142 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #142 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Text):  #142 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Text, 'Text', 1)  # type: _coconut_matched_fields  #142 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #142 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_19[0]  #142 (line in Coconut source)
                        if not _coconut_match_kwargs:  #142 (line in Coconut source)
                            _coconut_match_check_2 = True  #142 (line in Coconut source)
            if _coconut_match_check_2:  #142 (line in Coconut source)
                s = _coconut_match_set_name_s  #142 (line in Coconut source)

                return _coconut_tail_call_of(_quoted)(s)  #142 (line in Coconut source)

        if not _coconut_match_check_2:  #143 (line in Coconut source)
            if TYPE_CHECKING:  #143 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #143 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #143 (line in Coconut source)
                t = _coconut_sentinel  #143 (line in Coconut source)
            if _coconut_match_args_len == 2:  #143 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #143 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Zoned):  #143 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Zoned, 'Zoned', 1)  # type: _coconut_matched_fields  #143 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #143 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_21[0]  #143 (line in Coconut source)
                        if not _coconut_match_kwargs:  #143 (line in Coconut source)
                            _coconut_match_check_2 = True  #143 (line in Coconut source)
            if _coconut_match_check_2:  #143 (line in Coconut source)
                t = _coconut_match_set_name_t  #143 (line in Coconut source)

                return _coconut_tail_call_of(_zoned)(t)  #143 (line in Coconut source)

        if not _coconut_match_check_2:  #144 (line in Coconut source)
            if TYPE_CHECKING:  #144 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #144 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_sentinel  #144 (line in Coconut source)
                _coconut_match_set_name_vs = _coconut_sentinel  #144 (line in Coconut source)
                options = _coconut_sentinel  #144 (line in Coconut source)
                vs = _coconut_sentinel  #144 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("options" not in _coconut_match_kwargs):  #144 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_args[0]  #144 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #144 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Array):  #144 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Array, 'Array', 1)  # type: _coconut_matched_fields  #144 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #144 (line in Coconut source)
                        _coconut_match_set_name_vs = _coconut_match_temp_23[0]  #144 (line in Coconut source)
                        if not _coconut_match_kwargs:  #144 (line in Coconut source)
                            _coconut_match_check_2 = True  #144 (line in Coconut source)
            if _coconut_match_check_2:  #144 (line in Coconut source)
                options = _coconut_match_set_name_options  #144 (line in Coconut source)
                vs = _coconut_match_set_name_vs  #144 (line in Coconut source)
                if (isinstance)(options.printOptionsLines, OneLine):  #144 (line in Coconut source)

                    return "[" + ", ".join(map(_coconut_partial(_value, options), vs)) + "]"  #145 (line in Coconut source)
                else:  #144 (line in Coconut source)
                    _coconut_match_check_2 = False  #144 (line in Coconut source)

        if not _coconut_match_check_2:  #146 (line in Coconut source)
            if TYPE_CHECKING:  #146 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #146 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_sentinel  #146 (line in Coconut source)
                _coconut_match_set_name_vs = _coconut_sentinel  #146 (line in Coconut source)
                options = _coconut_sentinel  #146 (line in Coconut source)
                vs = _coconut_sentinel  #146 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("options" not in _coconut_match_kwargs):  #146 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_args[0]  #146 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1]  #146 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Array):  #146 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Array, 'Array', 1)  # type: _coconut_matched_fields  #146 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #146 (line in Coconut source)
                        _coconut_match_set_name_vs = _coconut_match_temp_25[0]  #146 (line in Coconut source)
                        if not _coconut_match_kwargs:  #146 (line in Coconut source)
                            _coconut_match_check_2 = True  #146 (line in Coconut source)
            if _coconut_match_check_2:  #146 (line in Coconut source)
                options = _coconut_match_set_name_options  #146 (line in Coconut source)
                vs = _coconut_match_set_name_vs  #146 (line in Coconut source)

                _coconut_where_line_0 = "\n" + " " * options.printOptionsIndent  #147 (line in Coconut source)
                return f'[ {f"{_coconut_where_line_0}, ".join(map(_coconut_partial(_value, options), vs))}{_coconut_where_line_0}]'  #146 (line in Coconut source)


        if not _coconut_match_check_2:  #148 (line in Coconut source)
            if TYPE_CHECKING:  #148 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #148 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #148 (line in Coconut source)
                v = _coconut_sentinel  #148 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #148 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #148 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_26  #148 (line in Coconut source)
                if not _coconut_match_kwargs:  #148 (line in Coconut source)
                    _coconut_match_check_2 = True  #148 (line in Coconut source)
            if _coconut_match_check_2:  #148 (line in Coconut source)
                v = _coconut_match_set_name_v  #148 (line in Coconut source)

                return _coconut_tail_call_of(show)(v.value)  #148 (line in Coconut source)



        if _coconut_match_check_2 is False:  #138 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _value:', _coconut_match_args, _coconut_match_kwargs)  #138 (line in Coconut source)




@_coconut_tco  #151 (line in Coconut source)
def _zoned(t: ZonedTime) -> str:  #151 (line in Coconut source)
    return _coconut_tail_call_of(formatTime)(defaultTimeLocale, "%FT%T%Q%Ez", t)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_zoned)  #151 (line in Coconut source)


__all__ = [  #154 (line in Coconut source)
    "Lines",  #155 (line in Coconut source)
    "PrintOptions",  #156 (line in Coconut source)
    "defaultOptions",  #157 (line in Coconut source)
    "pretty",  #158 (line in Coconut source)
    "prettyOptions",  #159 (line in Coconut source)
    "prettyKey",  #160 (line in Coconut source)
    "OneLine",  #161 (line in Coconut source)
    "MultiLine"]  #162 (line in Coconut source)

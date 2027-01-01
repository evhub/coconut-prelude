#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x36bd07a0

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Toml/Type/Printer.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Toml.Type.Printer (the tomland package): writing TOML.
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



import json as _json  #5 (line in Coconut source)
import math as _math  #6 (line in Coconut source)
import re as _re  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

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
if not TYPE_CHECKING: _coconut_union_Lines = _coconut.class_named(_coconut_py_str('Lines'))(_coconut_union_Lines)  #22 (line in Coconut source)
class OneLine(_coconut_union_Lines, _coconut.collections.namedtuple("OneLine", ()), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ()  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)



if TYPE_CHECKING:  #22 (line in Coconut source)
    Lines: _coconut.typing.TypeAlias = OneLine | MultiLine  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    _coconut_union_Lines.__union_variants__ = (OneLine, MultiLine)  #22 (line in Coconut source)
    _coconut_union_Lines.__union__ = _coconut_union_Lines  #22 (line in Coconut source)
    Lines = _coconut_union_Lines  #22 (line in Coconut source)

class PrintOptions(_coconut.NamedTuple("PrintOptions", [("printOptionsSorting", 'Maybe[_coconut.typing.Callable[[Key, Key], Ordering]]'), ("printOptionsIndent", 'int'), ("printOptionsLines", 'Lines')])):  #31 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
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
    return "".join(  #61 (line in Coconut source)
        [line + "\n" for line in (dropwhile)((_coconut.operator.not_), _toml_lines(options, 0, (), toml))])  #62 (line in Coconut source)


#: A piece of a key that doesn't need quotes.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyOptions)  #57 (line in Coconut source)


_bare = _re.compile("[A-Za-z0-9_-]+")  #67 (line in Coconut source)


def prettyKey(key: Key) -> str:  #70 (line in Coconut source)
    """
    prettyKey :: Key -> Text
    -- with quotes around the pieces that need them
    """  #74 (line in Coconut source)
    return ".".join([piece if _bare.fullmatch(piece) else _quoted(piece) for piece in key.unKey])  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyKey)  #70 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def _quoted(text: str) -> str:  #78 (line in Coconut source)
    """A basic string. TOML's escapes are JSON's, except that it doesn't allow a DEL."""  #79 (line in Coconut source)
    return _coconut_tail_call_of(_json.dumps(text, ensure_ascii=False).replace)("\x7f", "\\u007F")  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quoted)  #78 (line in Coconut source)


def _toml_lines(  #83 (line in Coconut source)
    options: PrintOptions,  #84 (line in Coconut source)
    depth: int,  #85 (line in Coconut source)
    prefix: T.Tuple[str, ...],  #86 (line in Coconut source)
    toml: TOML  #87 (line in Coconut source)
    ) -> T.List[str]:  #88 (line in Coconut source)
    return [*(  #89 (line in Coconut source)
            _indented(options, depth, f"{prettyKey(k)} = {_value(options, v)}")  #91 (line in Coconut source)
            for k, v in _ordered(options, toml.tomlPairs)),  #92 (line in Coconut source)
        *_tables(options, depth, prefix, toml.tomlTables), *(  #94 (line in Coconut source)
            line  #96 (line in Coconut source)
            for k, tables in _ordered(options, toml.tomlTableArrays)  #97 (line in Coconut source)
            for table in tables  #98 (line in Coconut source)
            for line in _section(  #99 (line in Coconut source)
                options, depth, "[[{}]]", (*prefix, *k.unKey), table, frozendict()))]  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_toml_lines)  #83 (line in Coconut source)


def _tables(  #106 (line in Coconut source)
    options: PrintOptions,  #107 (line in Coconut source)
    depth: int,  #108 (line in Coconut source)
    prefix: T.Tuple[str, ...],  #109 (line in Coconut source)
    trees: PrefixMap[TOML]  #110 (line in Coconut source)
    ) -> T.List[str]:  #111 (line in Coconut source)
    return [  #112 (line in Coconut source)
        line  #113 (line in Coconut source)
        for _, tree in _ordered(options, {Key((p,)): t for p, t in trees.items()})  #114 (line in Coconut source)
        for line in _tree(options, depth, prefix, tree)]  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tables)  #106 (line in Coconut source)


if TYPE_CHECKING:  #119 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    def _tree(options: PrintOptions, depth: int, prefix: T.Tuple[str, ...], tree: PrefixTree[TOML]) -> T.List[str]:  #119 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #119 (line in Coconut source)
            if _coconut.isinstance(tree, _coconut.unhandled_data_type(Leaf, 2)[0] or Leaf) or _coconut.isinstance(tree, _coconut.unhandled_data_type(Branch, 3)[0] or Branch):  #119 (line in Coconut source)
                pass  #119 (line in Coconut source)
            else:  #119 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #119 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Leaf, 'Leaf', 2)  # type: _coconut_matched_fields  #126 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Branch, 'Branch', 3)  # type: _coconut_matched_fields  #128 (line in Coconut source)
        if _coconut.isinstance(tree, Leaf):  #126 (line in Coconut source)
            _coconut_case_k_0 = _coconut.data_fields_tuple(_coconut.fields_of(Leaf)(tree))[0]  #126 (line in Coconut source)
            _coconut_case_toml_0 = _coconut.data_fields_tuple(_coconut.fields_of(Leaf)(tree))[1]  #126 (line in Coconut source)
            return _section(options, depth, "[{}]", (*prefix, *_coconut_case_k_0.unKey), _coconut_case_toml_0, frozendict())  #127 (line in Coconut source)
        if _coconut.isinstance(tree, Branch):  #128 (line in Coconut source)
            _coconut_case_k_1 = _coconut.data_fields_tuple(_coconut.fields_of(Branch)(tree))[0]  #128 (line in Coconut source)
            _coconut_case_toml_1 = _coconut.data_fields_tuple(_coconut.fields_of(Branch)(tree))[1]  #128 (line in Coconut source)
            children = _coconut.data_fields_tuple(_coconut.fields_of(Branch)(tree))[2]  #128 (line in Coconut source)
            return _section(  #129 (line in Coconut source)
                options,  #130 (line in Coconut source)
                depth,  #131 (line in Coconut source)
                "[{}]",  #132 (line in Coconut source)
                (*prefix, *_coconut_case_k_1.unKey),  #133 (line in Coconut source)
                _coconut_case_toml_1.x if (isinstance)(_coconut_case_toml_1, Just) else TOML(),  #134 (line in Coconut source)
                children)  #135 (line in Coconut source)


        raise _coconut.NotImplementedError  #119 (line in Coconut source)
else:  #119 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    @_coconut_match_params('4 options, depth, prefix, tree', {"options": 'PrintOptions', "depth": 'int', "prefix": 'T.Tuple[str, ...]', "tree": 'PrefixTree[TOML]', "return": 'T.List[str]'})  #119 (line in Coconut source)
    def _tree(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #119 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #119 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #119 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #119 (line in Coconut source)
        if not _coconut_match_check_0:  #126 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("options" not in _coconut_match_kwargs) and ("depth" not in _coconut_match_kwargs) and ("prefix" not in _coconut_match_kwargs):  #126 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_args[0]  #126 (line in Coconut source)
                _coconut_match_set_name_depth = _coconut_match_args[1]  #126 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_match_args[2]  #126 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[3]  #126 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Leaf if TYPE_CHECKING or _coconut_type(Leaf) is _coconut_type else _coconut_checkable(Leaf)):  #126 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Leaf, 'Leaf', 2)  # type: _coconut_matched_fields  #126 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #126 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_1[0]  #126 (line in Coconut source)
                        _coconut_match_set_name_toml = _coconut_match_temp_1[1]  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_0 = True  #126 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #126 (line in Coconut source)
                        _coconut_match_check_0 = None  #126 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Leaf, 'Leaf', 2, ())  #126 (line in Coconut source)
            if _coconut_match_check_0:  #126 (line in Coconut source)
                options = _coconut_match_set_name_options  #126 (line in Coconut source)
                depth = _coconut_match_set_name_depth  #126 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #126 (line in Coconut source)
                k = _coconut_match_set_name_k  #126 (line in Coconut source)
                toml = _coconut_match_set_name_toml  #126 (line in Coconut source)

                return _coconut_tail_call_of(_section)(options, depth, "[{}]", (*prefix, *k.unKey), toml, frozendict())  #127 (line in Coconut source)

        if not _coconut_match_check_0:  #128 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("options" not in _coconut_match_kwargs) and ("depth" not in _coconut_match_kwargs) and ("prefix" not in _coconut_match_kwargs):  #128 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_args[0]  #128 (line in Coconut source)
                _coconut_match_set_name_depth = _coconut_match_args[1]  #128 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_match_args[2]  #128 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[3]  #128 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Branch if TYPE_CHECKING or _coconut_type(Branch) is _coconut_type else _coconut_checkable(Branch)):  #128 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Branch, 'Branch', 3)  # type: _coconut_matched_fields  #128 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #128 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_3[0]  #128 (line in Coconut source)
                        _coconut_match_set_name_toml = _coconut_match_temp_3[1]  #128 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_3[2]  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_0 = True  #128 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #128 (line in Coconut source)
                        _coconut_match_check_0 = None  #128 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Branch, 'Branch', 3, ())  #128 (line in Coconut source)
            if _coconut_match_check_0:  #128 (line in Coconut source)
                options = _coconut_match_set_name_options  #128 (line in Coconut source)
                depth = _coconut_match_set_name_depth  #128 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #128 (line in Coconut source)
                k = _coconut_match_set_name_k  #128 (line in Coconut source)
                toml = _coconut_match_set_name_toml  #128 (line in Coconut source)
                children = _coconut_match_set_name_children  #128 (line in Coconut source)

                return _coconut_tail_call_of(_section)(  #129 (line in Coconut source)
                    options,  #130 (line in Coconut source)
                    depth,  #131 (line in Coconut source)
                    "[{}]",  #132 (line in Coconut source)
                    (*prefix, *k.unKey),  #133 (line in Coconut source)
                    toml.x if (isinstance)(toml, Just) else TOML(),  #134 (line in Coconut source)
                    children)  #135 (line in Coconut source)



        if not _coconut_match_check_0:  #119 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tree', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #119 (line in Coconut source)




def _section(  #139 (line in Coconut source)
    options: PrintOptions,  #140 (line in Coconut source)
    depth: int,  #141 (line in Coconut source)
    heading: str,  #142 (line in Coconut source)
    name: T.Tuple[str, ...],  #143 (line in Coconut source)
    toml: TOML,  #144 (line in Coconut source)
    children: PrefixMap[TOML]  #145 (line in Coconut source)
    ) -> T.List[str]:  #146 (line in Coconut source)
    """A table and the tables in it, after a blank line."""  #147 (line in Coconut source)
    return [  #148 (line in Coconut source)
        "",  #149 (line in Coconut source)
        _indented(options, depth, heading.format(prettyKey(Key(name)))), *(  #150 (line in Coconut source)
            (dropwhile)((_coconut.operator.not_),  #155 (line in Coconut source)
            _toml_lines(options, depth + 1, name, toml) + _tables(  #152 (line in Coconut source)
                options, depth + 1, name, children)))]  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_section)  #139 (line in Coconut source)


def _indented(options: PrintOptions, depth: int, line: str) -> str:  #160 (line in Coconut source)
    return (" " * (depth * options.printOptionsIndent) + line)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indented)  #160 (line in Coconut source)


if TYPE_CHECKING:  #165 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #165 (line in Coconut source)
    def _ordered(options: PrintOptions, items: T.Mapping[Key, _coconut_typevar_A_0]) -> T.List[(_coconut.typing.Tuple[Key, _coconut_typevar_A_0])]:  #165 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #165 (line in Coconut source)
            if _coconut.isinstance(options, PrintOptions):  #165 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = options[0]  #165 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #165 (line in Coconut source)
                    pass  #165 (line in Coconut source)
                else:  #165 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #165 (line in Coconut source)
            else:  #165 (line in Coconut source)
                _coconut.match_must_be_total(options)  #165 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #167 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #168 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #167 (line in Coconut source)
        if _coconut.isinstance(options, PrintOptions) and _coconut.is_instance(options.printOptionsSorting, _coconut_case_instance_0) and _coconut.bool():  #167 (line in Coconut source)
            return list(items.items())  #167 (line in Coconut source)
        if _coconut.isinstance(options, PrintOptions) and _coconut.isinstance(options.printOptionsSorting, Just) and _coconut.bool():  #168 (line in Coconut source)
            sorter = _coconut.data_fields_tuple(_coconut.fields_of(Just)(options.printOptionsSorting))[0]  #168 (line in Coconut source)
            return list(  #168 (line in Coconut source)
                sortBy(lambda x, y: sorter(x[0], y[0]), items.items()))  #169 (line in Coconut source)


        raise _coconut.NotImplementedError  #165 (line in Coconut source)
else:  #165 (line in Coconut source)
    @_coconut_match_params('1 options, items', {"options": 'PrintOptions'})  #165 (line in Coconut source)
    def _ordered(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #165 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #165 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #165 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #165 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #165 (line in Coconut source)
        if not _coconut_match_check_1:  #167 (line in Coconut source)
            if not TYPE_CHECKING:  #167 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], PrintOptions)) if 1 <= _coconut_match_args_len <= 2 else False  #167 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #167 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #167 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #167 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #167 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, PrintOptions)):  #167 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is PrintOptions and _coconut.len(_coconut_match_temp_4) == 3 else _coconut_match_data_fields(_coconut_match_temp_4, PrintOptions, 'PrintOptions', 3)  #167 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_5  #167 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #167 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_temp_6[0]  #167 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_7, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #167 (line in Coconut source)
                                _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #167 (line in Coconut source)
                                if _coconut_match_temp_8 is not None:  #167 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #167 (line in Coconut source)
                                        _coconut_match_check_1 = True  #167 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #167 (line in Coconut source)
                                    _coconut_match_check_1 = None  #167 (line in Coconut source)
                                    _coconut_match_left_out_1 = (_coconut_match_temp_7, Nothing, 'Nothing', 0, ())  #167 (line in Coconut source)
                if _coconut_match_check_1:  #167 (line in Coconut source)
                    items = _coconut_match_set_name_items  #167 (line in Coconut source)

                    return list(items.items())  #167 (line in Coconut source)

        if not _coconut_match_check_1:  #168 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #168 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #168 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)):  #168 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #168 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #168 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_9, PrintOptions)):  #168 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is PrintOptions and _coconut.len(_coconut_match_temp_9) == 3 else _coconut_match_data_fields(_coconut_match_temp_9, PrintOptions, 'PrintOptions', 3)  #168 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_10  #168 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #168 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_temp_11[0]  #168 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_12, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #168 (line in Coconut source)
                                _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Just, 'Just', 1)  # type: _coconut_matched_fields  #168 (line in Coconut source)
                                if _coconut_match_temp_13 is not None:  #168 (line in Coconut source)
                                    _coconut_match_set_name_sorter = _coconut_match_temp_13[0]  #168 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #168 (line in Coconut source)
                                        _coconut_match_check_1 = True  #168 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #168 (line in Coconut source)
                                    _coconut_match_check_1 = None  #168 (line in Coconut source)
                                    _coconut_match_left_out_1 = (_coconut_match_temp_12, Just, 'Just', 1, ())  #168 (line in Coconut source)
                if _coconut_match_check_1:  #168 (line in Coconut source)
                    sorter = _coconut_match_set_name_sorter  #168 (line in Coconut source)
                    items = _coconut_match_set_name_items  #168 (line in Coconut source)

                    return list(  #168 (line in Coconut source)
                        sortBy(lambda x, y: sorter(x[0], y[0]), items.items()))  #169 (line in Coconut source)



        if not _coconut_match_check_1:  #165 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _ordered[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #165 (line in Coconut source)




if TYPE_CHECKING:  #173 (line in Coconut source)
    @_coconut_tco  #173 (line in Coconut source)
    def _value(options: PrintOptions, v: AnyValue) -> str:  #173 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Bool, 'Bool', 1)  # type: _coconut_matched_fields  #175 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Double, 'Double', 1)  # type: _coconut_matched_fields  #176 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Text, 'Text', 1)  # type: _coconut_matched_fields  #183 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Zoned, 'Zoned', 1)  # type: _coconut_matched_fields  #184 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #185 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #187 (line in Coconut source)
        if _coconut.isinstance(v, Bool):  #175 (line in Coconut source)
            b = _coconut.data_fields_tuple(_coconut.fields_of(Bool)(v))[0]  #175 (line in Coconut source)
            return "true" if b else "false"  #175 (line in Coconut source)
        if _coconut.isinstance(v, Double):  #176 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Double)(v))[0]  #176 (line in Coconut source)
            return ("nan"  #177 (line in Coconut source)
                if _math.isnan(x)  #178 (line in Coconut source)
                else ("inf" if x > 0 else "-inf")  #179 (line in Coconut source)
                if _math.isinf(x)  #180 (line in Coconut source)
                else show(x))  #181 (line in Coconut source)
        if _coconut.isinstance(v, Text):  #183 (line in Coconut source)
            s = _coconut.data_fields_tuple(_coconut.fields_of(Text)(v))[0]  #183 (line in Coconut source)
            return _quoted(s)  #183 (line in Coconut source)
        if _coconut.isinstance(v, Zoned):  #184 (line in Coconut source)
            t = _coconut.data_fields_tuple(_coconut.fields_of(Zoned)(v))[0]  #184 (line in Coconut source)
            return _zoned(t)  #184 (line in Coconut source)
        if _coconut.isinstance(v, Array):  #185 (line in Coconut source)
            _coconut_case_vs_0 = _coconut.data_fields_tuple(_coconut.fields_of(Array)(v))[0]  #185 (line in Coconut source)
            if (_coconut.isinstance)(options.printOptionsLines, OneLine):  #185 (line in Coconut source)
                return "[" + ", ".join(_coconut.map(_coconut_partial(_value, options), _coconut_case_vs_0)) + "]"  #186 (line in Coconut source)
        if _coconut.isinstance(v, Array):  #187 (line in Coconut source)
            _coconut_case_vs_1 = _coconut.data_fields_tuple(_coconut.fields_of(Array)(v))[0]  #187 (line in Coconut source)
            _coconut_where_line_0 = "\n" + " " * options.printOptionsIndent  #190 (line in Coconut source)
            return (f'[ {f"{_coconut_where_line_0}, ".join(map(_coconut_partial(_value, options), _coconut_case_vs_1))}{_coconut_where_line_0}]')  #188 (line in Coconut source)

        return show(v.value)  #191 (line in Coconut source)


else:  #173 (line in Coconut source)
    @_coconut_tco  #173 (line in Coconut source)
    @_coconut_match_params('0 options, v', {"options": 'PrintOptions', "v": 'AnyValue', "return": 'str'})  #173 (line in Coconut source)
    def _value(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #173 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #173 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #173 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #173 (line in Coconut source)
        if not TYPE_CHECKING:  #173 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_sentinel  #173 (line in Coconut source)
        if not _coconut_match_check_2:  #175 (line in Coconut source)
            if _coconut_match_args_len == 2:  #175 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1]  #175 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Bool if TYPE_CHECKING or _coconut_type(Bool) is _coconut_type else _coconut_checkable(Bool)):  #175 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Bool, 'Bool', 1)  # type: _coconut_matched_fields  #175 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #175 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_16[0]  #175 (line in Coconut source)
                        if not _coconut_match_kwargs:  #175 (line in Coconut source)
                            _coconut_match_check_2 = True  #175 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #175 (line in Coconut source)
                        _coconut_match_check_2 = None  #175 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_15, Bool, 'Bool', 1, ())  #175 (line in Coconut source)
            if _coconut_match_check_2:  #175 (line in Coconut source)
                b = _coconut_match_set_name_b  #175 (line in Coconut source)

                return "true" if b else "false"  #175 (line in Coconut source)

        if not _coconut_match_check_2:  #176 (line in Coconut source)
            if _coconut_match_args_len == 2:  #176 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #176 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Double if TYPE_CHECKING or _coconut_type(Double) is _coconut_type else _coconut_checkable(Double)):  #176 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Double, 'Double', 1)  # type: _coconut_matched_fields  #176 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #176 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_18[0]  #176 (line in Coconut source)
                        if not _coconut_match_kwargs:  #176 (line in Coconut source)
                            _coconut_match_check_2 = True  #176 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #176 (line in Coconut source)
                        _coconut_match_check_2 = None  #176 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_17, Double, 'Double', 1, ())  #176 (line in Coconut source)
            if _coconut_match_check_2:  #176 (line in Coconut source)
                x = _coconut_match_set_name_x  #176 (line in Coconut source)

                if _math.isnan(x):  #178 (line in Coconut source)
                    return "nan"  #177 (line in Coconut source)
                if _math.isinf(x):  #180 (line in Coconut source)
                    return ("inf" if x > 0 else "-inf")  #179 (line in Coconut source)
                return _coconut_tail_call_of(show)(x)  #181 (line in Coconut source)

        if not _coconut_match_check_2:  #183 (line in Coconut source)
            if _coconut_match_args_len == 2:  #183 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #183 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Text if TYPE_CHECKING or _coconut_type(Text) is _coconut_type else _coconut_checkable(Text)):  #183 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Text, 'Text', 1)  # type: _coconut_matched_fields  #183 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #183 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_20[0]  #183 (line in Coconut source)
                        if not _coconut_match_kwargs:  #183 (line in Coconut source)
                            _coconut_match_check_2 = True  #183 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #183 (line in Coconut source)
                        _coconut_match_check_2 = None  #183 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_19, Text, 'Text', 1, ())  #183 (line in Coconut source)
            if _coconut_match_check_2:  #183 (line in Coconut source)
                s = _coconut_match_set_name_s  #183 (line in Coconut source)

                return _coconut_tail_call_of(_quoted)(s)  #183 (line in Coconut source)

        if not _coconut_match_check_2:  #184 (line in Coconut source)
            if _coconut_match_args_len == 2:  #184 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #184 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Zoned if TYPE_CHECKING or _coconut_type(Zoned) is _coconut_type else _coconut_checkable(Zoned)):  #184 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Zoned, 'Zoned', 1)  # type: _coconut_matched_fields  #184 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #184 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_22[0]  #184 (line in Coconut source)
                        if not _coconut_match_kwargs:  #184 (line in Coconut source)
                            _coconut_match_check_2 = True  #184 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #184 (line in Coconut source)
                        _coconut_match_check_2 = None  #184 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_21, Zoned, 'Zoned', 1, ())  #184 (line in Coconut source)
            if _coconut_match_check_2:  #184 (line in Coconut source)
                t = _coconut_match_set_name_t  #184 (line in Coconut source)

                return _coconut_tail_call_of(_zoned)(t)  #184 (line in Coconut source)

        if not _coconut_match_check_2:  #185 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("options" not in _coconut_match_kwargs):  #185 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_args[0]  #185 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #185 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array)):  #185 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_23, Array, 'Array', 1)  # type: _coconut_matched_fields  #185 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #185 (line in Coconut source)
                        _coconut_match_set_name_vs = _coconut_match_temp_14[0]  #185 (line in Coconut source)
                        if not _coconut_match_kwargs:  #185 (line in Coconut source)
                            _coconut_match_check_2 = True  #185 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #185 (line in Coconut source)
                        _coconut_match_check_2 = None  #185 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_23, Array, 'Array', 1, ())  #185 (line in Coconut source)
            if _coconut_match_check_2:  #185 (line in Coconut source)
                options = _coconut_match_set_name_options  #185 (line in Coconut source)
                vs = _coconut_match_set_name_vs  #185 (line in Coconut source)
                if (_coconut.isinstance)(options.printOptionsLines, OneLine):  #185 (line in Coconut source)

                    return "[" + ", ".join(_coconut.map(_coconut_partial(_value, options), vs)) + "]"  #186 (line in Coconut source)
                else:  #185 (line in Coconut source)
                    _coconut_match_check_2 = False  #185 (line in Coconut source)

        if not _coconut_match_check_2:  #187 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("options" not in _coconut_match_kwargs):  #187 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_args[0]  #187 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1]  #187 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_14 is _coconut_match_temp_24 or _coconut.isinstance(_coconut_match_temp_24, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array))):  #187 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Array, 'Array', 1) if TYPE_CHECKING or _coconut_match_temp_14 is not _coconut_match_temp_24 else _coconut_match_temp_24  # type: _coconut_matched_fields  #187 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #187 (line in Coconut source)
                        _coconut_match_set_name_vs = _coconut_match_temp_25[0]  #187 (line in Coconut source)
                        if not _coconut_match_kwargs:  #187 (line in Coconut source)
                            _coconut_match_check_2 = True  #187 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #187 (line in Coconut source)
                        _coconut_match_check_2 = None  #187 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_24, Array, 'Array', 1, ())  #187 (line in Coconut source)
            if _coconut_match_check_2:  #187 (line in Coconut source)
                options = _coconut_match_set_name_options  #187 (line in Coconut source)
                vs = _coconut_match_set_name_vs  #187 (line in Coconut source)

                _coconut_where_line_0 = "\n" + " " * options.printOptionsIndent  #190 (line in Coconut source)
                return (f'[ {f"{_coconut_where_line_0}, ".join(map(_coconut_partial(_value, options), vs))}{_coconut_where_line_0}]')  #188 (line in Coconut source)


        if not _coconut_match_check_2:  #191 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #191 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_26  #191 (line in Coconut source)
                if not _coconut_match_kwargs:  #191 (line in Coconut source)
                    _coconut_match_check_2 = True  #191 (line in Coconut source)
            if _coconut_match_check_2:  #191 (line in Coconut source)
                v = _coconut_match_set_name_v  #191 (line in Coconut source)

                return _coconut_tail_call_of(show)(v.value)  #191 (line in Coconut source)



        if not _coconut_match_check_2:  #173 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _value', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #173 (line in Coconut source)




@_coconut_tco  #194 (line in Coconut source)
def _zoned(t: ZonedTime) -> str:  #194 (line in Coconut source)
    return _coconut_tail_call_of(formatTime)(defaultTimeLocale, "%FT%T%Q%Ez", t)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_zoned)  #194 (line in Coconut source)


__all__ = [  #197 (line in Coconut source)
    "Lines",  #198 (line in Coconut source)
    "PrintOptions",  #199 (line in Coconut source)
    "defaultOptions",  #200 (line in Coconut source)
    "pretty",  #201 (line in Coconut source)
    "prettyOptions",  #202 (line in Coconut source)
    "prettyKey",  #203 (line in Coconut source)
    "OneLine",  #204 (line in Coconut source)
    "MultiLine"]  #205 (line in Coconut source)

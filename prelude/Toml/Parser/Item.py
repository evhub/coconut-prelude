#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd022ea22

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Toml/Parser/Item.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Toml.Parser.Item (the tomland package): parsers of the parts of a document.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude import _coconut_op_U2a_U3e  #7 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a  #7 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #7 (line in Coconut source)
from prelude.base.classes import fail  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Text.Megaparsec import Parsec  #11 (line in Coconut source)
from prelude.Text.Megaparsec import between  #11 (line in Coconut source)
from prelude.Text.Megaparsec import eof  #11 (line in Coconut source)
from prelude.Text.Megaparsec import getInput  #11 (line in Coconut source)
from prelude.Text.Megaparsec import getOffset  #11 (line in Coconut source)
from prelude.Text.Megaparsec import lazy  #11 (line in Coconut source)
from prelude.Text.Megaparsec import many  #11 (line in Coconut source)
from prelude.Text.Megaparsec import sepEndBy  #11 (line in Coconut source)
from prelude.Text.Megaparsec import sepEndBy1  #11 (line in Coconut source)
from prelude.Text.Megaparsec import try_  #11 (line in Coconut source)
from prelude.Text.Megaparsec import _coconut_op_U3c_U3f_U3e  #11 (line in Coconut source)
from prelude.Text.Megaparsec.Char import string  #24 (line in Coconut source)
from prelude.Toml.Parser.Core import _inline  #25 (line in Coconut source)
from prelude.Toml.Parser.Core import sc  #25 (line in Coconut source)
from prelude.Toml.Parser.Core import text  #25 (line in Coconut source)
from prelude.Toml.Parser.Key import keyP  #26 (line in Coconut source)
from prelude.Toml.Parser.Key import tableArrayNameP  #26 (line in Coconut source)
from prelude.Toml.Parser.Key import tableNameP  #26 (line in Coconut source)
from prelude.Toml.Parser.Value import anyValueP  #27 (line in Coconut source)
from prelude.Toml.Type.Key import Key  #28 (line in Coconut source)
from prelude.Toml.Type.Value import AnyValue  #29 (line in Coconut source)


class Table(_coconut.NamedTuple("Table", [("unTable", 'T.List[T.Any]')])):  #32 (line in Coconut source)
    """
    newtype Table = Table {unTable :: [TomlItem]}
    -- an inline table, which can have others in it (tomland's can't)
    """  #36 (line in Coconut source)


    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('unTable',)  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        unTable: T.List[T.Any]  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unTable,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unTable',))  #32 (line in Coconut source)

class _coconut_union_TomlItem(_coconut.union_base):  #39 (line in Coconut source)
    """
    data TomlItem = TableName Key | TableArrayName Key | KeyVal Key AnyValue
        | InlineTable Key Table | InlineTableArray Key (NonEmpty Table)
    """  #43 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    if TYPE_CHECKING:  #39 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TableName], _coconut.typing.Type[TableArrayName], _coconut.typing.Type[KeyVal], _coconut.typing.Type[InlineTable], _coconut.typing.Type[InlineTableArray]], ...]]'  #39 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TomlItem]]'  #39 (line in Coconut source)
    else:  #39 (line in Coconut source)
        _coconut_union_variants = ('TableName', 'TableArrayName', 'KeyVal', 'InlineTable', 'InlineTableArray')  #39 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TomlItem = _coconut.class_named(_coconut_py_str('TomlItem'))(_coconut_union_TomlItem)  #39 (line in Coconut source)
class TableName(_coconut_union_TomlItem, _coconut.NamedTuple("TableName", [("key", 'Key')]), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('key',)  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        key: Key  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #44 (line in Coconut source)
class TableArrayName(_coconut_union_TomlItem, _coconut.NamedTuple("TableArrayName", [("key", 'Key')]), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('key',)  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        key: Key  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #45 (line in Coconut source)
class KeyVal(_coconut_union_TomlItem, _coconut.NamedTuple("KeyVal", [("key", 'Key'), ("value", 'AnyValue')]), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('key', 'value')  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        key: Key  #46 (line in Coconut source)
        value: AnyValue  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, value,) = _coconut.data_field_getters(2)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'value'))  #46 (line in Coconut source)
class InlineTable(_coconut_union_TomlItem, _coconut.NamedTuple("InlineTable", [("key", 'Key'), ("table", 'Table')]), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('key', 'table')  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        key: Key  #47 (line in Coconut source)
        table: Table  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, table,) = _coconut.data_field_getters(2)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'table'))  #47 (line in Coconut source)
class InlineTableArray(_coconut_union_TomlItem, _coconut.NamedTuple("InlineTableArray", [("key", 'Key'), ("tables", 'T.List[Table]')]), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('key', 'tables')  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        key: Key  #48 (line in Coconut source)
        tables: T.List[Table]  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, tables,) = _coconut.data_field_getters(2)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'tables'))  #48 (line in Coconut source)


if TYPE_CHECKING:  #39 (line in Coconut source)
    TomlItem = TableName | TableArrayName | KeyVal | InlineTable | InlineTableArray  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    _coconut_union_TomlItem.__union_variants__ = (TableName, TableArrayName, KeyVal, InlineTable, InlineTableArray)  #39 (line in Coconut source)
    _coconut_union_TomlItem.__union__ = _coconut_union_TomlItem  #39 (line in Coconut source)
    TomlItem = _coconut_union_TomlItem  #39 (line in Coconut source)

@_coconut_tco  #51 (line in Coconut source)
def setTableName(name: Key, item: TomlItem) -> TomlItem:  #51 (line in Coconut source)
    """
    setTableName :: Key -> TomlItem -> TomlItem
    """  #54 (line in Coconut source)
    if (isinstance)(item, (TableName, TableArrayName)):  #55 (line in Coconut source)
        return _coconut_tail_call_of(type(item))(name)  #55 (line in Coconut source)
    return item  #55 (line in Coconut source)


#: inlineTableP :: Parser Table
if not TYPE_CHECKING: _coconut_lazy_annotate_def(setTableName)  #51 (line in Coconut source)


inlineTableP: Parsec[Table] = between(  #59 (line in Coconut source)
    text("{"), text("}"), sepEndBy(lazy(lambda: keyValP), text(","))  #60 (line in Coconut source)
    ).__fmap__(Table)  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)

#: inlineTableArrayP :: Parser (NonEmpty Table)
inlineTableArrayP: Parsec[T.List[Table]] = between(  #64 (line in Coconut source)
    text("["), text("]"), sepEndBy1(inlineTableP, text(",")))  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)


@do  #69 (line in Coconut source)
async def _key_val() -> Parsec[TomlItem]:  #70 (line in Coconut source)
    name = await ((_coconut_op_U3c_U2a)(keyP, _inline(string("="))))  #71 (line in Coconut source)
    return (  #72 (line in Coconut source)
        (_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(((_coconut_op_U3c_U3f_U3e)(inlineTableP.__fmap__(_coconut_partial(InlineTable, name)), "inline table")), ((_coconut_op_U3c_U3f_U3e)(  #73 (line in Coconut source)
            try_(inlineTableArrayP).__fmap__(_coconut_partial(InlineTableArray, name)),  #75 (line in Coconut source)
            "inline array of tables"))), ((_coconut_op_U3c_U3f_U3e)(  #76 (line in Coconut source)
        anyValueP.__fmap__(_coconut_partial(KeyVal, name)), "key-value pair"))))  #78 (line in Coconut source)


#: keyValP :: Parser TomlItem

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key_val)  #69 (line in Coconut source)


keyValP: Parsec[TomlItem] = _key_val()  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)

#: tomlItemP :: Parser TomlItem
tomlItemP: Parsec[TomlItem] = (  #86 (line in Coconut source)
    (_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(((_coconut_op_U3c_U3f_U3e)(try_(tableNameP).__fmap__(TableName), "table name")), ((_coconut_op_U3c_U3f_U3e)(  #87 (line in Coconut source)
    tableArrayNameP.__fmap__(TableArrayName), "array of tables name"))),  #88 (line in Coconut source)
    keyValP))  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #86 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def _starts_line(document: str, offset: int) -> Parsec[Unit]:  #93 (line in Coconut source)
    """That nothing comes before this place in its line."""  #94 (line in Coconut source)
    _coconut_where_before_0 = document[document.rfind("\n", 0, offset) + 1:offset]  #100 (line in Coconut source)


    if not _coconut_where_before_0.strip():  #97 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #96 (line in Coconut source)
    return _coconut_tail_call_of(fail)("each key or table name has to start on a new line")  #98 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_starts_line)  #93 (line in Coconut source)


@do  #103 (line in Coconut source)
async def _document() -> Parsec[T.List[TomlItem]]:  #104 (line in Coconut source)
    document = await getInput  #105 (line in Coconut source)
    start = await getOffset  #106 (line in Coconut source)
    await sc  #107 (line in Coconut source)
    items = await many((_coconut_op_U2a_U3e)(  #108 (line in Coconut source)
        getOffset.__bind__(lambda offset: _starts_line(document, offset - start)), tomlItemP))  #109 (line in Coconut source)
    await eof  #111 (line in Coconut source)
    return pure(items)  #112 (line in Coconut source)


#: tomlP :: Parser [TomlItem]

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_document)  #103 (line in Coconut source)


tomlP: Parsec[T.List[TomlItem]] = _document()  #116 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #116 (line in Coconut source)


__all__ = [  #119 (line in Coconut source)
    "Table",  #120 (line in Coconut source)
    "TomlItem",  #121 (line in Coconut source)
    "setTableName",  #122 (line in Coconut source)
    "inlineTableP",  #123 (line in Coconut source)
    "inlineTableArrayP",  #124 (line in Coconut source)
    "keyValP",  #125 (line in Coconut source)
    "tomlItemP",  #126 (line in Coconut source)
    "tomlP",  #127 (line in Coconut source)
    "TableName",  #128 (line in Coconut source)
    "TableArrayName",  #129 (line in Coconut source)
    "KeyVal",  #130 (line in Coconut source)
    "InlineTable",  #131 (line in Coconut source)
    "InlineTableArray"]  #132 (line in Coconut source)

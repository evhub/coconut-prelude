#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc2035b0a

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/Text/Show/Pretty.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Show.Pretty: laying out values over several lines, so that big ones can
be read (the pretty-show package).

    data Person(name: str, friends: str[])

    unIO(pPrint([Person("Ada", ["Charles", "Mary"]), ...]))
    # [ Person { name = "Ada" , friends = [ "Charles" , "Mary" ] }
    # , ...
    # ]

This works on what show gives, which it reads as a Value: the text of a Haskell
value, whatever type it came from. Something that it can't read is left as it
is.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #17 (line in Coconut source)
import re as _re  #18 (line in Coconut source)

from prelude.base.foldable import toList  #20 (line in Coconut source)
from prelude.base.io import IO  #21 (line in Coconut source)
from prelude.base.io import putStrLn  #21 (line in Coconut source)
from prelude.base.show import show  #22 (line in Coconut source)
from prelude.base.show import showsPrec  #22 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import Nothing  #23 (line in Coconut source)
from prelude.base.types import nothing  #23 (line in Coconut source)
from prelude.base.types import Left  #23 (line in Coconut source)
from prelude.base.types import Right  #23 (line in Coconut source)
from prelude.base.types import Unit  #23 (line in Coconut source)
from prelude.base.types import maybe  #23 (line in Coconut source)
from prelude.Text.Parsec import Parsec  #24 (line in Coconut source)
from prelude.Text.Parsec import between  #24 (line in Coconut source)
from prelude.Text.Parsec import choice  #24 (line in Coconut source)
from prelude.Text.Parsec import eof  #24 (line in Coconut source)
from prelude.Text.Parsec import lazy  #24 (line in Coconut source)
from prelude.Text.Parsec import many  #24 (line in Coconut source)
from prelude.Text.Parsec import many1  #24 (line in Coconut source)
from prelude.Text.Parsec import option  #24 (line in Coconut source)
from prelude.Text.Parsec import parse  #24 (line in Coconut source)
from prelude.Text.Parsec import parserZero  #24 (line in Coconut source)
from prelude.Text.Parsec import sepBy  #24 (line in Coconut source)
from prelude.Text.Parsec import token  #24 (line in Coconut source)
from prelude.Text.Parsec import try_  #24 (line in Coconut source)
from prelude.Text.Parsec import initialPos  #24 (line in Coconut source)
from prelude.Prettyprinter import AvailablePerLine  #40 (line in Coconut source)
from prelude.Prettyprinter import Doc  #40 (line in Coconut source)
from prelude.Prettyprinter import LayoutOptions  #40 (line in Coconut source)
from prelude.Prettyprinter import align  #40 (line in Coconut source)
from prelude.Prettyprinter import hcat  #40 (line in Coconut source)
from prelude.Prettyprinter import layoutPretty  #40 (line in Coconut source)
from prelude.Prettyprinter import nest  #40 (line in Coconut source)
from prelude.Prettyprinter import parens  #40 (line in Coconut source)
from prelude.Prettyprinter import pretty  #40 (line in Coconut source)
from prelude.Prettyprinter import sep  #40 (line in Coconut source)
from prelude.Prettyprinter import vsep  #40 (line in Coconut source)
from prelude.Prettyprinter import _coconut_op_U3c_U2b_U3e  #40 (line in Coconut source)
from prelude.Prettyprinter.Render.Text import renderStrict  #43 (line in Coconut source)

if TYPE_CHECKING:  #45 (line in Coconut source)
    Name = _coconut.TypeAliasType("Name", 'str')  # type: _coconut.typing.TypeAlias  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    Name = _coconut_type_alias('Name', 'str', _coconut.globals())  #45 (line in Coconut source)



class _coconut_union_Value(_coconut.union_base):  #48 (line in Coconut source)
    """
    data Value
      = Con Name [Value]              -- a constructor and its fields
      | InfixCons Value [(Name, Value)]  -- a chain of infix constructors
      | Rec Name [(Name, Value)]      -- a record
      | Tuple [Value]
      | List [Value]
      | Neg Value                     -- a negative number
      | Ratio Value Value
      | Integer String                -- these hold the text that they're shown as
      | Float String
      | Char String
      | String String
      | Date String                   -- 2003-02-01
      | Time String                   -- 08:30:21
      | Quote String                  -- [time|2003-02-01T08:30:21Z|]
    """  #65 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    if TYPE_CHECKING:  #48 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Con], _coconut.typing.Type[InfixCons], _coconut.typing.Type[Rec], _coconut.typing.Type[Tuple], _coconut.typing.Type[List], _coconut.typing.Type[Neg], _coconut.typing.Type[Ratio], _coconut.typing.Type[Integer], _coconut.typing.Type[Float], _coconut.typing.Type[Char], _coconut.typing.Type[String], _coconut.typing.Type[Date], _coconut.typing.Type[Time], _coconut.typing.Type[Quote]], ...]]'  #48 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Value]]'  #48 (line in Coconut source)
    else:  #48 (line in Coconut source)
        _coconut_union_variants = ('Con', 'InfixCons', 'Rec', 'Tuple', 'List', 'Neg', 'Ratio', 'Integer', 'Float', 'Char', 'String', 'Date', 'Time', 'Quote')  #48 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Value'))(_coconut_union_Value)  #48 (line in Coconut source)
class Con(_coconut_union_Value, _coconut.typing.NamedTuple("Con", [("name", 'Name'), ("fields", '_coconut.typing.Sequence[Value]')]), _coconut.union_variant):  #66 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('name', 'fields')  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        name: Name  #66 (line in Coconut source)
        fields: _coconut.typing.Sequence[Value]  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, fields,) = _coconut.data_field_getters(2)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'fields'))  #66 (line in Coconut source)
class InfixCons(_coconut_union_Value, _coconut.typing.NamedTuple("InfixCons", [("first", 'Value'), ("others", '_coconut.typing.Sequence[(_coconut.typing.Tuple[Name, Value])]')]), _coconut.union_variant):  #67 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('first', 'others')  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        first: Value  #67 (line in Coconut source)
        others: _coconut.typing.Sequence[(_coconut.typing.Tuple[Name, Value])]  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, others,) = _coconut.data_field_getters(2)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'others'))  #67 (line in Coconut source)
class Rec(_coconut_union_Value, _coconut.typing.NamedTuple("Rec", [("name", 'Name'), ("named", '_coconut.typing.Sequence[(_coconut.typing.Tuple[Name, Value])]')]), _coconut.union_variant):  #68 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('name', 'named')  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        name: Name  #68 (line in Coconut source)
        named: _coconut.typing.Sequence[(_coconut.typing.Tuple[Name, Value])]  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, named,) = _coconut.data_field_getters(2)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'named'))  #68 (line in Coconut source)
class Tuple(_coconut_union_Value, _coconut.typing.NamedTuple("Tuple", [("items", '_coconut.typing.Sequence[Value]')]), _coconut.union_variant):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('items',)  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        items: _coconut.typing.Sequence[Value]  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (items,) = _coconut.data_field_getters(1)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('items',))  #69 (line in Coconut source)
class List(_coconut_union_Value, _coconut.typing.NamedTuple("List", [("items", '_coconut.typing.Sequence[Value]')]), _coconut.union_variant):  #70 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('items',)  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        items: _coconut.typing.Sequence[Value]  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (items,) = _coconut.data_field_getters(1)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('items',))  #70 (line in Coconut source)
class Neg(_coconut_union_Value, _coconut.typing.NamedTuple("Neg", [("positive", 'Value')]), _coconut.union_variant):  #71 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('positive',)  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        positive: Value  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (positive,) = _coconut.data_field_getters(1)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('positive',))  #71 (line in Coconut source)
class Ratio(_coconut_union_Value, _coconut.typing.NamedTuple("Ratio", [("top", 'Value'), ("bottom", 'Value')]), _coconut.union_variant):  #72 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ('top', 'bottom')  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        top: Value  #72 (line in Coconut source)
        bottom: Value  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (top, bottom,) = _coconut.data_field_getters(2)  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('top', 'bottom'))  #72 (line in Coconut source)
class Integer(_coconut_union_Value, _coconut.typing.NamedTuple("Integer", [("text", 'str')]), _coconut.union_variant):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('text',)  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        text: str  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #73 (line in Coconut source)
class Float(_coconut_union_Value, _coconut.typing.NamedTuple("Float", [("text", 'str')]), _coconut.union_variant):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('text',)  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        text: str  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #74 (line in Coconut source)
class Char(_coconut_union_Value, _coconut.typing.NamedTuple("Char", [("text", 'str')]), _coconut.union_variant):  #75 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ('text',)  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        text: str  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #75 (line in Coconut source)
class String(_coconut_union_Value, _coconut.typing.NamedTuple("String", [("text", 'str')]), _coconut.union_variant):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('text',)  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        text: str  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #76 (line in Coconut source)
class Date(_coconut_union_Value, _coconut.typing.NamedTuple("Date", [("text", 'str')]), _coconut.union_variant):  #77 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ('text',)  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        text: str  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #77 (line in Coconut source)
class Time(_coconut_union_Value, _coconut.typing.NamedTuple("Time", [("text", 'str')]), _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('text',)  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        text: str  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #78 (line in Coconut source)
class Quote(_coconut_union_Value, _coconut.typing.NamedTuple("Quote", [("text", 'str')]), _coconut.union_variant):  #79 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ('text',)  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        text: str  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #79 (line in Coconut source)


# Reading values:


if TYPE_CHECKING:  #48 (line in Coconut source)
    Value = Con | InfixCons | Rec | Tuple | List | Neg | Ratio | Integer | Float | Char | String | Date | Time | Quote  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    _coconut_union_Value.__union_variants__ = (Con, InfixCons, Rec, Tuple, List, Neg, Ratio, Integer, Float, Char, String, Date, Time, Quote)  #48 (line in Coconut source)
    _coconut_union_Value.__union__ = _coconut_union_Value  #48 (line in Coconut source)
    Value = _coconut_union_Value  #48 (line in Coconut source)

class _Token(_coconut.typing.NamedTuple("_Token", [("kind", 'str'), ("text", 'str')])):  #85 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('kind', 'text')  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        kind: str  #85 (line in Coconut source)
        text: str  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kind, text,) = _coconut.data_field_getters(2)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kind', 'text'))  #85 (line in Coconut source)

_tokens = _re.compile(r"""
    (?P<space>\s+)
    | (?P<quote>\[[a-z][\w']*\|.*?\|\])
    | (?P<date>\d+-\d+-\d+)
    | (?P<time>\d+:\d+:\d+(?:\.\d+)?)
    | (?P<float>\d+(?:\.\d+(?:[eE][-+]?\d+)?|[eE][-+]?\d+))
    | (?P<integer>0[xXoObB][\da-fA-F]+|\d[\da-fA-F]*)
    | (?P<string>"(?:[^"\\]|\\.)*")
    | (?P<char>'(?:[^'\\]|\\[^']+|\\')')
    | (?P<name>(?:[^\W\d][\w']*\.)*[^\W\d][\w']*)
    | (?P<special>[()\[\]{},`])
    | (?P<symbol>(?:[A-Z][\w']*\.)*(?:[!#$%&*+./<=>?@\\^|~:-]|(?![_"'])[^\w\s\x00-\x7f])+)
    | (?P<unknown>.)
""", _re.VERBOSE | _re.DOTALL)  #100 (line in Coconut source)


def _lexed(s: str) -> T.List[_Token]:  #103 (line in Coconut source)
    return [_Token(m.lastgroup or "unknown", m.group()) for m in _tokens.finditer(s) if m.lastgroup != "space"]  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lexed)  #103 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def _satisfying(pred: _coconut.typing.Callable[[_Token], bool]) -> Parsec[str]:  #107 (line in Coconut source)
    return _coconut_tail_call_of(token)(show, const(initialPos("")), lambda t: Just(t.text) if pred(t) else nothing)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_satisfying)  #107 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def _exactly(s: str) -> Parsec[str]:  #111 (line in Coconut source)
    return _coconut_tail_call_of(_satisfying)(((lambda _: _.text == s and _.kind in ("special", "symbol")) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _.text == s and _.kind in ("special", "symbol"))))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exactly)  #111 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def _kind(kind: str) -> Parsec[str]:  #114 (line in Coconut source)
    return _coconut_tail_call_of(_satisfying)(((lambda _: _.kind == kind) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _.kind == kind)))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kind)  #114 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def _wrapped(open: str, p: T.Any, close: str) -> Parsec[T.Any]:  #117 (line in Coconut source)
    return _coconut_tail_call_of(between)(_exactly(open), _exactly(close), p)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrapped)  #117 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def _literal(kind: str, make: _coconut.typing.Callable[[str], Value]) -> Parsec[Value]:  #120 (line in Coconut source)
    return _coconut_tail_call_of(_kind(kind).__fmap__)(make)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_literal)  #120 (line in Coconut source)


_value: Parsec[Value] = lazy(lambda: _app.__bind__(  #123 (line in Coconut source)
    lambda v: (  #124 (line in Coconut source)
        _exactly("%").__bind__(lambda _: _app).__fmap__(_coconut_partial(Ratio, v))  #125 (line in Coconut source)
        .__alt__(many1(_infix_part).__fmap__(_coconut_partial(InfixCons, v)))  #126 (line in Coconut source)
        .__alt__(T.cast(T.Any, _always(v))))))  #127 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def _always(x: T.Any) -> Parsec[T.Any]:  #132 (line in Coconut source)
    return _coconut_tail_call_of(many(parserZero).__fmap__)(const(x))  #132 (line in Coconut source)


# (an operator in parentheses, a name, or something like <function>)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_always)  #132 (line in Coconut source)


_con: Parsec[str] = choice([  #136 (line in Coconut source)
    _kind("name"),  #137 (line in Coconut source)
    try_(_wrapped("(", _kind("symbol"), ")")).__fmap__(lambda op: f"({op})"),  #138 (line in Coconut source)
    try_(_wrapped("<", _kind("name"), ">")).__fmap__(lambda name: f"<{name}>")])  #139 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #136 (line in Coconut source)

_field: Parsec[(_coconut.typing.Tuple[Name, Value])] = _kind("name").__bind__(  #142 (line in Coconut source)
    lambda name: _exactly("=").__bind__(lambda _: _value).__fmap__(lambda v: (name, v)))  #143 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #142 (line in Coconut source)

_atom: Parsec[Value] = choice([  #146 (line in Coconut source)
    _con.__bind__(lambda name: option(  #147 (line in Coconut source)
        Con(name, []), _wrapped("{", sepBy(_field, _exactly(",")), "}").__fmap__(_coconut_partial(Rec, name)))),  #148 (line in Coconut source)
    _wrapped("(", sepBy(_value, _exactly(",")), ")").__fmap__(lambda vs: vs[0] if len(vs) == 1 else Tuple(vs)),  #150 (line in Coconut source)
    _wrapped("[", sepBy(_value, _exactly(",")), "]").__fmap__(List),  #151 (line in Coconut source)
    _literal("integer", Integer),  #152 (line in Coconut source)
    _literal("float", Float),  #153 (line in Coconut source)
    _literal("string", String),  #154 (line in Coconut source)
    _literal("char", Char),  #155 (line in Coconut source)
    _literal("date", Date),  #156 (line in Coconut source)
    _literal("time", Time),  #157 (line in Coconut source)
    _literal("quote", Quote)])  #158 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #146 (line in Coconut source)

_app: Parsec[Value] = (  #161 (line in Coconut source)
    _exactly("-").__bind__(lambda _: _atom).__fmap__(Neg)  #162 (line in Coconut source)
    .__alt__(many1(_atom).__fmap__(lambda vs: _applied(vs))))  #163 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #161 (line in Coconut source)

_infix_part: Parsec[(_coconut.typing.Tuple[Name, Value])] = (  #166 (line in Coconut source)
    _satisfying(((lambda _: _.kind == "symbol" and _.text != "=") if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _.kind == "symbol" and _.text != "=")))  #167 (line in Coconut source)
    .__alt__(_wrapped("`", _kind("name"), "`").__fmap__(lambda name: f"`{name}`"))  #168 (line in Coconut source)
    .__bind__(lambda op: _app.__fmap__(lambda v: (op, v))))  #169 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #166 (line in Coconut source)


if TYPE_CHECKING:  #173 (line in Coconut source)
    @_coconut_tco  #173 (line in Coconut source)
    def _applied(vs: T.List[Value]) -> Value:  #173 (line in Coconut source)
        """The application of the first value to the others."""  #173 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #173 (line in Coconut source)
else:  #173 (line in Coconut source)
    @_coconut_tco  #173 (line in Coconut source)
    @_coconut_match_params('0 vs', {"vs": 'T.List[Value]', "return": 'Value'})  #174 (line in Coconut source)
    def _applied(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #173 (line in Coconut source)
        """The application of the first value to the others."""  #173 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #173 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #173 (line in Coconut source)
        while True:  #173 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #173 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #173 (line in Coconut source)

            if TYPE_CHECKING:  #173 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #173 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #173 (line in Coconut source)
            if not _coconut_match_check_0:  #176 (line in Coconut source)
                if TYPE_CHECKING:  #176 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_sentinel  #176 (line in Coconut source)
                    v = _coconut_sentinel  #176 (line in Coconut source)
                if _coconut_match_args_len == 1:  #176 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #176 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 1):  #176 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_0[0]  #176 (line in Coconut source)
                        if not _coconut_match_kwargs:  #176 (line in Coconut source)
                            _coconut_match_check_0 = True  #176 (line in Coconut source)
                if _coconut_match_check_0:  #176 (line in Coconut source)
                    v = _coconut_match_set_name_v  #176 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #176 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _applied:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #176 (line in Coconut source)

                    return v  #176 (line in Coconut source)

            if not _coconut_match_check_0:  #177 (line in Coconut source)
                if not TYPE_CHECKING:  #177 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) else -1) if _coconut_match_args_len == 1 else -1  #177 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #177 (line in Coconut source)
                    if TYPE_CHECKING:  #177 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #177 (line in Coconut source)
                        _coconut_match_set_name_vs = _coconut_sentinel  #177 (line in Coconut source)
                        vs = _coconut_sentinel  #177 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #177 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_args[0]  #177 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) >= 1):  #177 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_match_temp_1[0]  #177 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_2, Con):  #177 (line in Coconut source)
                                _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Con and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, Con, 'Con', 2)  #177 (line in Coconut source)
                                _coconut_match_temp_4 = _coconut.list(_coconut_match_temp_1)[1:]  #177 (line in Coconut source)
                                if (_coconut_match_temp_3 is not None) and (_coconut_match_temp_3[0] == ""):  #177 (line in Coconut source)
                                    _coconut_match_temp_5 = _coconut_match_temp_3[1]  #177 (line in Coconut source)
                                    _coconut_match_set_name_vs = _coconut_match_temp_4  #177 (line in Coconut source)
                                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 0):  #177 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #177 (line in Coconut source)
                                            _coconut_match_check_0 = True  #177 (line in Coconut source)
                    if _coconut_match_check_0:  #177 (line in Coconut source)
                        vs = _coconut_match_set_name_vs  #177 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #177 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _applied:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #177 (line in Coconut source)

                        try:  #177 (line in Coconut source)
                            _coconut_tre_check_0 = _applied is _coconut_recursive_func_0  #177 (line in Coconut source)
                        except _coconut.NameError:  #177 (line in Coconut source)
                            _coconut_tre_check_0 = False  #177 (line in Coconut source)
                        if _coconut_tre_check_0:  #177 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(vs)  #177 (line in Coconut source)
                            continue  #177 (line in Coconut source)
                        else:  #177 (line in Coconut source)
                            return _coconut_tail_call_of(_applied)(vs)  #177 (line in Coconut source)


            if not _coconut_match_check_0:  #178 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #178 (line in Coconut source)
                    if TYPE_CHECKING:  #178 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #178 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #178 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_sentinel  #178 (line in Coconut source)
                        _coconut_match_set_name_vs = _coconut_sentinel  #178 (line in Coconut source)
                        x = _coconut_sentinel  #178 (line in Coconut source)
                        args = _coconut_sentinel  #178 (line in Coconut source)
                        vs = _coconut_sentinel  #178 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #178 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[0]  #178 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) >= 1):  #178 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_temp_6[0]  #178 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_7, Con):  #178 (line in Coconut source)
                                _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is Con and _coconut.len(_coconut_match_temp_7) == 2 else _coconut_match_data_fields(_coconut_match_temp_7, Con, 'Con', 2)  #178 (line in Coconut source)
                                _coconut_match_temp_9 = _coconut.list(_coconut_match_temp_6)[1:]  #178 (line in Coconut source)
                                if _coconut_match_temp_8 is not None:  #178 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_8[0]  #178 (line in Coconut source)
                                    _coconut_match_set_name_args = _coconut_match_temp_8[1]  #178 (line in Coconut source)
                                    _coconut_match_set_name_vs = _coconut_match_temp_9  #178 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #178 (line in Coconut source)
                                        _coconut_match_check_0 = True  #178 (line in Coconut source)
                    if _coconut_match_check_0:  #178 (line in Coconut source)
                        x = _coconut_match_set_name_x  #178 (line in Coconut source)
                        args = _coconut_match_set_name_args  #178 (line in Coconut source)
                        vs = _coconut_match_set_name_vs  #178 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #178 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _applied:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #178 (line in Coconut source)
# (not something that Haskell shows, so the constructor has no name)
                        return Con(x, [*args, *vs])  #178 (line in Coconut source)


            if not _coconut_match_check_0:  #180 (line in Coconut source)
                if TYPE_CHECKING:  #180 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #180 (line in Coconut source)
                    _coconut_match_set_name_vs = _coconut_sentinel  #180 (line in Coconut source)
                    vs = _coconut_sentinel  #180 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("vs" in _coconut_match_kwargs)):  #180 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("vs")  #180 (line in Coconut source)
                    _coconut_match_set_name_vs = _coconut_match_temp_10  #180 (line in Coconut source)
                    if not _coconut_match_kwargs:  #180 (line in Coconut source)
                        _coconut_match_check_0 = True  #180 (line in Coconut source)
                if _coconut_match_check_0:  #180 (line in Coconut source)
                    vs = _coconut_match_set_name_vs  #180 (line in Coconut source)

                    return Con("", [w for v in vs for w in (v.fields if (isinstance)(v, Con) and not v.name else [v,])])  #180 (line in Coconut source)



            if _coconut_match_check_0 is False:  #173 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _applied:', _coconut_match_args, _coconut_match_kwargs)  #173 (line in Coconut source)
            return None  #173 (line in Coconut source)

    _coconut_recursive_func_0 = _applied  #173 (line in Coconut source)



@_coconut_tco  #183 (line in Coconut source)
def parseValue(s: str) -> Maybe[Value]:  #183 (line in Coconut source)
    """
    parseValue :: String -> Maybe Value
    -- reads text in the form that show gives
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of((_found))(parse(_value.__bind__(lambda v: eof.__fmap__(const(v))), "", _lexed(s)))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseValue)  #183 (line in Coconut source)


if TYPE_CHECKING:  #191 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    def _found(result: T.Any) -> Maybe[Value]:  #191 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #191 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(result: T.Any) -> None:  #191 (line in Coconut source)
        if _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #191 (line in Coconut source)
            pass  #191 (line in Coconut source)
        else:  #191 (line in Coconut source)
            _coconut.match_must_be_total(result)  #191 (line in Coconut source)

else:  #191 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'T.Any', "return": 'Maybe[Value]'})  #192 (line in Coconut source)
    def _found(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #191 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #191 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #191 (line in Coconut source)

        if TYPE_CHECKING:  #191 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #191 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #191 (line in Coconut source)
        if not _coconut_match_check_1:  #193 (line in Coconut source)
            if TYPE_CHECKING:  #193 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #193 (line in Coconut source)
                v = _coconut_sentinel  #193 (line in Coconut source)
            if _coconut_match_args_len == 1:  #193 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #193 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Right):  #193 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Right, 'Right', 1)  # type: _coconut_matched_fields  #193 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #193 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_12[0]  #193 (line in Coconut source)
                        if not _coconut_match_kwargs:  #193 (line in Coconut source)
                            _coconut_match_check_1 = True  #193 (line in Coconut source)
            if _coconut_match_check_1:  #193 (line in Coconut source)
                v = _coconut_match_set_name_v  #193 (line in Coconut source)

                return _coconut_tail_call_of(Just)(v)  #193 (line in Coconut source)

        if not _coconut_match_check_1:  #194 (line in Coconut source)
            if TYPE_CHECKING:  #194 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #194 (line in Coconut source)
            if _coconut_match_args_len == 1:  #194 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #194 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Left):  #194 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Left, 'Left', 1)  # type: _coconut_matched_fields  #194 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #194 (line in Coconut source)
                        if not _coconut_match_kwargs:  #194 (line in Coconut source)
                            _coconut_match_check_1 = True  #194 (line in Coconut source)
            if _coconut_match_check_1:  #194 (line in Coconut source)

                return nothing  #194 (line in Coconut source)



        if _coconut_match_check_1 is False:  #191 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _found:', _coconut_match_args, _coconut_match_kwargs)  #191 (line in Coconut source)




@_coconut_tco  #197 (line in Coconut source)
def reify(x: T.Any) -> Maybe[Value]:  #197 (line in Coconut source)
    """
    reify :: Show a => a -> Maybe Value
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(parseValue)(show(x))  #201 (line in Coconut source)


# Laying them out:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reify)  #197 (line in Coconut source)


if TYPE_CHECKING:  #207 (line in Coconut source)
    @_coconut_tco  #207 (line in Coconut source)
    def valToDoc(val: Value) -> Doc:  #207 (line in Coconut source)
        """
    valToDoc :: Value -> Doc ann
    -- a document for the Prettyprinter package
    """  #207 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #207 (line in Coconut source)
else:  #207 (line in Coconut source)
    @_coconut_tco  #207 (line in Coconut source)
    @_coconut_match_params('1 val', {"val": 'Value', "return": 'Doc'})  #211 (line in Coconut source)
    def valToDoc(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #207 (line in Coconut source)
        """
    valToDoc :: Value -> Doc ann
    -- a document for the Prettyprinter package
    """  #207 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #207 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #207 (line in Coconut source)

        if TYPE_CHECKING:  #207 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #207 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #207 (line in Coconut source)
        if not _coconut_match_check_2:  #213 (line in Coconut source)
            if TYPE_CHECKING:  #213 (line in Coconut source)
                _coconut_match_set_name_vs = _coconut_sentinel  #213 (line in Coconut source)
                vs = _coconut_sentinel  #213 (line in Coconut source)
            if _coconut_match_args_len == 1:  #213 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #213 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Con):  #213 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is Con and _coconut.len(_coconut_match_temp_15) == 2 else _coconut_match_data_fields(_coconut_match_temp_15, Con, 'Con', 2)  #213 (line in Coconut source)
                    if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_16[0] == ""):  #213 (line in Coconut source)
                        _coconut_match_set_name_vs = _coconut_match_temp_16[1]  #213 (line in Coconut source)
                        if not _coconut_match_kwargs:  #213 (line in Coconut source)
                            _coconut_match_check_2 = True  #213 (line in Coconut source)
            if _coconut_match_check_2:  #213 (line in Coconut source)
                vs = _coconut_match_set_name_vs  #213 (line in Coconut source)

                return _coconut_tail_call_of(align)(sep(map(_atom_doc, vs)))  #213 (line in Coconut source)

        if not _coconut_match_check_2:  #214 (line in Coconut source)
            if TYPE_CHECKING:  #214 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #214 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #214 (line in Coconut source)
                _coconut_match_set_name_vs = _coconut_sentinel  #214 (line in Coconut source)
                c = _coconut_sentinel  #214 (line in Coconut source)
                vs = _coconut_sentinel  #214 (line in Coconut source)
            if _coconut_match_args_len == 1:  #214 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #214 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Con):  #214 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is Con and _coconut.len(_coconut_match_temp_17) == 2 else _coconut_match_data_fields(_coconut_match_temp_17, Con, 'Con', 2)  #214 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #214 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_18[0]  #214 (line in Coconut source)
                        _coconut_match_set_name_vs = _coconut_match_temp_18[1]  #214 (line in Coconut source)
                        if not _coconut_match_kwargs:  #214 (line in Coconut source)
                            _coconut_match_check_2 = True  #214 (line in Coconut source)
            if _coconut_match_check_2:  #214 (line in Coconut source)
                c = _coconut_match_set_name_c  #214 (line in Coconut source)
                vs = _coconut_match_set_name_vs  #214 (line in Coconut source)

                if vs:  #214 (line in Coconut source)
                    return _coconut_tail_call_of(_hung)(pretty(c), align(sep(map(_atom_doc, vs))))  #214 (line in Coconut source)
                return _coconut_tail_call_of(pretty)(c)  #214 (line in Coconut source)

        if not _coconut_match_check_2:  #215 (line in Coconut source)
            if TYPE_CHECKING:  #215 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #215 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #215 (line in Coconut source)
                _coconut_match_set_name_others = _coconut_sentinel  #215 (line in Coconut source)
                v = _coconut_sentinel  #215 (line in Coconut source)
                others = _coconut_sentinel  #215 (line in Coconut source)
            if _coconut_match_args_len == 1:  #215 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #215 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, InfixCons):  #215 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is InfixCons and _coconut.len(_coconut_match_temp_19) == 2 else _coconut_match_data_fields(_coconut_match_temp_19, InfixCons, 'InfixCons', 2)  #215 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #215 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_20[0]  #215 (line in Coconut source)
                        _coconut_match_set_name_others = _coconut_match_temp_20[1]  #215 (line in Coconut source)
                        if not _coconut_match_kwargs:  #215 (line in Coconut source)
                            _coconut_match_check_2 = True  #215 (line in Coconut source)
            if _coconut_match_check_2:  #215 (line in Coconut source)
                v = _coconut_match_set_name_v  #215 (line in Coconut source)
                others = _coconut_match_set_name_others  #215 (line in Coconut source)

                _coconut_where_items_0 = [_infix_doc(x) for x in [v,] + [x for _, x in others]]  #216 (line in Coconut source)
                _coconut_where_docs_0 = [(_coconut_op_U3c_U2b_U3e)(x, pretty(op)) for x, (op, _) in zip(_coconut_where_items_0, others)] + _coconut_where_items_0[-1:]  #217 (line in Coconut source)
                return _coconut_tail_call_of(_hung)(_coconut_where_docs_0[0], align(sep(_coconut_where_docs_0[1:])))  #215 (line in Coconut source)


        if not _coconut_match_check_2:  #218 (line in Coconut source)
            if TYPE_CHECKING:  #218 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #218 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #218 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_sentinel  #218 (line in Coconut source)
                c = _coconut_sentinel  #218 (line in Coconut source)
                fields = _coconut_sentinel  #218 (line in Coconut source)
            if _coconut_match_args_len == 1:  #218 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #218 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Rec):  #218 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is Rec and _coconut.len(_coconut_match_temp_21) == 2 else _coconut_match_data_fields(_coconut_match_temp_21, Rec, 'Rec', 2)  #218 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #218 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_22[0]  #218 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_22[1]  #218 (line in Coconut source)
                        if not _coconut_match_kwargs:  #218 (line in Coconut source)
                            _coconut_match_check_2 = True  #218 (line in Coconut source)
            if _coconut_match_check_2:  #218 (line in Coconut source)
                c = _coconut_match_set_name_c  #218 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #218 (line in Coconut source)

                return _coconut_tail_call_of(_hung)(pretty(c), _block(  #218 (line in Coconut source)
                    sep, "{", "}", [_hung(hcat([pretty(name), pretty(" =")]), valToDoc(v)) for name, v in fields]))  #219 (line in Coconut source)

        if not _coconut_match_check_2:  #221 (line in Coconut source)
            if TYPE_CHECKING:  #221 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #221 (line in Coconut source)
                _coconut_match_set_name_vs = _coconut_sentinel  #221 (line in Coconut source)
                vs = _coconut_sentinel  #221 (line in Coconut source)
            if _coconut_match_args_len == 1:  #221 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #221 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, List):  #221 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is List and _coconut.len(_coconut_match_temp_23) == 1 else _coconut_match_data_fields(_coconut_match_temp_23, List, 'List', 1)  #221 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #221 (line in Coconut source)
                        _coconut_match_set_name_vs = _coconut_match_temp_24[0]  #221 (line in Coconut source)
                        if not _coconut_match_kwargs:  #221 (line in Coconut source)
                            _coconut_match_check_2 = True  #221 (line in Coconut source)
            if _coconut_match_check_2:  #221 (line in Coconut source)
                vs = _coconut_match_set_name_vs  #221 (line in Coconut source)

                return _coconut_tail_call_of(_block)(sep, "[", "]", map(valToDoc, vs))  #221 (line in Coconut source)

        if not _coconut_match_check_2:  #222 (line in Coconut source)
            if TYPE_CHECKING:  #222 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #222 (line in Coconut source)
                _coconut_match_set_name_vs = _coconut_sentinel  #222 (line in Coconut source)
                vs = _coconut_sentinel  #222 (line in Coconut source)
            if _coconut_match_args_len == 1:  #222 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #222 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, Tuple):  #222 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is Tuple and _coconut.len(_coconut_match_temp_25) == 1 else _coconut_match_data_fields(_coconut_match_temp_25, Tuple, 'Tuple', 1)  #222 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #222 (line in Coconut source)
                        _coconut_match_set_name_vs = _coconut_match_temp_26[0]  #222 (line in Coconut source)
                        if not _coconut_match_kwargs:  #222 (line in Coconut source)
                            _coconut_match_check_2 = True  #222 (line in Coconut source)
            if _coconut_match_check_2:  #222 (line in Coconut source)
                vs = _coconut_match_set_name_vs  #222 (line in Coconut source)

                return _coconut_tail_call_of(_block)(sep, "(", ")", map(valToDoc, vs))  #222 (line in Coconut source)

        if not _coconut_match_check_2:  #223 (line in Coconut source)
            if TYPE_CHECKING:  #223 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #223 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #223 (line in Coconut source)
                v = _coconut_sentinel  #223 (line in Coconut source)
            if _coconut_match_args_len == 1:  #223 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #223 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Neg):  #223 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is Neg and _coconut.len(_coconut_match_temp_27) == 1 else _coconut_match_data_fields(_coconut_match_temp_27, Neg, 'Neg', 1)  #223 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #223 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_28[0]  #223 (line in Coconut source)
                        if not _coconut_match_kwargs:  #223 (line in Coconut source)
                            _coconut_match_check_2 = True  #223 (line in Coconut source)
            if _coconut_match_check_2:  #223 (line in Coconut source)
                v = _coconut_match_set_name_v  #223 (line in Coconut source)

                return _coconut_tail_call_of(hcat)([pretty("-"), _atom_doc(v)])  #223 (line in Coconut source)

        if not _coconut_match_check_2:  #224 (line in Coconut source)
            if TYPE_CHECKING:  #224 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #224 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #224 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #224 (line in Coconut source)
                x = _coconut_sentinel  #224 (line in Coconut source)
                y = _coconut_sentinel  #224 (line in Coconut source)
            if _coconut_match_args_len == 1:  #224 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #224 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Ratio):  #224 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is Ratio and _coconut.len(_coconut_match_temp_29) == 2 else _coconut_match_data_fields(_coconut_match_temp_29, Ratio, 'Ratio', 2)  #224 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #224 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_30[0]  #224 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_30[1]  #224 (line in Coconut source)
                        if not _coconut_match_kwargs:  #224 (line in Coconut source)
                            _coconut_match_check_2 = True  #224 (line in Coconut source)
            if _coconut_match_check_2:  #224 (line in Coconut source)
                x = _coconut_match_set_name_x  #224 (line in Coconut source)
                y = _coconut_match_set_name_y  #224 (line in Coconut source)

                return _coconut_tail_call_of(_hung)((_coconut_op_U3c_U2b_U3e)(_atom_doc(x), pretty("%")), _atom_doc(y))  #224 (line in Coconut source)

        if not _coconut_match_check_2:  #225 (line in Coconut source)
            if TYPE_CHECKING:  #225 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #225 (line in Coconut source)
                _coconut_match_set_name_literal = _coconut_sentinel  #225 (line in Coconut source)
                literal = _coconut_sentinel  #225 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("literal" in _coconut_match_kwargs)):  #225 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("literal")  #225 (line in Coconut source)
                _coconut_match_set_name_literal = _coconut_match_temp_31  #225 (line in Coconut source)
                if not _coconut_match_kwargs:  #225 (line in Coconut source)
                    _coconut_match_check_2 = True  #225 (line in Coconut source)
            if _coconut_match_check_2:  #225 (line in Coconut source)
                literal = _coconut_match_set_name_literal  #225 (line in Coconut source)

                return _coconut_tail_call_of(pretty)(literal.text)  #225 (line in Coconut source)



        if _coconut_match_check_2 is False:  #207 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def valToDoc:', _coconut_match_args, _coconut_match_kwargs)  #207 (line in Coconut source)




@_coconut_tco  #228 (line in Coconut source)
def _hung(title: Doc, body: Doc) -> Doc:  #228 (line in Coconut source)
    """body after title, or else under it."""  #229 (line in Coconut source)
    return _coconut_tail_call_of(align)(nest(2, sep([title, body])))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hung)  #228 (line in Coconut source)


def _is_infix_atom(v: Value) -> bool:  #233 (line in Coconut source)
    return not (isinstance)(v, (InfixCons, Ratio, Neg))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_infix_atom)  #233 (line in Coconut source)


def _is_atom(v: Value) -> bool:  #236 (line in Coconut source)
    return _is_infix_atom(v) and not ((isinstance)(v, Con) and v.fields)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_atom)  #236 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def _atom_doc(v: Value) -> Doc:  #239 (line in Coconut source)
    if _is_atom(v):  #239 (line in Coconut source)
        return _coconut_tail_call_of(valToDoc)(v)  #239 (line in Coconut source)
    return _coconut_tail_call_of(parens)(align(valToDoc(v)))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_atom_doc)  #239 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def _infix_doc(v: Value) -> Doc:  #242 (line in Coconut source)
    if _is_infix_atom(v):  #242 (line in Coconut source)
        return _coconut_tail_call_of(valToDoc)(v)  #242 (line in Coconut source)
    return _coconut_tail_call_of(parens)(align(valToDoc(v)))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_infix_doc)  #242 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def _block(join: T.Any, open: str, close: str, docs: _coconut.typing.Iterable[Doc]) -> Doc:  #245 (line in Coconut source)
    _coconut_where_items_1 = list(docs)  #249 (line in Coconut source)


    if _coconut_where_items_1:  #246 (line in Coconut source)
        return _coconut_tail_call_of(align)(join([(_coconut_op_U3c_U2b_U3e)(  #246 (line in Coconut source)
            pretty(open if i == 0 else ","), align(d)) for i, d in enumerate(_coconut_where_items_1)] +  #247 (line in Coconut source)
            [pretty(close),]))  #248 (line in Coconut source)
    return _coconut_tail_call_of(pretty)(open + close)  #248 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block)  #245 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def _rendered(doc: Doc) -> str:  #252 (line in Coconut source)
# (the widths that the pretty package uses)
    return _coconut_tail_call_of(renderStrict)(layoutPretty(LayoutOptions(AvailablePerLine(100, 0.67)), doc))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rendered)  #252 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def valToStr(val: Value) -> str:  #257 (line in Coconut source)
    """
    valToStr :: Value -> String
    """  #260 (line in Coconut source)
    return _coconut_tail_call_of(_rendered)(valToDoc(val))  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(valToStr)  #257 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def ppDoc(x: T.Any) -> Doc:  #264 (line in Coconut source)
    """
    ppDoc :: Show a => a -> Doc ann
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of(_shown_doc)(show(x))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ppDoc)  #264 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def _shown_doc(s: str) -> Doc:  #271 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(pretty(s), valToDoc, parseValue(s))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_doc)  #271 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def ppShow(x: T.Any) -> str:  #274 (line in Coconut source)
    """
    ppShow :: Show a => a -> String
    -- like show, but laid out over as many lines as it needs
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(prettyShown)(show(x))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ppShow)  #274 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def prettyShown(s: str) -> str:  #282 (line in Coconut source)
    """ppShow, for the text that show gave for a value."""  #283 (line in Coconut source)
    return _coconut_tail_call_of(_rendered)(_shown_doc(s))  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyShown)  #282 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def ppDocList(xs: _coconut.typing.Iterable[T.Any]) -> Doc:  #287 (line in Coconut source)
    """
    ppDocList :: (Foldable f, Show a) => f a -> Doc ann
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(_block)(vsep, "[", "]", map(ppDoc, toList(xs)))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ppDocList)  #287 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def ppShowList(xs: _coconut.typing.Iterable[T.Any]) -> str:  #294 (line in Coconut source)
    """
    ppShowList :: (Foldable f, Show a) => f a -> String
    -- puts each element on a line of its own
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of(_rendered)(ppDocList(xs))  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ppShowList)  #294 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def pPrint(x: T.Any) -> IO[Unit]:  #302 (line in Coconut source)
    """
    pPrint :: Show a => a -> IO ()
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(putStrLn)(ppShow(x))  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pPrint)  #302 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def pPrintList(xs: _coconut.typing.Iterable[T.Any]) -> IO[Unit]:  #309 (line in Coconut source)
    """
    pPrintList :: (Foldable f, Show a) => f a -> IO ()
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of(putStrLn)(ppShowList(xs))  #313 (line in Coconut source)


# Hiding parts of values:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pPrintList)  #309 (line in Coconut source)


@_coconut_tco  #319 (line in Coconut source)
def hideCon(collapse: bool, hidden: _coconut.typing.Callable[[Name], bool], val: Value) -> Value:  #319 (line in Coconut source)
    """
    hideCon :: Bool -> (Name -> Bool) -> Value -> Value
    -- hides the constructors whose names satisfy hidden, along with any
    --  record fields that hold them (and if collapse, constructors that only
    --  have hidden fields)
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(_hidden, ident, _without(collapse, hidden, val))  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hideCon)  #319 (line in Coconut source)


_hidden: Value = Con("_", [])  #329 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #329 (line in Coconut source)


if TYPE_CHECKING:  #332 (line in Coconut source)
    @_coconut_tco  #332 (line in Coconut source)
    def _without(collapse: bool, hidden: _coconut.typing.Callable[[Name], bool], val: Value) -> Maybe[Value]:  #332 (line in Coconut source)
        """val without what's hidden, or Nothing if that's all of it."""  #332 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #332 (line in Coconut source)
else:  #332 (line in Coconut source)
    @_coconut_tco  #332 (line in Coconut source)
    @_coconut_match_params('3 collapse, hidden, val', {"collapse": 'bool', "hidden": '_coconut.typing.Callable[[Name], bool]', "val": 'Value', "return": 'Maybe[Value]'})  #333 (line in Coconut source)
    def _without(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #332 (line in Coconut source)
        """val without what's hidden, or Nothing if that's all of it."""  #332 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #332 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #332 (line in Coconut source)

        if TYPE_CHECKING:  #332 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #332 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #332 (line in Coconut source)
        if not _coconut_match_check_3:  #335 (line in Coconut source)
            if TYPE_CHECKING:  #335 (line in Coconut source)
                _coconut_match_set_name_hidden = _coconut_sentinel  #335 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #335 (line in Coconut source)
                hidden = _coconut_sentinel  #335 (line in Coconut source)
                x = _coconut_sentinel  #335 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("hidden" not in _coconut_match_kwargs):  #335 (line in Coconut source)
                _coconut_match_set_name_hidden = _coconut_match_args[1]  #335 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2]  #335 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Con):  #335 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is Con and _coconut.len(_coconut_match_temp_32) == 2 else _coconut_match_data_fields(_coconut_match_temp_32, Con, 'Con', 2)  #335 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #335 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_33[0]  #335 (line in Coconut source)
                        if not _coconut_match_kwargs:  #335 (line in Coconut source)
                            _coconut_match_check_3 = True  #335 (line in Coconut source)
            if _coconut_match_check_3:  #335 (line in Coconut source)
                hidden = _coconut_match_set_name_hidden  #335 (line in Coconut source)
                x = _coconut_match_set_name_x  #335 (line in Coconut source)
                if hidden(x):  #335 (line in Coconut source)

                    return nothing  #335 (line in Coconut source)
                else:  #335 (line in Coconut source)
                    _coconut_match_check_3 = False  #335 (line in Coconut source)

        if not _coconut_match_check_3:  #336 (line in Coconut source)
            if TYPE_CHECKING:  #336 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #336 (line in Coconut source)
                _coconut_match_set_name_hidden = _coconut_sentinel  #336 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #336 (line in Coconut source)
                hidden = _coconut_sentinel  #336 (line in Coconut source)
                x = _coconut_sentinel  #336 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("hidden" not in _coconut_match_kwargs):  #336 (line in Coconut source)
                _coconut_match_set_name_hidden = _coconut_match_args[1]  #336 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2]  #336 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Rec):  #336 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is Rec and _coconut.len(_coconut_match_temp_34) == 2 else _coconut_match_data_fields(_coconut_match_temp_34, Rec, 'Rec', 2)  #336 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #336 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_35[0]  #336 (line in Coconut source)
                        if not _coconut_match_kwargs:  #336 (line in Coconut source)
                            _coconut_match_check_3 = True  #336 (line in Coconut source)
            if _coconut_match_check_3:  #336 (line in Coconut source)
                hidden = _coconut_match_set_name_hidden  #336 (line in Coconut source)
                x = _coconut_match_set_name_x  #336 (line in Coconut source)
                if hidden(x):  #336 (line in Coconut source)

                    return nothing  #336 (line in Coconut source)
                else:  #336 (line in Coconut source)
                    _coconut_match_check_3 = False  #336 (line in Coconut source)

        if not _coconut_match_check_3:  #337 (line in Coconut source)
            if TYPE_CHECKING:  #337 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #337 (line in Coconut source)
                _coconut_match_set_name_hidden = _coconut_sentinel  #337 (line in Coconut source)
                _coconut_match_set_name_others = _coconut_sentinel  #337 (line in Coconut source)
                hidden = _coconut_sentinel  #337 (line in Coconut source)
                others = _coconut_sentinel  #337 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("hidden" not in _coconut_match_kwargs):  #337 (line in Coconut source)
                _coconut_match_set_name_hidden = _coconut_match_args[1]  #337 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2]  #337 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, InfixCons):  #337 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is InfixCons and _coconut.len(_coconut_match_temp_36) == 2 else _coconut_match_data_fields(_coconut_match_temp_36, InfixCons, 'InfixCons', 2)  #337 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #337 (line in Coconut source)
                        _coconut_match_set_name_others = _coconut_match_temp_37[1]  #337 (line in Coconut source)
                        if not _coconut_match_kwargs:  #337 (line in Coconut source)
                            _coconut_match_check_3 = True  #337 (line in Coconut source)
            if _coconut_match_check_3:  #337 (line in Coconut source)
                hidden = _coconut_match_set_name_hidden  #337 (line in Coconut source)
                others = _coconut_match_set_name_others  #337 (line in Coconut source)
                if any((hidden(op) for op, _ in others)):  #337 (line in Coconut source)

                    return nothing  #337 (line in Coconut source)
                else:  #337 (line in Coconut source)
                    _coconut_match_check_3 = False  #337 (line in Coconut source)

        if not _coconut_match_check_3:  #338 (line in Coconut source)
            if TYPE_CHECKING:  #338 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #338 (line in Coconut source)
                _coconut_match_set_name_collapse = _coconut_sentinel  #338 (line in Coconut source)
                _coconut_match_set_name_hidden = _coconut_sentinel  #338 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #338 (line in Coconut source)
                _coconut_match_set_name_vs = _coconut_sentinel  #338 (line in Coconut source)
                collapse = _coconut_sentinel  #338 (line in Coconut source)
                hidden = _coconut_sentinel  #338 (line in Coconut source)
                x = _coconut_sentinel  #338 (line in Coconut source)
                vs = _coconut_sentinel  #338 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("collapse" not in _coconut_match_kwargs) and ("hidden" not in _coconut_match_kwargs):  #338 (line in Coconut source)
                _coconut_match_set_name_collapse = _coconut_match_args[0]  #338 (line in Coconut source)
                _coconut_match_set_name_hidden = _coconut_match_args[1]  #338 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[2]  #338 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, Con):  #338 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is Con and _coconut.len(_coconut_match_temp_38) == 2 else _coconut_match_data_fields(_coconut_match_temp_38, Con, 'Con', 2)  #338 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #338 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_39[0]  #338 (line in Coconut source)
                        _coconut_match_set_name_vs = _coconut_match_temp_39[1]  #338 (line in Coconut source)
                        if not _coconut_match_kwargs:  #338 (line in Coconut source)
                            _coconut_match_check_3 = True  #338 (line in Coconut source)
            if _coconut_match_check_3:  #338 (line in Coconut source)
                collapse = _coconut_match_set_name_collapse  #338 (line in Coconut source)
                hidden = _coconut_match_set_name_hidden  #338 (line in Coconut source)
                x = _coconut_match_set_name_x  #338 (line in Coconut source)
                vs = _coconut_match_set_name_vs  #338 (line in Coconut source)

                return _coconut_tail_call_of(_without_all(collapse, hidden, vs).__fmap__)(_coconut_partial(Con, x))  #338 (line in Coconut source)

        if not _coconut_match_check_3:  #339 (line in Coconut source)
            if TYPE_CHECKING:  #339 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #339 (line in Coconut source)
                _coconut_match_set_name_collapse = _coconut_sentinel  #339 (line in Coconut source)
                _coconut_match_set_name_hidden = _coconut_sentinel  #339 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #339 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_sentinel  #339 (line in Coconut source)
                collapse = _coconut_sentinel  #339 (line in Coconut source)
                hidden = _coconut_sentinel  #339 (line in Coconut source)
                x = _coconut_sentinel  #339 (line in Coconut source)
                fields = _coconut_sentinel  #339 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("collapse" not in _coconut_match_kwargs) and ("hidden" not in _coconut_match_kwargs):  #339 (line in Coconut source)
                _coconut_match_set_name_collapse = _coconut_match_args[0]  #339 (line in Coconut source)
                _coconut_match_set_name_hidden = _coconut_match_args[1]  #339 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[2]  #339 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, Rec):  #339 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is Rec and _coconut.len(_coconut_match_temp_40) == 2 else _coconut_match_data_fields(_coconut_match_temp_40, Rec, 'Rec', 2)  #339 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #339 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_41[0]  #339 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_41[1]  #339 (line in Coconut source)
                        if not _coconut_match_kwargs:  #339 (line in Coconut source)
                            _coconut_match_check_3 = True  #339 (line in Coconut source)
            if _coconut_match_check_3:  #339 (line in Coconut source)
                collapse = _coconut_match_set_name_collapse  #339 (line in Coconut source)
                hidden = _coconut_match_set_name_hidden  #339 (line in Coconut source)
                x = _coconut_match_set_name_x  #339 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #339 (line in Coconut source)

                _coconut_where_kept_0 = [  #341 (line in Coconut source)
                    (name, new.x) for name, v in fields for new in [_without(collapse, hidden, v),] if (isinstance)(new, Just)]  #342 (line in Coconut source)
                if collapse and fields and not _coconut_where_kept_0:  #340 (line in Coconut source)
                    return nothing  #340 (line in Coconut source)
                return _coconut_tail_call_of(Just)(Rec(x, _coconut_where_kept_0))  #340 (line in Coconut source)


        if not _coconut_match_check_3:  #344 (line in Coconut source)
            if TYPE_CHECKING:  #344 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #344 (line in Coconut source)
                _coconut_match_set_name_collapse = _coconut_sentinel  #344 (line in Coconut source)
                _coconut_match_set_name_hidden = _coconut_sentinel  #344 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #344 (line in Coconut source)
                _coconut_match_set_name_others = _coconut_sentinel  #344 (line in Coconut source)
                collapse = _coconut_sentinel  #344 (line in Coconut source)
                hidden = _coconut_sentinel  #344 (line in Coconut source)
                v = _coconut_sentinel  #344 (line in Coconut source)
                others = _coconut_sentinel  #344 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("collapse" not in _coconut_match_kwargs) and ("hidden" not in _coconut_match_kwargs):  #344 (line in Coconut source)
                _coconut_match_set_name_collapse = _coconut_match_args[0]  #344 (line in Coconut source)
                _coconut_match_set_name_hidden = _coconut_match_args[1]  #344 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[2]  #344 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, InfixCons):  #344 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is InfixCons and _coconut.len(_coconut_match_temp_42) == 2 else _coconut_match_data_fields(_coconut_match_temp_42, InfixCons, 'InfixCons', 2)  #344 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #344 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_43[0]  #344 (line in Coconut source)
                        _coconut_match_set_name_others = _coconut_match_temp_43[1]  #344 (line in Coconut source)
                        if not _coconut_match_kwargs:  #344 (line in Coconut source)
                            _coconut_match_check_3 = True  #344 (line in Coconut source)
            if _coconut_match_check_3:  #344 (line in Coconut source)
                collapse = _coconut_match_set_name_collapse  #344 (line in Coconut source)
                hidden = _coconut_match_set_name_hidden  #344 (line in Coconut source)
                v = _coconut_match_set_name_v  #344 (line in Coconut source)
                others = _coconut_match_set_name_others  #344 (line in Coconut source)

                return _coconut_tail_call_of(_without_all(collapse, hidden, [v,] + [x for _, x in others]).__fmap__)(  #345 (line in Coconut source)
                    lambda vs: InfixCons(vs[0], list(zip([op for op, _ in others], vs[1:]))))  #346 (line in Coconut source)

        if not _coconut_match_check_3:  #348 (line in Coconut source)
            if TYPE_CHECKING:  #348 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #348 (line in Coconut source)
                _coconut_match_set_name_collapse = _coconut_sentinel  #348 (line in Coconut source)
                _coconut_match_set_name_hidden = _coconut_sentinel  #348 (line in Coconut source)
                _coconut_match_set_name_vs = _coconut_sentinel  #348 (line in Coconut source)
                collapse = _coconut_sentinel  #348 (line in Coconut source)
                hidden = _coconut_sentinel  #348 (line in Coconut source)
                vs = _coconut_sentinel  #348 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("collapse" not in _coconut_match_kwargs) and ("hidden" not in _coconut_match_kwargs):  #348 (line in Coconut source)
                _coconut_match_set_name_collapse = _coconut_match_args[0]  #348 (line in Coconut source)
                _coconut_match_set_name_hidden = _coconut_match_args[1]  #348 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[2]  #348 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, Tuple):  #348 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is Tuple and _coconut.len(_coconut_match_temp_44) == 1 else _coconut_match_data_fields(_coconut_match_temp_44, Tuple, 'Tuple', 1)  #348 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #348 (line in Coconut source)
                        _coconut_match_set_name_vs = _coconut_match_temp_45[0]  #348 (line in Coconut source)
                        if not _coconut_match_kwargs:  #348 (line in Coconut source)
                            _coconut_match_check_3 = True  #348 (line in Coconut source)
            if _coconut_match_check_3:  #348 (line in Coconut source)
                collapse = _coconut_match_set_name_collapse  #348 (line in Coconut source)
                hidden = _coconut_match_set_name_hidden  #348 (line in Coconut source)
                vs = _coconut_match_set_name_vs  #348 (line in Coconut source)

                return _coconut_tail_call_of(_without_all(collapse, hidden, vs).__fmap__)(Tuple)  #348 (line in Coconut source)

        if not _coconut_match_check_3:  #349 (line in Coconut source)
            if TYPE_CHECKING:  #349 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #349 (line in Coconut source)
                _coconut_match_set_name_collapse = _coconut_sentinel  #349 (line in Coconut source)
                _coconut_match_set_name_hidden = _coconut_sentinel  #349 (line in Coconut source)
                _coconut_match_set_name_vs = _coconut_sentinel  #349 (line in Coconut source)
                collapse = _coconut_sentinel  #349 (line in Coconut source)
                hidden = _coconut_sentinel  #349 (line in Coconut source)
                vs = _coconut_sentinel  #349 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("collapse" not in _coconut_match_kwargs) and ("hidden" not in _coconut_match_kwargs):  #349 (line in Coconut source)
                _coconut_match_set_name_collapse = _coconut_match_args[0]  #349 (line in Coconut source)
                _coconut_match_set_name_hidden = _coconut_match_args[1]  #349 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[2]  #349 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, List):  #349 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is List and _coconut.len(_coconut_match_temp_46) == 1 else _coconut_match_data_fields(_coconut_match_temp_46, List, 'List', 1)  #349 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #349 (line in Coconut source)
                        _coconut_match_set_name_vs = _coconut_match_temp_47[0]  #349 (line in Coconut source)
                        if not _coconut_match_kwargs:  #349 (line in Coconut source)
                            _coconut_match_check_3 = True  #349 (line in Coconut source)
            if _coconut_match_check_3:  #349 (line in Coconut source)
                collapse = _coconut_match_set_name_collapse  #349 (line in Coconut source)
                hidden = _coconut_match_set_name_hidden  #349 (line in Coconut source)
                vs = _coconut_match_set_name_vs  #349 (line in Coconut source)

                return _coconut_tail_call_of(_without_all(collapse, hidden, vs).__fmap__)(List)  #349 (line in Coconut source)

        if not _coconut_match_check_3:  #350 (line in Coconut source)
            if TYPE_CHECKING:  #350 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #350 (line in Coconut source)
                _coconut_match_set_name_collapse = _coconut_sentinel  #350 (line in Coconut source)
                _coconut_match_set_name_hidden = _coconut_sentinel  #350 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #350 (line in Coconut source)
                collapse = _coconut_sentinel  #350 (line in Coconut source)
                hidden = _coconut_sentinel  #350 (line in Coconut source)
                v = _coconut_sentinel  #350 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("collapse" not in _coconut_match_kwargs) and ("hidden" not in _coconut_match_kwargs):  #350 (line in Coconut source)
                _coconut_match_set_name_collapse = _coconut_match_args[0]  #350 (line in Coconut source)
                _coconut_match_set_name_hidden = _coconut_match_args[1]  #350 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[2]  #350 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, Neg):  #350 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is Neg and _coconut.len(_coconut_match_temp_48) == 1 else _coconut_match_data_fields(_coconut_match_temp_48, Neg, 'Neg', 1)  #350 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #350 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_49[0]  #350 (line in Coconut source)
                        if not _coconut_match_kwargs:  #350 (line in Coconut source)
                            _coconut_match_check_3 = True  #350 (line in Coconut source)
            if _coconut_match_check_3:  #350 (line in Coconut source)
                collapse = _coconut_match_set_name_collapse  #350 (line in Coconut source)
                hidden = _coconut_match_set_name_hidden  #350 (line in Coconut source)
                v = _coconut_match_set_name_v  #350 (line in Coconut source)

                return _coconut_tail_call_of(_without(collapse, hidden, v).__fmap__)(Neg)  #350 (line in Coconut source)

        if not _coconut_match_check_3:  #351 (line in Coconut source)
            if TYPE_CHECKING:  #351 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #351 (line in Coconut source)
                _coconut_match_set_name_collapse = _coconut_sentinel  #351 (line in Coconut source)
                _coconut_match_set_name_hidden = _coconut_sentinel  #351 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #351 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #351 (line in Coconut source)
                collapse = _coconut_sentinel  #351 (line in Coconut source)
                hidden = _coconut_sentinel  #351 (line in Coconut source)
                x = _coconut_sentinel  #351 (line in Coconut source)
                y = _coconut_sentinel  #351 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("collapse" not in _coconut_match_kwargs) and ("hidden" not in _coconut_match_kwargs):  #351 (line in Coconut source)
                _coconut_match_set_name_collapse = _coconut_match_args[0]  #351 (line in Coconut source)
                _coconut_match_set_name_hidden = _coconut_match_args[1]  #351 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[2]  #351 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, Ratio):  #351 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_temp_50 if _coconut_type(_coconut_match_temp_50) is Ratio and _coconut.len(_coconut_match_temp_50) == 2 else _coconut_match_data_fields(_coconut_match_temp_50, Ratio, 'Ratio', 2)  #351 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #351 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_51[0]  #351 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_51[1]  #351 (line in Coconut source)
                        if not _coconut_match_kwargs:  #351 (line in Coconut source)
                            _coconut_match_check_3 = True  #351 (line in Coconut source)
            if _coconut_match_check_3:  #351 (line in Coconut source)
                collapse = _coconut_match_set_name_collapse  #351 (line in Coconut source)
                hidden = _coconut_match_set_name_hidden  #351 (line in Coconut source)
                x = _coconut_match_set_name_x  #351 (line in Coconut source)
                y = _coconut_match_set_name_y  #351 (line in Coconut source)

                return _coconut_tail_call_of(_without_all(collapse, hidden, [x, y]).__fmap__)(lambda vs: Ratio(vs[0], vs[1]))  #352 (line in Coconut source)

        if not _coconut_match_check_3:  #353 (line in Coconut source)
            if TYPE_CHECKING:  #353 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #353 (line in Coconut source)
                _coconut_match_set_name_literal = _coconut_sentinel  #353 (line in Coconut source)
                literal = _coconut_sentinel  #353 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("literal" in _coconut_match_kwargs)):  #353 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("literal")  #353 (line in Coconut source)
                _coconut_match_set_name_literal = _coconut_match_temp_52  #353 (line in Coconut source)
                if not _coconut_match_kwargs:  #353 (line in Coconut source)
                    _coconut_match_check_3 = True  #353 (line in Coconut source)
            if _coconut_match_check_3:  #353 (line in Coconut source)
                literal = _coconut_match_set_name_literal  #353 (line in Coconut source)

                return _coconut_tail_call_of(Just)(literal)  #353 (line in Coconut source)



        if _coconut_match_check_3 is False:  #332 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _without:', _coconut_match_args, _coconut_match_kwargs)  #332 (line in Coconut source)




@_coconut_tco  #356 (line in Coconut source)
def _without_all(collapse: bool, hidden: _coconut.typing.Callable[[Name], bool], vals: _coconut.typing.Sequence[Value]) -> Maybe[T.List[Value]]:  #356 (line in Coconut source)
    _coconut_where_news_0 = [_without(collapse, hidden, v) for v in vals]  #360 (line in Coconut source)


    if collapse and vals and all(((isinstance)(new, Nothing) for new in _coconut_where_news_0)):  #357 (line in Coconut source)
        return nothing  #357 (line in Coconut source)
    return _coconut_tail_call_of(Just)(  #357 (line in Coconut source)
        [maybe(_hidden, ident, new) for new in _coconut_where_news_0])  #358 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_all)  #356 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #363 (line in Coconut source)
if TYPE_CHECKING:  #363 (line in Coconut source)
    class _coconut_data_fields_PreProc(_coconut.typing.Tuple['_coconut.typing.Callable[[Value], Value]', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #363 (line in Coconut source)
        __match_args__ = ('preprocess', 'x')  #363 (line in Coconut source)
        def __new__(cls, preprocess: '_coconut.typing.Callable[[Value], Value]', x: '_coconut_typevar_A_0'):  #363 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #363 (line in Coconut source)
        @_coconut.property  #363 (line in Coconut source)
        def preprocess(self) -> '_coconut.typing.Callable[[Value], Value]':  #363 (line in Coconut source)
            raise _coconut.NotImplementedError()  #363 (line in Coconut source)
        @_coconut.property  #363 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #363 (line in Coconut source)
            raise _coconut.NotImplementedError()  #363 (line in Coconut source)
else:  #363 (line in Coconut source)
    class _coconut_data_fields_PreProc(_coconut.typing.NamedTuple("PreProc", [("preprocess", '_coconut.typing.Callable[[Value], Value]'), ("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #363 (line in Coconut source)
        __slots__ = ()  #363 (line in Coconut source)
class PreProc(_coconut_data_fields_PreProc[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #363 (line in Coconut source)
    """
    data PreProc a = PreProc (Value -> Value) a
    -- a value that's changed before it's shown, such as by hideCon
    """  #367 (line in Coconut source)

    __slots__ = ()  #363 (line in Coconut source)
    _coconut_is_data = True  #363 (line in Coconut source)
    __match_args__ = ('preprocess', 'x')  #363 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #363 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #363 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #363 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #363 (line in Coconut source)
    def __eq__(self, other):  #363 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #363 (line in Coconut source)
    def __hash__(self):  #363 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #363 (line in Coconut source)
    if not TYPE_CHECKING:  #363 (line in Coconut source)
        preprocess: _coconut.typing.Callable[[Value], Value]  #363 (line in Coconut source)
        x: _coconut_typevar_A_0  #363 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #363 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #363 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #363 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #363 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #363 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (preprocess, x,) = _coconut.data_field_getters(2)  #363 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #363 (line in Coconut source)

    def __showsPrec__(self, d: int) -> (_coconut.typing.Callable[[str], str]):  #369 (line in Coconut source)
        shown = showsPrec(d, self.x)("")  #370 (line in Coconut source)
        new = maybe(shown, _coconut_base_compose(self.preprocess, (valToStr, 0, False)), parseValue(shown))  #371 (line in Coconut source)
        return (_coconut_left_section(_coconut.operator.add, (f"({new})" if shown.startswith("(") and not new.startswith("(") else new)))  #372 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('preprocess', 'x'))  #372 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #375 (line in Coconut source)

def ppHide(hidden: _coconut.typing.Callable[[Name], bool], x: _coconut_typevar_A_1) -> PreProc[_coconut_typevar_A_1]:  #375 (line in Coconut source)
    """
    ppHide :: (Name -> Bool) -> a -> PreProc a
    -- hides the constructors whose names satisfy hidden when x is shown
    """  #379 (line in Coconut source)
    return PreProc(_coconut_partial(hideCon, False, hidden), x)  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ppHide)  #375 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #383 (line in Coconut source)

def ppHideNested(hidden: _coconut.typing.Callable[[Name], bool], x: _coconut_typevar_A_2) -> PreProc[_coconut_typevar_A_2]:  #383 (line in Coconut source)
    """
    ppHideNested :: (Name -> Bool) -> a -> PreProc a
    -- ppHide, which also hides what's left with only hidden fields
    """  #387 (line in Coconut source)
    return PreProc(_coconut_partial(hideCon, True, hidden), x)  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ppHideNested)  #383 (line in Coconut source)


__all__ = [  #391 (line in Coconut source)
    "Name",  #392 (line in Coconut source)
    "Value",  #393 (line in Coconut source)
    "Con",  #394 (line in Coconut source)
    "InfixCons",  #395 (line in Coconut source)
    "Rec",  #396 (line in Coconut source)
    "Tuple",  #397 (line in Coconut source)
    "List",  #398 (line in Coconut source)
    "Neg",  #399 (line in Coconut source)
    "Ratio",  #400 (line in Coconut source)
    "Integer",  #401 (line in Coconut source)
    "Float",  #402 (line in Coconut source)
    "Char",  #403 (line in Coconut source)
    "String",  #404 (line in Coconut source)
    "Date",  #405 (line in Coconut source)
    "Time",  #406 (line in Coconut source)
    "Quote",  #407 (line in Coconut source)
    "reify",  #408 (line in Coconut source)
    "parseValue",  #409 (line in Coconut source)
    "valToDoc",  #410 (line in Coconut source)
    "valToStr",  #411 (line in Coconut source)
    "ppDoc",  #412 (line in Coconut source)
    "ppShow",  #413 (line in Coconut source)
    "prettyShown",  #414 (line in Coconut source)
    "ppDocList",  #415 (line in Coconut source)
    "ppShowList",  #416 (line in Coconut source)
    "pPrint",  #417 (line in Coconut source)
    "pPrintList",  #418 (line in Coconut source)
    "hideCon",  #419 (line in Coconut source)
    "PreProc",  #420 (line in Coconut source)
    "ppHide",  #421 (line in Coconut source)
    "ppHideNested"]  #422 (line in Coconut source)

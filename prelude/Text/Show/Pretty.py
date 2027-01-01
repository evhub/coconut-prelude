#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x501bbb97

# Compiled with Coconut version 3.4.0-post_dev142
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)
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
from prelude.Prettyprinter.Render.Text import renderStrict  #54 (line in Coconut source)

if TYPE_CHECKING:  #56 (line in Coconut source)
    Name = _coconut.TypeAliasType("Name", 'str')  # type: _coconut.typing.TypeAlias  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    Name = _coconut_type_alias('Name', 'str', _coconut.globals())  #56 (line in Coconut source)



class _coconut_union_Value(_coconut.union_base):  #59 (line in Coconut source)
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
    """  #76 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    if TYPE_CHECKING:  #59 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Con], _coconut.typing.Type[InfixCons], _coconut.typing.Type[Rec], _coconut.typing.Type[Tuple], _coconut.typing.Type[List], _coconut.typing.Type[Neg], _coconut.typing.Type[Ratio], _coconut.typing.Type[Integer], _coconut.typing.Type[Float], _coconut.typing.Type[Char], _coconut.typing.Type[String], _coconut.typing.Type[Date], _coconut.typing.Type[Time], _coconut.typing.Type[Quote]], ...]]'  #59 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Value]]'  #59 (line in Coconut source)
    else:  #59 (line in Coconut source)
        _coconut_union_variants = ('Con', 'InfixCons', 'Rec', 'Tuple', 'List', 'Neg', 'Ratio', 'Integer', 'Float', 'Char', 'String', 'Date', 'Time', 'Quote')  #59 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Value = _coconut.class_named(_coconut_py_str('Value'))(_coconut_union_Value)  #59 (line in Coconut source)
class Con(_coconut_union_Value, _coconut.NamedTuple("Con", [("name", 'Name'), ("fields", '_coconut.typing.Sequence[Value]')]), _coconut.union_variant):  #77 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ('name', 'fields')  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        name: Name  #77 (line in Coconut source)
        fields: _coconut.typing.Sequence[Value]  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, fields,) = _coconut.data_field_getters(2)  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'fields'))  #77 (line in Coconut source)
class InfixCons(_coconut_union_Value, _coconut.NamedTuple("InfixCons", [("first", 'Value'), ("others", '_coconut.typing.Sequence[(_coconut.typing.Tuple[Name, Value])]')]), _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('first', 'others')  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        first: Value  #78 (line in Coconut source)
        others: _coconut.typing.Sequence[(_coconut.typing.Tuple[Name, Value])]  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, others,) = _coconut.data_field_getters(2)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'others'))  #78 (line in Coconut source)
class Rec(_coconut_union_Value, _coconut.NamedTuple("Rec", [("name", 'Name'), ("named", '_coconut.typing.Sequence[(_coconut.typing.Tuple[Name, Value])]')]), _coconut.union_variant):  #79 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ('name', 'named')  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        name: Name  #79 (line in Coconut source)
        named: _coconut.typing.Sequence[(_coconut.typing.Tuple[Name, Value])]  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, named,) = _coconut.data_field_getters(2)  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'named'))  #79 (line in Coconut source)
class Tuple(_coconut_union_Value, _coconut.NamedTuple("Tuple", [("items", '_coconut.typing.Sequence[Value]')]), _coconut.union_variant):  #80 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('items',)  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        items: _coconut.typing.Sequence[Value]  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (items,) = _coconut.data_field_getters(1)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('items',))  #80 (line in Coconut source)
class List(_coconut_union_Value, _coconut.NamedTuple("List", [("items", '_coconut.typing.Sequence[Value]')]), _coconut.union_variant):  #81 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('items',)  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        items: _coconut.typing.Sequence[Value]  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (items,) = _coconut.data_field_getters(1)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('items',))  #81 (line in Coconut source)
class Neg(_coconut_union_Value, _coconut.NamedTuple("Neg", [("positive", 'Value')]), _coconut.union_variant):  #82 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ('positive',)  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        positive: Value  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (positive,) = _coconut.data_field_getters(1)  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('positive',))  #82 (line in Coconut source)
class Ratio(_coconut_union_Value, _coconut.NamedTuple("Ratio", [("top", 'Value'), ("bottom", 'Value')]), _coconut.union_variant):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('top', 'bottom')  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        top: Value  #83 (line in Coconut source)
        bottom: Value  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (top, bottom,) = _coconut.data_field_getters(2)  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('top', 'bottom'))  #83 (line in Coconut source)
class Integer(_coconut_union_Value, _coconut.NamedTuple("Integer", [("text", 'str')]), _coconut.union_variant):  #84 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ('text',)  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        text: str  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #84 (line in Coconut source)
class Float(_coconut_union_Value, _coconut.NamedTuple("Float", [("text", 'str')]), _coconut.union_variant):  #85 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('text',)  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        text: str  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #85 (line in Coconut source)
class Char(_coconut_union_Value, _coconut.NamedTuple("Char", [("text", 'str')]), _coconut.union_variant):  #86 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ('text',)  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        text: str  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #86 (line in Coconut source)
class String(_coconut_union_Value, _coconut.NamedTuple("String", [("text", 'str')]), _coconut.union_variant):  #87 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('text',)  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        text: str  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #87 (line in Coconut source)
class Date(_coconut_union_Value, _coconut.NamedTuple("Date", [("text", 'str')]), _coconut.union_variant):  #88 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('text',)  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        text: str  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #88 (line in Coconut source)
class Time(_coconut_union_Value, _coconut.NamedTuple("Time", [("text", 'str')]), _coconut.union_variant):  #89 (line in Coconut source)
    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ('text',)  #89 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        text: str  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #89 (line in Coconut source)
class Quote(_coconut_union_Value, _coconut.NamedTuple("Quote", [("text", 'str')]), _coconut.union_variant):  #90 (line in Coconut source)
    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ('text',)  #90 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        text: str  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #90 (line in Coconut source)


# Reading values:


if TYPE_CHECKING:  #59 (line in Coconut source)
    Value: _coconut.typing.TypeAlias = Con | InfixCons | Rec | Tuple | List | Neg | Ratio | Integer | Float | Char | String | Date | Time | Quote  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    _coconut_union_Value.__union_variants__ = (Con, InfixCons, Rec, Tuple, List, Neg, Ratio, Integer, Float, Char, String, Date, Time, Quote)  #59 (line in Coconut source)
    _coconut_union_Value.__union__ = _coconut_union_Value  #59 (line in Coconut source)
    Value = _coconut_union_Value  #59 (line in Coconut source)

class _Token(_coconut.NamedTuple("_Token", [("kind", 'str'), ("text", 'str')])):  #96 (line in Coconut source)
    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('kind', 'text')  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        kind: str  #96 (line in Coconut source)
        text: str  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kind, text,) = _coconut.data_field_getters(2)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kind', 'text'))  #96 (line in Coconut source)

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
""", _re.VERBOSE | _re.DOTALL)  #111 (line in Coconut source)


def _lexed(s: str) -> T.List[_Token]:  #114 (line in Coconut source)
    return [  #115 (line in Coconut source)
        _Token(m.lastgroup or "unknown", m.group())  #116 (line in Coconut source)
        for m in _tokens.finditer(s)  #117 (line in Coconut source)
        if m.lastgroup != "space"]  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lexed)  #114 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def _satisfying(pred: _coconut.typing.Callable[[_Token], bool]) -> Parsec[str]:  #122 (line in Coconut source)
    return _coconut_tail_call_of(token)(show, const(initialPos("")), lambda t: Just(t.text) if pred(t) else nothing)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_satisfying)  #122 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def _exactly(s: str) -> Parsec[str]:  #126 (line in Coconut source)
    return _coconut_tail_call_of(_satisfying)(  #126 (line in Coconut source)
        ((lambda _: _.text == s and _.kind in ("special", "symbol")) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _.text == s and _.kind in ("special", "symbol"))))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exactly)  #126 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def _kind(kind: str) -> Parsec[str]:  #131 (line in Coconut source)
    return _coconut_tail_call_of(_satisfying)(((lambda _: _.kind == kind) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _.kind == kind)))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kind)  #131 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def _wrapped(open: str, p: T.Any, close: str) -> Parsec[T.Any]:  #134 (line in Coconut source)
    return _coconut_tail_call_of(between)(  #134 (line in Coconut source)
        _exactly(open), _exactly(close), p)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrapped)  #134 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def _literal(kind: str, make: _coconut.typing.Callable[[str], Value]) -> Parsec[Value]:  #139 (line in Coconut source)
    return _coconut_tail_call_of(_kind(kind).__fmap__)(make)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_literal)  #139 (line in Coconut source)


_value: Parsec[Value] = lazy(lambda: _app.__bind__(  #142 (line in Coconut source)
    lambda v: (  #143 (line in Coconut source)
        _exactly("%").__bind__(lambda _: _app).__fmap__(_coconut_partial(Ratio, v))  #144 (line in Coconut source)
        .__alt__(many1(_infix_part).__fmap__(_coconut_partial(InfixCons, v)))  #145 (line in Coconut source)
        .__alt__(T.cast(T.Any, _always(v))))))  #146 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #142 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def _always(x: T.Any) -> Parsec[T.Any]:  #151 (line in Coconut source)
    return _coconut_tail_call_of(many(parserZero).__fmap__)(const(x))  #151 (line in Coconut source)


# (an operator in parentheses, a name, or something like <function>)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_always)  #151 (line in Coconut source)


_con: Parsec[str] = choice([  #155 (line in Coconut source)
    _kind("name"),  #156 (line in Coconut source)
    try_(_wrapped("(", _kind("symbol"), ")")).__fmap__(lambda op: f"({op})"),  #157 (line in Coconut source)
    try_(_wrapped("<", _kind("name"), ">")).__fmap__(lambda name: f"<{name}>")])  #158 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #155 (line in Coconut source)

_field: Parsec[(_coconut.typing.Tuple[Name, Value])] = _kind("name").__bind__(  #161 (line in Coconut source)
    lambda name: _exactly("=").__bind__(lambda _: _value).__fmap__(lambda v: (name, v)))  #162 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #161 (line in Coconut source)

_atom: Parsec[Value] = choice([  #165 (line in Coconut source)
    _con.__bind__(lambda name: option(  #166 (line in Coconut source)
        Con(name, []),  #167 (line in Coconut source)
        _wrapped("{", sepBy(_field, _exactly(",")), "}").__fmap__(_coconut_partial(Rec, name)))),  #168 (line in Coconut source)
    _wrapped("(", sepBy(_value, _exactly(",")), ")").__fmap__(  #170 (line in Coconut source)
        lambda vs: vs[0] if len(vs) == 1 else Tuple(vs)),  #171 (line in Coconut source)
    _wrapped("[", sepBy(_value, _exactly(",")), "]").__fmap__(List),  #173 (line in Coconut source)
    _literal("integer", Integer),  #174 (line in Coconut source)
    _literal("float", Float),  #175 (line in Coconut source)
    _literal("string", String),  #176 (line in Coconut source)
    _literal("char", Char),  #177 (line in Coconut source)
    _literal("date", Date),  #178 (line in Coconut source)
    _literal("time", Time),  #179 (line in Coconut source)
    _literal("quote", Quote)])  #180 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #165 (line in Coconut source)

_app: Parsec[Value] = (  #183 (line in Coconut source)
    _exactly("-").__bind__(lambda _: _atom).__fmap__(Neg)  #184 (line in Coconut source)
    .__alt__(many1(_atom).__fmap__(lambda vs: _applied(vs))))  #185 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #183 (line in Coconut source)

_infix_part: Parsec[(_coconut.typing.Tuple[Name, Value])] = (  #188 (line in Coconut source)
    _satisfying(((lambda _: _.kind == "symbol" and _.text != "=") if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _.kind == "symbol" and _.text != "=")))  #189 (line in Coconut source)
    .__alt__(_wrapped("`", _kind("name"), "`").__fmap__(lambda name: f"`{name}`"))  #190 (line in Coconut source)
    .__bind__(lambda op: _app.__fmap__(lambda v: (op, v))))  #191 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #188 (line in Coconut source)


if TYPE_CHECKING:  #195 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    def _applied(vs: T.List[Value]) -> Value:  #195 (line in Coconut source)
        """The application of the first value to the others."""  #195 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((vs,)))  #198 (line in Coconut source)
        if _coconut.isinstance(vs, _coconut.abc.Sequence) and _coconut.len(vs) == 1:  #198 (line in Coconut source)
            _coconut_case_v_0 = vs[0]  # pyright: ignore[reportGeneralTypeIssues]  #198 (line in Coconut source)
            return _coconut_case_v_0  #198 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((vs,)))  #199 (line in Coconut source)
        if _coconut.isinstance(vs, _coconut.abc.Sequence) and _coconut.len(vs) >= 1 and _coconut.bool():  #199 (line in Coconut source)
            _coconut_case_item_0 = vs[0]  # pyright: ignore[reportGeneralTypeIssues]  #199 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Con)  #199 (line in Coconut source)
            assert _coconut_case_item_0.name == ""  #199 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0.fields, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0.fields, (_coconut.str, _coconut.bytes))  #199 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0.fields) == 0  #199 (line in Coconut source)
            _coconut_case_vs_0 = _coconut.list(vs)[1:]  #199 (line in Coconut source)
            return _applied(_coconut_case_vs_0)  #199 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((vs,)))  #200 (line in Coconut source)
        if _coconut.isinstance(vs, _coconut.abc.Sequence) and _coconut.len(vs) >= 1 and _coconut.bool():  #200 (line in Coconut source)
            _coconut_case_item_1 = vs[0]  # pyright: ignore[reportGeneralTypeIssues]  #200 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Con)  #200 (line in Coconut source)
            x = _coconut_case_item_1.name  #200 (line in Coconut source)
            args = _coconut_case_item_1.fields  #200 (line in Coconut source)
            _coconut_case_vs_1 = _coconut.list(vs)[1:]  #200 (line in Coconut source)
            return Con(x, [*args, *_coconut_case_vs_1])  #200 (line in Coconut source)
        # (not something that Haskell shows, so the constructor has no name)
        return Con(  #202 (line in Coconut source)
            "", [  #203 (line in Coconut source)
                w  #205 (line in Coconut source)
                for v in vs  #206 (line in Coconut source)
                for w in (v.fields if (_coconut.isinstance)(v, Con) and not v.name else [v,])])  #207 (line in Coconut source)


else:  #195 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    @_coconut_match_params('0 vs', {"vs": 'T.List[Value]', "return": 'Value'})  #195 (line in Coconut source)
    def _applied(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #195 (line in Coconut source)
        """The application of the first value to the others."""  #195 (line in Coconut source)
        while True:  #195 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #195 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #195 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #195 (line in Coconut source)
            if not _coconut_match_check_0:  #198 (line in Coconut source)
                if not TYPE_CHECKING:  #198 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #198 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #198 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #198 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[0]  #198 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 1):  #198 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_0[0]  #198 (line in Coconut source)
                            if not _coconut_match_kwargs:  #198 (line in Coconut source)
                                _coconut_match_check_0 = True  #198 (line in Coconut source)
                    if _coconut_match_check_0:  #198 (line in Coconut source)
                        v = _coconut_match_set_name_v  #198 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #198 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([v])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #198 (line in Coconut source)

                        return v  #198 (line in Coconut source)

            if not _coconut_match_check_0:  #199 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #199 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #199 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_args[0]  #199 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) >= 1):  #199 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_match_temp_1[0]  #199 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_2, Con):  #199 (line in Coconut source)
                                _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Con and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, Con, 'Con', 2)  #199 (line in Coconut source)
                                _coconut_match_temp_4 = _coconut.list(_coconut_match_temp_1)[1:]  #199 (line in Coconut source)
                                if (_coconut_match_temp_3 is not None) and (_coconut_match_temp_3[0] == ""):  #199 (line in Coconut source)
                                    _coconut_match_temp_5 = _coconut_match_temp_3[1]  #199 (line in Coconut source)
                                    _coconut_match_set_name_vs = _coconut_match_temp_4  #199 (line in Coconut source)
                                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 0):  #199 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #199 (line in Coconut source)
                                            _coconut_match_check_0 = True  #199 (line in Coconut source)
                    if _coconut_match_check_0:  #199 (line in Coconut source)
                        vs = _coconut_match_set_name_vs  #199 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #199 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([Con("", [])] + vs)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #199 (line in Coconut source)

                        try:  #199 (line in Coconut source)
                            _coconut_tre_check_0 = _applied is _coconut_recursive_func_0  #199 (line in Coconut source)
                        except _coconut.NameError:  #199 (line in Coconut source)
                            _coconut_tre_check_0 = False  #199 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #199 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (vs,), {}  #199 (line in Coconut source)
                            continue  #199 (line in Coconut source)
                        else:  #199 (line in Coconut source)
                            return _coconut_tail_call_of(_applied)(vs)  #199 (line in Coconut source)


            if not _coconut_match_check_0:  #200 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #200 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #200 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[0]  #200 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) >= 1):  #200 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_temp_6[0]  #200 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_7, Con):  #200 (line in Coconut source)
                                _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is Con and _coconut.len(_coconut_match_temp_7) == 2 else _coconut_match_data_fields(_coconut_match_temp_7, Con, 'Con', 2)  #200 (line in Coconut source)
                                _coconut_match_temp_9 = _coconut.list(_coconut_match_temp_6)[1:]  #200 (line in Coconut source)
                                if _coconut_match_temp_8 is not None:  #200 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_8[0]  #200 (line in Coconut source)
                                    _coconut_match_set_name_args = _coconut_match_temp_8[1]  #200 (line in Coconut source)
                                    _coconut_match_set_name_vs = _coconut_match_temp_9  #200 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #200 (line in Coconut source)
                                        _coconut_match_check_0 = True  #200 (line in Coconut source)
                    if _coconut_match_check_0:  #200 (line in Coconut source)
                        x = _coconut_match_set_name_x  #200 (line in Coconut source)
                        args = _coconut_match_set_name_args  #200 (line in Coconut source)
                        vs = _coconut_match_set_name_vs  #200 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #200 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([Con(x, args)] + vs)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #200 (line in Coconut source)

                        return Con(x, [*args, *vs])  #200 (line in Coconut source)


            if not _coconut_match_check_0:  #202 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("vs" in _coconut_match_kwargs)):  #202 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("vs")  #202 (line in Coconut source)
                    _coconut_match_set_name_vs = _coconut_match_temp_10  #202 (line in Coconut source)
                    if not _coconut_match_kwargs:  #202 (line in Coconut source)
                        _coconut_match_check_0 = True  #202 (line in Coconut source)
                if _coconut_match_check_0:  #202 (line in Coconut source)
                    vs = _coconut_match_set_name_vs  #202 (line in Coconut source)

                    return Con(  #202 (line in Coconut source)
                        "", [  #203 (line in Coconut source)
                            w  #205 (line in Coconut source)
                            for v in vs  #206 (line in Coconut source)
                            for w in (v.fields if (_coconut.isinstance)(v, Con) and not v.name else [v,])])  #207 (line in Coconut source)



            if _coconut_match_check_0 is False:  #195 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _applied', _coconut_match_args, _coconut_match_kwargs)  #195 (line in Coconut source)
            return None  #195 (line in Coconut source)

    _coconut_recursive_func_0 = _applied  #195 (line in Coconut source)



@_coconut_tco  #212 (line in Coconut source)
def parseValue(s: str) -> Maybe[Value]:  #212 (line in Coconut source)
    """
    parseValue :: String -> Maybe Value
    -- reads text in the form that show gives
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of((_found))(parse(_value.__bind__(lambda v: eof.__fmap__(const(v))), "", _lexed(s)))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseValue)  #212 (line in Coconut source)


if TYPE_CHECKING:  #220 (line in Coconut source)
    @_coconut_tco  #220 (line in Coconut source)
    def _found(result: T.Any) -> Maybe[Value]:  #220 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #220 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #220 (line in Coconut source)
                pass  #220 (line in Coconut source)
            else:  #220 (line in Coconut source)
                _coconut.match_must_be_total(result)  #220 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #222 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #223 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #222 (line in Coconut source)
            v = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #222 (line in Coconut source)
            return Just(v)  #222 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #223 (line in Coconut source)
            return nothing  #223 (line in Coconut source)


        raise _coconut.NotImplementedError  #220 (line in Coconut source)
else:  #220 (line in Coconut source)
    @_coconut_tco  #220 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'T.Any', "return": 'Maybe[Value]'})  #220 (line in Coconut source)
    def _found(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #220 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #220 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #220 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #220 (line in Coconut source)
        if not _coconut_match_check_1:  #222 (line in Coconut source)
            if _coconut_match_args_len == 1:  #222 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #222 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #222 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Right, 'Right', 1)  # type: _coconut_matched_fields  #222 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #222 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_12[0]  #222 (line in Coconut source)
                        if not _coconut_match_kwargs:  #222 (line in Coconut source)
                            _coconut_match_check_1 = True  #222 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #222 (line in Coconut source)
                        _coconut_match_check_1 = None  #222 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_11, Right, 'Right', 1, ())  #222 (line in Coconut source)
            if _coconut_match_check_1:  #222 (line in Coconut source)
                v = _coconut_match_set_name_v  #222 (line in Coconut source)

                return _coconut_tail_call_of(Just)(v)  #222 (line in Coconut source)

        if not _coconut_match_check_1:  #223 (line in Coconut source)
            if _coconut_match_args_len == 1:  #223 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #223 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #223 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Left, 'Left', 1)  # type: _coconut_matched_fields  #223 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #223 (line in Coconut source)
                        if not _coconut_match_kwargs:  #223 (line in Coconut source)
                            _coconut_match_check_1 = True  #223 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #223 (line in Coconut source)
                        _coconut_match_check_1 = None  #223 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_13, Left, 'Left', 1, ())  #223 (line in Coconut source)
            if _coconut_match_check_1:  #223 (line in Coconut source)

                return nothing  #223 (line in Coconut source)



        if not _coconut_match_check_1:  #220 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _found', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #220 (line in Coconut source)




@_coconut_tco  #226 (line in Coconut source)
def reify(x: T.Any) -> Maybe[Value]:  #226 (line in Coconut source)
    """
    reify :: Show a => a -> Maybe Value
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(parseValue)(show(x))  #230 (line in Coconut source)


# Laying them out:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reify)  #226 (line in Coconut source)


if TYPE_CHECKING:  #236 (line in Coconut source)
    @_coconut_tco  #236 (line in Coconut source)
    def valToDoc(val: Value) -> Doc:  #236 (line in Coconut source)
        """
    valToDoc :: Value -> Doc ann
    -- a document for the Prettyprinter package
    """  #236 (line in Coconut source)

        if _coconut.isinstance(val, Con) and val.name == "":  #242 (line in Coconut source)
            _coconut_case_vs_2 = val.fields  #242 (line in Coconut source)
            return align(sep(map(_atom_doc, _coconut_case_vs_2)))  #242 (line in Coconut source)
        if _coconut.isinstance(val, Con):  #243 (line in Coconut source)
            _coconut_case_c_0 = val.name  #244 (line in Coconut source)
            _coconut_case_vs_3 = val.fields  #244 (line in Coconut source)
            return (_hung(pretty(_coconut_case_c_0), align(sep(map(_atom_doc, _coconut_case_vs_3)))) if _coconut_case_vs_3 else pretty(_coconut_case_c_0))  #244 (line in Coconut source)
        if _coconut.isinstance(val, InfixCons):  #246 (line in Coconut source)
            _coconut_case_v_1 = val.first  #246 (line in Coconut source)
            others = val.others  #246 (line in Coconut source)
            _coconut_where_items_0 = [_infix_doc(x) for x in [_coconut_case_v_1,] + [x for _, x in others]]  #247 (line in Coconut source)
            _coconut_where_docs_0 = [(_coconut_op_U3c_U2b_U3e)(x, pretty(op)) for x, (op, _) in zip(_coconut_where_items_0, others)] + _coconut_where_items_0[-1:]  #248 (line in Coconut source)
            return _hung(_coconut_where_docs_0[0], align(sep(_coconut_where_docs_0[1:])))  #246 (line in Coconut source)

        if _coconut.isinstance(val, Rec):  #249 (line in Coconut source)
            _coconut_case_c_1 = val.name  #253 (line in Coconut source)
            fields = val.named  #249 (line in Coconut source)
            return _hung(pretty(_coconut_case_c_1), _block(  #249 (line in Coconut source)
                sep,  #250 (line in Coconut source)
                "{",  #251 (line in Coconut source)
                "}",  #252 (line in Coconut source)
                [_hung(hcat([pretty(name), pretty(" =")]), valToDoc(v)) for name, v in fields]))  #253 (line in Coconut source)
        if _coconut.isinstance(val, List):  #255 (line in Coconut source)
            _coconut_case_vs_4 = val.items  #255 (line in Coconut source)
            return _block(sep, "[", "]", map(valToDoc, _coconut_case_vs_4))  #255 (line in Coconut source)
        if _coconut.isinstance(val, Tuple):  #256 (line in Coconut source)
            _coconut_case_vs_5 = val.items  #256 (line in Coconut source)
            return _block(sep, "(", ")", map(valToDoc, _coconut_case_vs_5))  #256 (line in Coconut source)
        if _coconut.isinstance(val, Neg):  #257 (line in Coconut source)
            _coconut_case_v_2 = val.positive  #257 (line in Coconut source)
            return hcat([pretty("-"), _atom_doc(_coconut_case_v_2)])  #257 (line in Coconut source)
        if _coconut.isinstance(val, Ratio):  #258 (line in Coconut source)
            _coconut_case_x_0 = val.top  #258 (line in Coconut source)
            y = val.bottom  #258 (line in Coconut source)
            return _hung((_coconut_op_U3c_U2b_U3e)(_atom_doc(_coconut_case_x_0), pretty("%")), _atom_doc(y))  #258 (line in Coconut source)
        literal = val  #259 (line in Coconut source)
        return pretty(literal.text)  #259 (line in Coconut source)


else:  #236 (line in Coconut source)
    @_coconut_tco  #236 (line in Coconut source)
    @_coconut_match_params('1 val', {"val": 'Value', "return": 'Doc'})  #236 (line in Coconut source)
    def valToDoc(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #236 (line in Coconut source)
        """
    valToDoc :: Value -> Doc ann
    -- a document for the Prettyprinter package
    """  #236 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #236 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #236 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #236 (line in Coconut source)
        if not _coconut_match_check_2:  #242 (line in Coconut source)
            if not TYPE_CHECKING:  #242 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], Con)) if _coconut_match_args_len == 1 else False  #242 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #242 (line in Coconut source)
                if _coconut_match_args_len == 1:  #242 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #242 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_15, Con)):  #242 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is Con and _coconut.len(_coconut_match_temp_15) == 2 else _coconut_match_data_fields(_coconut_match_temp_15, Con, 'Con', 2)  #242 (line in Coconut source)
                        if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_16[0] == ""):  #242 (line in Coconut source)
                            _coconut_match_set_name_vs = _coconut_match_temp_16[1]  #242 (line in Coconut source)
                            if not _coconut_match_kwargs:  #242 (line in Coconut source)
                                _coconut_match_check_2 = True  #242 (line in Coconut source)
                if _coconut_match_check_2:  #242 (line in Coconut source)
                    vs = _coconut_match_set_name_vs  #242 (line in Coconut source)

                    return _coconut_tail_call_of(align)(sep(map(_atom_doc, vs)))  #242 (line in Coconut source)

        if not _coconut_match_check_2:  #243 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #244 (line in Coconut source)
                if _coconut_match_args_len == 1:  #243 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #243 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_17, Con)):  #243 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is Con and _coconut.len(_coconut_match_temp_17) == 2 else _coconut_match_data_fields(_coconut_match_temp_17, Con, 'Con', 2)  #243 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #243 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_18[0]  #243 (line in Coconut source)
                            _coconut_match_set_name_vs = _coconut_match_temp_18[1]  #243 (line in Coconut source)
                            if not _coconut_match_kwargs:  #243 (line in Coconut source)
                                _coconut_match_check_2 = True  #243 (line in Coconut source)
                if _coconut_match_check_2:  #243 (line in Coconut source)
                    c = _coconut_match_set_name_c  #243 (line in Coconut source)
                    vs = _coconut_match_set_name_vs  #243 (line in Coconut source)

                    if vs:  #244 (line in Coconut source)
                        return _coconut_tail_call_of(_hung)(pretty(c), align(sep(map(_atom_doc, vs))))  #244 (line in Coconut source)
                    return _coconut_tail_call_of(pretty)(c)  #244 (line in Coconut source)

        if not _coconut_match_check_2:  #246 (line in Coconut source)
            if _coconut_match_args_len == 1:  #246 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #246 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, InfixCons):  #246 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is InfixCons and _coconut.len(_coconut_match_temp_19) == 2 else _coconut_match_data_fields(_coconut_match_temp_19, InfixCons, 'InfixCons', 2)  #246 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #246 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_20[0]  #246 (line in Coconut source)
                        _coconut_match_set_name_others = _coconut_match_temp_20[1]  #246 (line in Coconut source)
                        if not _coconut_match_kwargs:  #246 (line in Coconut source)
                            _coconut_match_check_2 = True  #246 (line in Coconut source)
            if _coconut_match_check_2:  #246 (line in Coconut source)
                v = _coconut_match_set_name_v  #246 (line in Coconut source)
                others = _coconut_match_set_name_others  #246 (line in Coconut source)

                _coconut_where_items_0 = [_infix_doc(x) for x in [v,] + [x for _, x in others]]  #247 (line in Coconut source)
                _coconut_where_docs_0 = [(_coconut_op_U3c_U2b_U3e)(x, pretty(op)) for x, (op, _) in zip(_coconut_where_items_0, others)] + _coconut_where_items_0[-1:]  #248 (line in Coconut source)
                return _coconut_tail_call_of(_hung)(_coconut_where_docs_0[0], align(sep(_coconut_where_docs_0[1:])))  #246 (line in Coconut source)


        if not _coconut_match_check_2:  #249 (line in Coconut source)
            if _coconut_match_args_len == 1:  #249 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #249 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Rec):  #249 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is Rec and _coconut.len(_coconut_match_temp_21) == 2 else _coconut_match_data_fields(_coconut_match_temp_21, Rec, 'Rec', 2)  #249 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #249 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_22[0]  #249 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_22[1]  #249 (line in Coconut source)
                        if not _coconut_match_kwargs:  #249 (line in Coconut source)
                            _coconut_match_check_2 = True  #249 (line in Coconut source)
            if _coconut_match_check_2:  #249 (line in Coconut source)
                c = _coconut_match_set_name_c  #249 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #249 (line in Coconut source)

                return _coconut_tail_call_of(_hung)(pretty(c), _block(  #249 (line in Coconut source)
                    sep,  #250 (line in Coconut source)
                    "{",  #251 (line in Coconut source)
                    "}",  #252 (line in Coconut source)
                    [_hung(hcat([pretty(name), pretty(" =")]), valToDoc(v)) for name, v in fields]))  #253 (line in Coconut source)

        if not _coconut_match_check_2:  #255 (line in Coconut source)
            if _coconut_match_args_len == 1:  #255 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #255 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, List):  #255 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is List and _coconut.len(_coconut_match_temp_23) == 1 else _coconut_match_data_fields(_coconut_match_temp_23, List, 'List', 1)  #255 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #255 (line in Coconut source)
                        _coconut_match_set_name_vs = _coconut_match_temp_24[0]  #255 (line in Coconut source)
                        if not _coconut_match_kwargs:  #255 (line in Coconut source)
                            _coconut_match_check_2 = True  #255 (line in Coconut source)
            if _coconut_match_check_2:  #255 (line in Coconut source)
                vs = _coconut_match_set_name_vs  #255 (line in Coconut source)

                return _coconut_tail_call_of(_block)(sep, "[", "]", map(valToDoc, vs))  #255 (line in Coconut source)

        if not _coconut_match_check_2:  #256 (line in Coconut source)
            if _coconut_match_args_len == 1:  #256 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #256 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, Tuple):  #256 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is Tuple and _coconut.len(_coconut_match_temp_25) == 1 else _coconut_match_data_fields(_coconut_match_temp_25, Tuple, 'Tuple', 1)  #256 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #256 (line in Coconut source)
                        _coconut_match_set_name_vs = _coconut_match_temp_26[0]  #256 (line in Coconut source)
                        if not _coconut_match_kwargs:  #256 (line in Coconut source)
                            _coconut_match_check_2 = True  #256 (line in Coconut source)
            if _coconut_match_check_2:  #256 (line in Coconut source)
                vs = _coconut_match_set_name_vs  #256 (line in Coconut source)

                return _coconut_tail_call_of(_block)(sep, "(", ")", map(valToDoc, vs))  #256 (line in Coconut source)

        if not _coconut_match_check_2:  #257 (line in Coconut source)
            if _coconut_match_args_len == 1:  #257 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #257 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Neg):  #257 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is Neg and _coconut.len(_coconut_match_temp_27) == 1 else _coconut_match_data_fields(_coconut_match_temp_27, Neg, 'Neg', 1)  #257 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #257 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_28[0]  #257 (line in Coconut source)
                        if not _coconut_match_kwargs:  #257 (line in Coconut source)
                            _coconut_match_check_2 = True  #257 (line in Coconut source)
            if _coconut_match_check_2:  #257 (line in Coconut source)
                v = _coconut_match_set_name_v  #257 (line in Coconut source)

                return _coconut_tail_call_of(hcat)([pretty("-"), _atom_doc(v)])  #257 (line in Coconut source)

        if not _coconut_match_check_2:  #258 (line in Coconut source)
            if _coconut_match_args_len == 1:  #258 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #258 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Ratio):  #258 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is Ratio and _coconut.len(_coconut_match_temp_29) == 2 else _coconut_match_data_fields(_coconut_match_temp_29, Ratio, 'Ratio', 2)  #258 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #258 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_30[0]  #258 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_30[1]  #258 (line in Coconut source)
                        if not _coconut_match_kwargs:  #258 (line in Coconut source)
                            _coconut_match_check_2 = True  #258 (line in Coconut source)
            if _coconut_match_check_2:  #258 (line in Coconut source)
                x = _coconut_match_set_name_x  #258 (line in Coconut source)
                y = _coconut_match_set_name_y  #258 (line in Coconut source)

                return _coconut_tail_call_of(_hung)((_coconut_op_U3c_U2b_U3e)(_atom_doc(x), pretty("%")), _atom_doc(y))  #258 (line in Coconut source)

        if not _coconut_match_check_2:  #259 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("literal" in _coconut_match_kwargs)):  #259 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("literal")  #259 (line in Coconut source)
                _coconut_match_set_name_literal = _coconut_match_temp_31  #259 (line in Coconut source)
                if not _coconut_match_kwargs:  #259 (line in Coconut source)
                    _coconut_match_check_2 = True  #259 (line in Coconut source)
            if _coconut_match_check_2:  #259 (line in Coconut source)
                literal = _coconut_match_set_name_literal  #259 (line in Coconut source)

                return _coconut_tail_call_of(pretty)(literal.text)  #259 (line in Coconut source)



        if _coconut_match_check_2 is False:  #236 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def valToDoc', _coconut_match_args, _coconut_match_kwargs)  #236 (line in Coconut source)




@_coconut_tco  #262 (line in Coconut source)
def _hung(title: Doc, body: Doc) -> Doc:  #262 (line in Coconut source)
    """body after title, or else under it."""  #263 (line in Coconut source)
    return _coconut_tail_call_of(align)(nest(2, sep([title, body])))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hung)  #262 (line in Coconut source)


def _is_infix_atom(v: Value) -> bool:  #267 (line in Coconut source)
    return not (_coconut.isinstance)(v, (InfixCons, Ratio, Neg))  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_infix_atom)  #267 (line in Coconut source)


def _is_atom(v: Value) -> bool:  #270 (line in Coconut source)
    return _is_infix_atom(v) and not ((_coconut.isinstance)(  #270 (line in Coconut source)
        v, Con) and v.fields)  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_atom)  #270 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def _atom_doc(v: Value) -> Doc:  #275 (line in Coconut source)
    if _is_atom(v):  #276 (line in Coconut source)
        return _coconut_tail_call_of(valToDoc)(v)  #276 (line in Coconut source)
    return _coconut_tail_call_of(parens)(align(valToDoc(v)))  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_atom_doc)  #275 (line in Coconut source)


@_coconut_tco  #280 (line in Coconut source)
def _infix_doc(v: Value) -> Doc:  #280 (line in Coconut source)
    if _is_infix_atom(v):  #281 (line in Coconut source)
        return _coconut_tail_call_of(valToDoc)(v)  #281 (line in Coconut source)
    return _coconut_tail_call_of(parens)(align(valToDoc(v)))  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_infix_doc)  #280 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def _block(join: T.Any, open: str, close: str, docs: _coconut.typing.Iterable[Doc]) -> Doc:  #285 (line in Coconut source)
    _coconut_where_items_1 = list(docs)  #289 (line in Coconut source)


    if _coconut_where_items_1:  #286 (line in Coconut source)
        return _coconut_tail_call_of(align)(join([(_coconut_op_U3c_U2b_U3e)(  #286 (line in Coconut source)
            pretty(open if i == 0 else ","), align(d)) for i, d in enumerate(_coconut_where_items_1)] +  #287 (line in Coconut source)
            [pretty(close),]))  #288 (line in Coconut source)
    return _coconut_tail_call_of(pretty)(open + close)  #288 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block)  #285 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def _rendered(doc: Doc) -> str:  #292 (line in Coconut source)
    # (the widths that the pretty package uses)
    return _coconut_tail_call_of(renderStrict)(layoutPretty(LayoutOptions(AvailablePerLine(100, 0.67)), doc))  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rendered)  #292 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def valToStr(val: Value) -> str:  #297 (line in Coconut source)
    """
    valToStr :: Value -> String
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(_rendered)(valToDoc(val))  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(valToStr)  #297 (line in Coconut source)


@_coconut_tco  #304 (line in Coconut source)
def ppDoc(x: T.Any) -> Doc:  #304 (line in Coconut source)
    """
    ppDoc :: Show a => a -> Doc ann
    """  #307 (line in Coconut source)
    return _coconut_tail_call_of(_shown_doc)(show(x))  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ppDoc)  #304 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def _shown_doc(s: str) -> Doc:  #311 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(pretty(s), valToDoc, parseValue(s))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_doc)  #311 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def ppShow(x: T.Any) -> str:  #314 (line in Coconut source)
    """
    ppShow :: Show a => a -> String
    -- like show, but laid out over as many lines as it needs
    """  #318 (line in Coconut source)
    return _coconut_tail_call_of(prettyShown)(show(x))  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ppShow)  #314 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def prettyShown(s: str) -> str:  #322 (line in Coconut source)
    """ppShow, for the text that show gave for a value."""  #323 (line in Coconut source)
    return _coconut_tail_call_of(_rendered)(_shown_doc(s))  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyShown)  #322 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def ppDocList(xs: _coconut.typing.Iterable[T.Any]) -> Doc:  #327 (line in Coconut source)
    """
    ppDocList :: (Foldable f, Show a) => f a -> Doc ann
    """  #330 (line in Coconut source)
    return _coconut_tail_call_of(_block)(vsep, "[", "]", map(ppDoc, toList(xs)))  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ppDocList)  #327 (line in Coconut source)


@_coconut_tco  #334 (line in Coconut source)
def ppShowList(xs: _coconut.typing.Iterable[T.Any]) -> str:  #334 (line in Coconut source)
    """
    ppShowList :: (Foldable f, Show a) => f a -> String
    -- puts each element on a line of its own
    """  #338 (line in Coconut source)
    return _coconut_tail_call_of(_rendered)(ppDocList(xs))  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ppShowList)  #334 (line in Coconut source)


@_coconut_tco  #342 (line in Coconut source)
def pPrint(x: T.Any) -> IO[Unit]:  #342 (line in Coconut source)
    """
    pPrint :: Show a => a -> IO ()
    """  #345 (line in Coconut source)
    return _coconut_tail_call_of(putStrLn)(ppShow(x))  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pPrint)  #342 (line in Coconut source)


@_coconut_tco  #349 (line in Coconut source)
def pPrintList(xs: _coconut.typing.Iterable[T.Any]) -> IO[Unit]:  #349 (line in Coconut source)
    """
    pPrintList :: (Foldable f, Show a) => f a -> IO ()
    """  #352 (line in Coconut source)
    return _coconut_tail_call_of(putStrLn)(ppShowList(xs))  #353 (line in Coconut source)


# Hiding parts of values:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pPrintList)  #349 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def hideCon(collapse: bool, hidden: _coconut.typing.Callable[[Name], bool], val: Value) -> Value:  #359 (line in Coconut source)
    """
    hideCon :: Bool -> (Name -> Bool) -> Value -> Value
    -- hides the constructors whose names satisfy hidden, along with any
    --  record fields that hold them (and if collapse, constructors that only
    --  have hidden fields)
    """  #365 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(_hidden, ident, _without(collapse, hidden, val))  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hideCon)  #359 (line in Coconut source)


_hidden: Value = Con("_", [])  #369 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #369 (line in Coconut source)


if TYPE_CHECKING:  #372 (line in Coconut source)
    @_coconut_tco  #372 (line in Coconut source)
    def _without(collapse: bool, hidden: _coconut.typing.Callable[[Name], bool], val: Value) -> Maybe[Value]:  #372 (line in Coconut source)
        """val without what's hidden, or Nothing if that's all of it."""  #372 (line in Coconut source)

        if _coconut.isinstance(val, Con):  #375 (line in Coconut source)
            _coconut_case_x_1 = val.name  #375 (line in Coconut source)
            if hidden(_coconut_case_x_1):  #375 (line in Coconut source)
                return nothing  #375 (line in Coconut source)
        if _coconut.isinstance(val, Rec):  #376 (line in Coconut source)
            _coconut_case_x_2 = val.name  #376 (line in Coconut source)
            if hidden(_coconut_case_x_2):  #376 (line in Coconut source)
                return nothing  #376 (line in Coconut source)
        if _coconut.isinstance(val, InfixCons):  #380 (line in Coconut source)
            _coconut_case_others_0 = val.others  #381 (line in Coconut source)
            if any((hidden(op) for op, _ in _coconut_case_others_0)):  #381 (line in Coconut source)
                return nothing  #382 (line in Coconut source)
        if _coconut.isinstance(val, Con):  #383 (line in Coconut source)
            _coconut_case_x_3 = val.name  #383 (line in Coconut source)
            _coconut_case_vs_6 = val.fields  #383 (line in Coconut source)
            return _without_all(collapse, hidden, _coconut_case_vs_6).__fmap__(_coconut_partial(Con, _coconut_case_x_3))  #383 (line in Coconut source)
        if _coconut.isinstance(val, Rec):  #386 (line in Coconut source)
            _coconut_case_x_4 = val.name  #386 (line in Coconut source)
            fields = val.named  #386 (line in Coconut source)
            _coconut_where_kept_0 = [  #388 (line in Coconut source)
                (name, new.x)  #389 (line in Coconut source)
                for name, v in fields  #390 (line in Coconut source)
                for new in [_without(collapse, hidden, v),] if  #391 (line in Coconut source)
                (isinstance)(new, Just)]  #392 (line in Coconut source)
            return nothing if collapse and fields and not _coconut_where_kept_0 else Just(Rec(_coconut_case_x_4, _coconut_where_kept_0))  #387 (line in Coconut source)

        if _coconut.isinstance(val, InfixCons):  #394 (line in Coconut source)
            _coconut_case_v_3 = val.first  #394 (line in Coconut source)
            _coconut_case_others_1 = val.others  #394 (line in Coconut source)
            return _without_all(collapse, hidden, [_coconut_case_v_3,] + [x for _, x in _coconut_case_others_1]).__fmap__(  #395 (line in Coconut source)
                lambda vs: InfixCons(vs[0], list(zip([op for op, _ in _coconut_case_others_1], vs[1:]))))  #396 (line in Coconut source)
        if _coconut.isinstance(val, Tuple):  #398 (line in Coconut source)
            _coconut_case_vs_7 = val.items  #398 (line in Coconut source)
            return _without_all(collapse, hidden, _coconut_case_vs_7).__fmap__(  #398 (line in Coconut source)
                Tuple)  #399 (line in Coconut source)
        if _coconut.isinstance(val, List):  #401 (line in Coconut source)
            _coconut_case_vs_8 = val.items  #401 (line in Coconut source)
            return _without_all(collapse, hidden, _coconut_case_vs_8).__fmap__(List)  #401 (line in Coconut source)
        if _coconut.isinstance(val, Neg):  #402 (line in Coconut source)
            _coconut_case_v_4 = val.positive  #402 (line in Coconut source)
            return _without(collapse, hidden, _coconut_case_v_4).__fmap__(Neg)  #402 (line in Coconut source)
        if _coconut.isinstance(val, Ratio):  #403 (line in Coconut source)
            _coconut_case_x_5 = val.top  #403 (line in Coconut source)
            y = val.bottom  #403 (line in Coconut source)
            return _without_all(collapse, hidden, [_coconut_case_x_5, y]).__fmap__(lambda vs: Ratio(vs[0], vs[1]))  #404 (line in Coconut source)
        literal = val  #405 (line in Coconut source)
        return Just(literal)  #405 (line in Coconut source)


else:  #372 (line in Coconut source)
    @_coconut_tco  #372 (line in Coconut source)
    @_coconut_match_params('3 collapse, hidden, val', {"collapse": 'bool', "hidden": '_coconut.typing.Callable[[Name], bool]', "val": 'Value', "return": 'Maybe[Value]'})  #372 (line in Coconut source)
    def _without(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #372 (line in Coconut source)
        """val without what's hidden, or Nothing if that's all of it."""  #372 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #372 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #372 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #372 (line in Coconut source)
        if not _coconut_match_check_3:  #375 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("hidden" not in _coconut_match_kwargs):  #375 (line in Coconut source)
                _coconut_match_set_name_hidden = _coconut_match_args[1]  #375 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2]  #375 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Con):  #375 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is Con and _coconut.len(_coconut_match_temp_32) == 2 else _coconut_match_data_fields(_coconut_match_temp_32, Con, 'Con', 2)  #375 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #375 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_33[0]  #375 (line in Coconut source)
                        if not _coconut_match_kwargs:  #375 (line in Coconut source)
                            _coconut_match_check_3 = True  #375 (line in Coconut source)
            if _coconut_match_check_3:  #375 (line in Coconut source)
                hidden = _coconut_match_set_name_hidden  #375 (line in Coconut source)
                x = _coconut_match_set_name_x  #375 (line in Coconut source)
                if hidden(x):  #375 (line in Coconut source)

                    return nothing  #375 (line in Coconut source)
                else:  #375 (line in Coconut source)
                    _coconut_match_check_3 = False  #375 (line in Coconut source)

        if not _coconut_match_check_3:  #376 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("hidden" not in _coconut_match_kwargs):  #376 (line in Coconut source)
                _coconut_match_set_name_hidden = _coconut_match_args[1]  #376 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2]  #376 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Rec):  #376 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is Rec and _coconut.len(_coconut_match_temp_34) == 2 else _coconut_match_data_fields(_coconut_match_temp_34, Rec, 'Rec', 2)  #376 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #376 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_35[0]  #376 (line in Coconut source)
                        if not _coconut_match_kwargs:  #376 (line in Coconut source)
                            _coconut_match_check_3 = True  #376 (line in Coconut source)
            if _coconut_match_check_3:  #376 (line in Coconut source)
                hidden = _coconut_match_set_name_hidden  #376 (line in Coconut source)
                x = _coconut_match_set_name_x  #376 (line in Coconut source)
                if hidden(x):  #376 (line in Coconut source)

                    return nothing  #376 (line in Coconut source)
                else:  #376 (line in Coconut source)
                    _coconut_match_check_3 = False  #376 (line in Coconut source)

        if not _coconut_match_check_3:  #377 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("hidden" not in _coconut_match_kwargs):  #377 (line in Coconut source)
                _coconut_match_set_name_hidden = _coconut_match_args[1]  #377 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2]  #377 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, InfixCons):  #377 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is InfixCons and _coconut.len(_coconut_match_temp_36) == 2 else _coconut_match_data_fields(_coconut_match_temp_36, InfixCons, 'InfixCons', 2)  #377 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #377 (line in Coconut source)
                        _coconut_match_set_name_others = _coconut_match_temp_37[1]  #377 (line in Coconut source)
                        if not _coconut_match_kwargs:  #377 (line in Coconut source)
                            _coconut_match_check_3 = True  #377 (line in Coconut source)
            if _coconut_match_check_3:  #377 (line in Coconut source)
                hidden = _coconut_match_set_name_hidden  #377 (line in Coconut source)
                others = _coconut_match_set_name_others  #377 (line in Coconut source)
                if any((hidden(op) for op, _ in others)):  #381 (line in Coconut source)

                    return nothing  #382 (line in Coconut source)
                else:  #381 (line in Coconut source)
                    _coconut_match_check_3 = False  #377 (line in Coconut source)

        if not _coconut_match_check_3:  #383 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("collapse" not in _coconut_match_kwargs) and ("hidden" not in _coconut_match_kwargs):  #383 (line in Coconut source)
                _coconut_match_set_name_collapse = _coconut_match_args[0]  #383 (line in Coconut source)
                _coconut_match_set_name_hidden = _coconut_match_args[1]  #383 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[2]  #383 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, Con):  #383 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is Con and _coconut.len(_coconut_match_temp_38) == 2 else _coconut_match_data_fields(_coconut_match_temp_38, Con, 'Con', 2)  #383 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #383 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_39[0]  #383 (line in Coconut source)
                        _coconut_match_set_name_vs = _coconut_match_temp_39[1]  #383 (line in Coconut source)
                        if not _coconut_match_kwargs:  #383 (line in Coconut source)
                            _coconut_match_check_3 = True  #383 (line in Coconut source)
            if _coconut_match_check_3:  #383 (line in Coconut source)
                collapse = _coconut_match_set_name_collapse  #383 (line in Coconut source)
                hidden = _coconut_match_set_name_hidden  #383 (line in Coconut source)
                x = _coconut_match_set_name_x  #383 (line in Coconut source)
                vs = _coconut_match_set_name_vs  #383 (line in Coconut source)

                return _coconut_tail_call_of(_without_all(collapse, hidden, vs).__fmap__)(_coconut_partial(Con,  #383 (line in Coconut source)
                    x))  #384 (line in Coconut source)

        if not _coconut_match_check_3:  #386 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("collapse" not in _coconut_match_kwargs) and ("hidden" not in _coconut_match_kwargs):  #386 (line in Coconut source)
                _coconut_match_set_name_collapse = _coconut_match_args[0]  #386 (line in Coconut source)
                _coconut_match_set_name_hidden = _coconut_match_args[1]  #386 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[2]  #386 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, Rec):  #386 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is Rec and _coconut.len(_coconut_match_temp_40) == 2 else _coconut_match_data_fields(_coconut_match_temp_40, Rec, 'Rec', 2)  #386 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #386 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_41[0]  #386 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_41[1]  #386 (line in Coconut source)
                        if not _coconut_match_kwargs:  #386 (line in Coconut source)
                            _coconut_match_check_3 = True  #386 (line in Coconut source)
            if _coconut_match_check_3:  #386 (line in Coconut source)
                collapse = _coconut_match_set_name_collapse  #386 (line in Coconut source)
                hidden = _coconut_match_set_name_hidden  #386 (line in Coconut source)
                x = _coconut_match_set_name_x  #386 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #386 (line in Coconut source)

                _coconut_where_kept_0 = [(name, new.x)  #389 (line in Coconut source)
                    for name, v in fields  #390 (line in Coconut source)
                    for new in [_without(collapse, hidden, v),] if  #391 (line in Coconut source)
                    (isinstance)(new, Just)]  #392 (line in Coconut source)
                if collapse and fields and not _coconut_where_kept_0:  #387 (line in Coconut source)
                    return nothing  #387 (line in Coconut source)
                return _coconut_tail_call_of(Just)(Rec(x, _coconut_where_kept_0))  #387 (line in Coconut source)


        if not _coconut_match_check_3:  #394 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("collapse" not in _coconut_match_kwargs) and ("hidden" not in _coconut_match_kwargs):  #394 (line in Coconut source)
                _coconut_match_set_name_collapse = _coconut_match_args[0]  #394 (line in Coconut source)
                _coconut_match_set_name_hidden = _coconut_match_args[1]  #394 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[2]  #394 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, InfixCons):  #394 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is InfixCons and _coconut.len(_coconut_match_temp_42) == 2 else _coconut_match_data_fields(_coconut_match_temp_42, InfixCons, 'InfixCons', 2)  #394 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #394 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_43[0]  #394 (line in Coconut source)
                        _coconut_match_set_name_others = _coconut_match_temp_43[1]  #394 (line in Coconut source)
                        if not _coconut_match_kwargs:  #394 (line in Coconut source)
                            _coconut_match_check_3 = True  #394 (line in Coconut source)
            if _coconut_match_check_3:  #394 (line in Coconut source)
                collapse = _coconut_match_set_name_collapse  #394 (line in Coconut source)
                hidden = _coconut_match_set_name_hidden  #394 (line in Coconut source)
                v = _coconut_match_set_name_v  #394 (line in Coconut source)
                others = _coconut_match_set_name_others  #394 (line in Coconut source)

                return _coconut_tail_call_of(_without_all(collapse, hidden, [v,] + [x for _, x in others]).__fmap__)(  #395 (line in Coconut source)
                    lambda vs: InfixCons(vs[0], list(zip([op for op, _ in others], vs[1:]))))  #396 (line in Coconut source)

        if not _coconut_match_check_3:  #398 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("collapse" not in _coconut_match_kwargs) and ("hidden" not in _coconut_match_kwargs):  #398 (line in Coconut source)
                _coconut_match_set_name_collapse = _coconut_match_args[0]  #398 (line in Coconut source)
                _coconut_match_set_name_hidden = _coconut_match_args[1]  #398 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[2]  #398 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, Tuple):  #398 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is Tuple and _coconut.len(_coconut_match_temp_44) == 1 else _coconut_match_data_fields(_coconut_match_temp_44, Tuple, 'Tuple', 1)  #398 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #398 (line in Coconut source)
                        _coconut_match_set_name_vs = _coconut_match_temp_45[0]  #398 (line in Coconut source)
                        if not _coconut_match_kwargs:  #398 (line in Coconut source)
                            _coconut_match_check_3 = True  #398 (line in Coconut source)
            if _coconut_match_check_3:  #398 (line in Coconut source)
                collapse = _coconut_match_set_name_collapse  #398 (line in Coconut source)
                hidden = _coconut_match_set_name_hidden  #398 (line in Coconut source)
                vs = _coconut_match_set_name_vs  #398 (line in Coconut source)

                return _coconut_tail_call_of(_without_all(collapse, hidden, vs).__fmap__)(  #398 (line in Coconut source)
                    Tuple)  #399 (line in Coconut source)

        if not _coconut_match_check_3:  #401 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("collapse" not in _coconut_match_kwargs) and ("hidden" not in _coconut_match_kwargs):  #401 (line in Coconut source)
                _coconut_match_set_name_collapse = _coconut_match_args[0]  #401 (line in Coconut source)
                _coconut_match_set_name_hidden = _coconut_match_args[1]  #401 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[2]  #401 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, List):  #401 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is List and _coconut.len(_coconut_match_temp_46) == 1 else _coconut_match_data_fields(_coconut_match_temp_46, List, 'List', 1)  #401 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #401 (line in Coconut source)
                        _coconut_match_set_name_vs = _coconut_match_temp_47[0]  #401 (line in Coconut source)
                        if not _coconut_match_kwargs:  #401 (line in Coconut source)
                            _coconut_match_check_3 = True  #401 (line in Coconut source)
            if _coconut_match_check_3:  #401 (line in Coconut source)
                collapse = _coconut_match_set_name_collapse  #401 (line in Coconut source)
                hidden = _coconut_match_set_name_hidden  #401 (line in Coconut source)
                vs = _coconut_match_set_name_vs  #401 (line in Coconut source)

                return _coconut_tail_call_of(_without_all(collapse, hidden, vs).__fmap__)(List)  #401 (line in Coconut source)

        if not _coconut_match_check_3:  #402 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("collapse" not in _coconut_match_kwargs) and ("hidden" not in _coconut_match_kwargs):  #402 (line in Coconut source)
                _coconut_match_set_name_collapse = _coconut_match_args[0]  #402 (line in Coconut source)
                _coconut_match_set_name_hidden = _coconut_match_args[1]  #402 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[2]  #402 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, Neg):  #402 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is Neg and _coconut.len(_coconut_match_temp_48) == 1 else _coconut_match_data_fields(_coconut_match_temp_48, Neg, 'Neg', 1)  #402 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #402 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_49[0]  #402 (line in Coconut source)
                        if not _coconut_match_kwargs:  #402 (line in Coconut source)
                            _coconut_match_check_3 = True  #402 (line in Coconut source)
            if _coconut_match_check_3:  #402 (line in Coconut source)
                collapse = _coconut_match_set_name_collapse  #402 (line in Coconut source)
                hidden = _coconut_match_set_name_hidden  #402 (line in Coconut source)
                v = _coconut_match_set_name_v  #402 (line in Coconut source)

                return _coconut_tail_call_of(_without(collapse, hidden, v).__fmap__)(Neg)  #402 (line in Coconut source)

        if not _coconut_match_check_3:  #403 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("collapse" not in _coconut_match_kwargs) and ("hidden" not in _coconut_match_kwargs):  #403 (line in Coconut source)
                _coconut_match_set_name_collapse = _coconut_match_args[0]  #403 (line in Coconut source)
                _coconut_match_set_name_hidden = _coconut_match_args[1]  #403 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[2]  #403 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, Ratio):  #403 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_temp_50 if _coconut_type(_coconut_match_temp_50) is Ratio and _coconut.len(_coconut_match_temp_50) == 2 else _coconut_match_data_fields(_coconut_match_temp_50, Ratio, 'Ratio', 2)  #403 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #403 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_51[0]  #403 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_51[1]  #403 (line in Coconut source)
                        if not _coconut_match_kwargs:  #403 (line in Coconut source)
                            _coconut_match_check_3 = True  #403 (line in Coconut source)
            if _coconut_match_check_3:  #403 (line in Coconut source)
                collapse = _coconut_match_set_name_collapse  #403 (line in Coconut source)
                hidden = _coconut_match_set_name_hidden  #403 (line in Coconut source)
                x = _coconut_match_set_name_x  #403 (line in Coconut source)
                y = _coconut_match_set_name_y  #403 (line in Coconut source)

                return _coconut_tail_call_of(_without_all(collapse, hidden, [x, y]).__fmap__)(lambda vs: Ratio(vs[0], vs[1]))  #404 (line in Coconut source)

        if not _coconut_match_check_3:  #405 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("literal" in _coconut_match_kwargs)):  #405 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("literal")  #405 (line in Coconut source)
                _coconut_match_set_name_literal = _coconut_match_temp_52  #405 (line in Coconut source)
                if not _coconut_match_kwargs:  #405 (line in Coconut source)
                    _coconut_match_check_3 = True  #405 (line in Coconut source)
            if _coconut_match_check_3:  #405 (line in Coconut source)
                literal = _coconut_match_set_name_literal  #405 (line in Coconut source)

                return _coconut_tail_call_of(Just)(literal)  #405 (line in Coconut source)



        if _coconut_match_check_3 is False:  #372 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _without', _coconut_match_args, _coconut_match_kwargs)  #372 (line in Coconut source)




@_coconut_tco  #408 (line in Coconut source)
def _without_all(  #408 (line in Coconut source)
    collapse: bool,  #409 (line in Coconut source)
    hidden: _coconut.typing.Callable[[Name], bool],  #410 (line in Coconut source)
    vals: _coconut.typing.Sequence[Value]  #411 (line in Coconut source)
    ) -> Maybe[T.List[Value]]:  #412 (line in Coconut source)
    _coconut_where_news_0 = [_without(collapse, hidden, v) for v in vals]  #416 (line in Coconut source)


    if collapse and vals and all(((isinstance)(new, Nothing) for new in _coconut_where_news_0)):  #413 (line in Coconut source)
        return nothing  #413 (line in Coconut source)
    return _coconut_tail_call_of(Just)(  #413 (line in Coconut source)
        [maybe(_hidden, ident, new) for new in _coconut_where_news_0])  #414 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_all)  #408 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #419 (line in Coconut source)
if TYPE_CHECKING:  #419 (line in Coconut source)
    class _coconut_data_fields_PreProc(_coconut.typing.Tuple['_coconut.typing.Callable[[Value], Value]', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #419 (line in Coconut source)
        __match_args__ = ('preprocess', 'x')  #419 (line in Coconut source)
        def __new__(cls, preprocess: '_coconut.typing.Callable[[Value], Value]', x: '_coconut_typevar_A_0'):  #419 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #419 (line in Coconut source)
        @_coconut.property  #419 (line in Coconut source)
        def preprocess(self) -> '_coconut.typing.Callable[[Value], Value]':  #419 (line in Coconut source)
            raise _coconut.NotImplementedError()  #419 (line in Coconut source)
        @_coconut.property  #419 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #419 (line in Coconut source)
            raise _coconut.NotImplementedError()  #419 (line in Coconut source)
else:  #419 (line in Coconut source)
    class _coconut_data_fields_PreProc(_coconut.NamedTuple("PreProc", [("preprocess", '_coconut.typing.Callable[[Value], Value]'), ("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #419 (line in Coconut source)
        __slots__ = ()  #419 (line in Coconut source)
class PreProc(_coconut_data_fields_PreProc[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #419 (line in Coconut source)
    """
    data PreProc a = PreProc (Value -> Value) a
    -- a value that's changed before it's shown, such as by hideCon
    """  #423 (line in Coconut source)

    __slots__ = ()  #419 (line in Coconut source)
    _coconut_is_data = True  #419 (line in Coconut source)
    __match_args__ = ('preprocess', 'x')  #419 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #419 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #419 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #419 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #419 (line in Coconut source)
    def __eq__(self, other):  #419 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #419 (line in Coconut source)
    def __hash__(self):  #419 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #419 (line in Coconut source)
    if not TYPE_CHECKING:  #419 (line in Coconut source)
        preprocess: _coconut.typing.Callable[[Value], Value]  #419 (line in Coconut source)
        x: _coconut_typevar_A_0  #419 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #419 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #419 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #419 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #419 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #419 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #419 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (preprocess, x,) = _coconut.data_field_getters(2)  #419 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #419 (line in Coconut source)

    def __showsPrec__(self, d: int) -> (_coconut.typing.Callable[[str], str]):  #425 (line in Coconut source)
        shown = showsPrec(d, self.x)("")  #426 (line in Coconut source)
        new = maybe(shown, _coconut_base_compose(self.preprocess, (valToStr, 0, False)), parseValue(shown))  #427 (line in Coconut source)
        return (_coconut_left_section(_coconut.operator.add, (f"({new})" if shown.startswith("(") and not new.startswith("(") else new)))  #429 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('preprocess', 'x'))  #428 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #434 (line in Coconut source)

def ppHide(hidden: _coconut.typing.Callable[[Name], bool], x: _coconut_typevar_A_1) -> PreProc[_coconut_typevar_A_1]:  #434 (line in Coconut source)
    """
    ppHide :: (Name -> Bool) -> a -> PreProc a
    -- hides the constructors whose names satisfy hidden when x is shown
    """  #438 (line in Coconut source)
    return PreProc(_coconut_partial(hideCon, False, hidden), x)  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ppHide)  #434 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #442 (line in Coconut source)

def ppHideNested(hidden: _coconut.typing.Callable[[Name], bool], x: _coconut_typevar_A_2) -> PreProc[_coconut_typevar_A_2]:  #442 (line in Coconut source)
    """
    ppHideNested :: (Name -> Bool) -> a -> PreProc a
    -- ppHide, which also hides what's left with only hidden fields
    """  #446 (line in Coconut source)
    return PreProc(_coconut_partial(hideCon, True, hidden), x)  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ppHideNested)  #442 (line in Coconut source)


__all__ = [  #450 (line in Coconut source)
    "Name",  #451 (line in Coconut source)
    "Value",  #452 (line in Coconut source)
    "Con",  #453 (line in Coconut source)
    "InfixCons",  #454 (line in Coconut source)
    "Rec",  #455 (line in Coconut source)
    "Tuple",  #456 (line in Coconut source)
    "List",  #457 (line in Coconut source)
    "Neg",  #458 (line in Coconut source)
    "Ratio",  #459 (line in Coconut source)
    "Integer",  #460 (line in Coconut source)
    "Float",  #461 (line in Coconut source)
    "Char",  #462 (line in Coconut source)
    "String",  #463 (line in Coconut source)
    "Date",  #464 (line in Coconut source)
    "Time",  #465 (line in Coconut source)
    "Quote",  #466 (line in Coconut source)
    "reify",  #467 (line in Coconut source)
    "parseValue",  #468 (line in Coconut source)
    "valToDoc",  #469 (line in Coconut source)
    "valToStr",  #470 (line in Coconut source)
    "ppDoc",  #471 (line in Coconut source)
    "ppShow",  #472 (line in Coconut source)
    "prettyShown",  #473 (line in Coconut source)
    "ppDocList",  #474 (line in Coconut source)
    "ppShowList",  #475 (line in Coconut source)
    "pPrint",  #476 (line in Coconut source)
    "pPrintList",  #477 (line in Coconut source)
    "hideCon",  #478 (line in Coconut source)
    "PreProc",  #479 (line in Coconut source)
    "ppHide",  #480 (line in Coconut source)
    "ppHideNested"]  #481 (line in Coconut source)
